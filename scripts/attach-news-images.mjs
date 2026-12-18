#!/usr/bin/env node
/**
 * 给新闻文章配图：每条新闻用原文页自带的分享配图（og:image / twitter:image）做缩略图，
 * 图下注明来源并链接原文；只引用图片地址，不下载、不转存。
 * 第一张图同时写进 frontmatter 的 cover，同步到官网后就是文章封面（列表、App 信息流、分享卡片）。
 * 原文都没有图时，cover 用官网按栏目生成的设计封面 https://jracademy.ai/blog/<slug>/share-image。
 *
 * 适用：src/content/articles/ 下的 ai-daily-* / it-daily-* / uni-news-*。
 * 已配过图的段落（有 <!-- source-image --> 标记）和已有 cover 的文件不会重复处理。
 *
 * 用法：
 *   node scripts/attach-news-images.mjs src/content/articles/ai-daily-2026-12-18.md
 *   node scripts/attach-news-images.mjs --all --dry-run          # 存量回填预览，不改文件
 *   node scripts/attach-news-images.mjs --all --since 2026-11-01  # 回填某天之后的存量
 */
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { basename, join } from 'node:path';

const ARTICLES_DIR = 'src/content/articles';
const NEWS_FILE = /^(ai-daily|it-daily|uni-news)-.*\.md$/;
const MARKER = '<!-- source-image -->';
const SITE = 'https://jracademy.ai';
const UA = 'Mozilla/5.0 (compatible; JRAcademyBot/1.0; +https://jracademy.ai) link-preview';
const TIMEOUT_MS = 8000;

const META_KEYS = ['og:image:secure_url', 'og:image', 'og:image:url', 'twitter:image', 'twitter:image:src'];
const BLOCKED = [
	/\.(svg|ico)(?:$|[?#])/i,
	/(?:favicon|apple-touch-icon|mstile|1x1|pixel|spacer|gravatar\.com\/avatar)/i
];

function attr(tag, name) {
	const m = tag.match(new RegExp(`\\b${name}\\s*=\\s*(?:"([^"]*)"|'([^']*)'|([^\\s"'>]+))`, 'i'));
	return m ? (m[1] ?? m[2] ?? m[3] ?? '').replace(/&amp;/gi, '&').trim() : null;
}

export function extractOgImage(html, pageUrl) {
	const found = new Map();
	for (const tag of html.match(/<meta\b[^>]*>/gi) ?? []) {
		const key = (attr(tag, 'property') || attr(tag, 'name') || '').toLowerCase();
		const content = attr(tag, 'content');
		if (META_KEYS.includes(key) && content && !found.has(key)) found.set(key, content);
	}
	for (const key of META_KEYS) {
		const raw = found.get(key);
		if (!raw) continue;
		let url;
		try {
			url = new URL(raw, pageUrl);
		} catch {
			continue;
		}
		if (!/^https?:$/.test(url.protocol)) continue;
		url.protocol = 'https:';
		const text = url.toString();
		if (BLOCKED.some(re => re.test(text))) continue;
		return text;
	}
	return null;
}

async function timedFetch(url, init = {}) {
	const controller = new AbortController();
	const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
	try {
		return await fetch(url, { ...init, signal: controller.signal, redirect: 'follow' });
	} finally {
		clearTimeout(timer);
	}
}

async function sourceImage(pageUrl) {
	try {
		const page = await timedFetch(pageUrl, { headers: { 'User-Agent': UA, Accept: 'text/html' } });
		if (!page.ok) return null;
		const image = extractOgImage((await page.text()).slice(0, 600_000), page.url || pageUrl);
		if (!image) return null;
		// 图片要能在别的网站直接显示（不带 Referer），打不开的不用
		const res = await timedFetch(image, { headers: { 'User-Agent': UA, Range: 'bytes=0-1023' } });
		const type = res.headers.get('content-type') || '';
		await res.body?.cancel().catch(() => {});
		return res.ok && type.startsWith('image/') && !type.includes('svg') ? image : null;
	} catch {
		return null;
	}
}

/** 「来源：[A](u1) · [B](u2)」→ [{ name, url }] */
function sourceLinks(line) {
	return [...line.matchAll(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g)].map(m => ({
		name: m[1].split(/\s+[·|-]\s+/)[0].trim(),
		url: m[2]
	}));
}

function splitFrontmatter(raw) {
	const m = raw.match(/^---\n([\s\S]*?)\n---\n?/);
	return m ? { fm: m[1], body: raw.slice(m[0].length) } : { fm: null, body: raw };
}

const yamlString = value => JSON.stringify(value);
const escapeHtml = value =>
	value.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

export async function attachNewsImages(file, { dryRun = false, findImage = sourceImage } = {}) {
	const raw = readFileSync(file, 'utf-8');
	const { fm, body } = splitFrontmatter(raw);
	if (fm === null) return { file, added: 0, cover: null, skipped: 'no frontmatter' };
	const lines = body.split('\n');

	// 每个 ##/### 小节取第一行「来源」里的链接
	const sections = [];
	let current = null;
	for (let i = 0; i < lines.length; i++) {
		const line = lines[i];
		if (/^#{2,3}\s/.test(line)) {
			current = { headingIndex: i, links: null, hasImage: false };
			sections.push(current);
		} else if (current) {
			if (line.includes(MARKER)) current.hasImage = true;
			if (!current.links && /来源|Source/i.test(line)) {
				const links = sourceLinks(line);
				if (links.length) current.links = links;
			}
		}
	}

	const inserts = [];
	let firstImage = null;
	// 同一篇里同一张图只用一次（比如几条都来自同一个官网栏目页的通用分享图）
	const used = new Set(
		[...body.matchAll(/!\[[^\]]*\]\((https?:\/\/[^\s)]+)\)|<img[^>]*\ssrc="([^"]+)"/g)].map(m =>
			(m[1] ?? m[2]).replace(/&amp;/g, '&')
		)
	);
	for (const section of sections) {
		if (!section.links || section.hasImage) continue;
		for (const link of section.links.slice(0, 3)) {
			const image = await findImage(link.url);
			if (!image || used.has(image)) continue;
			used.add(image);
			inserts.push({
				at: section.headingIndex + 1,
				block: [
					'',
					MARKER,
					'<figure>',
					`<img src="${escapeHtml(image)}" alt="${escapeHtml(link.name)} 原文配图" referrerpolicy="no-referrer">`,
					`<figcaption>图：<a href="${escapeHtml(link.url)}" rel="nofollow noopener" target="_blank">${escapeHtml(link.name)}</a></figcaption>`,
					'</figure>'
				]
			});
			firstImage ??= { image, name: link.name };
			break;
		}
	}

	for (const { at, block } of inserts.sort((a, b) => b.at - a.at)) lines.splice(at, 0, ...block);

	const hasCover = /^cover:/m.test(fm);
	const slug = basename(file, '.md');
	let fmOut = fm;
	let cover = null;
	if (!hasCover) {
		cover = firstImage
			? { url: firstImage.image, alt: `${firstImage.name} 原文配图` }
			: { url: `${SITE}/blog/${slug}/share-image`, alt: null };
		fmOut += `\ncover: ${yamlString(cover.url)}`;
		if (cover.alt) fmOut += `\ncoverAlt: ${yamlString(cover.alt)}`;
	}

	if (!dryRun && (inserts.length || cover)) {
		writeFileSync(file, `---\n${fmOut}\n---\n${lines.join('\n')}`);
	}
	return { file, added: inserts.length, cover: cover?.url ?? null };
}

async function main() {
	const argv = process.argv.slice(2);
	const dryRun = argv.includes('--dry-run');
	const sinceIdx = argv.indexOf('--since');
	const since = sinceIdx >= 0 ? argv[sinceIdx + 1] : null;
	let files = argv.filter((a, i) => !a.startsWith('--') && argv[i - 1] !== '--since');
	if (argv.includes('--all')) {
		files = readdirSync(ARTICLES_DIR)
			.filter(f => NEWS_FILE.test(f))
			.filter(f => !since || (f.match(/(\d{4}-\d{2}-\d{2})/)?.[1] ?? '') >= since)
			.map(f => join(ARTICLES_DIR, f));
	}
	if (!files.length) {
		console.error('用法：node scripts/attach-news-images.mjs <文章.md ...> | --all [--since YYYY-MM-DD] [--dry-run]');
		process.exit(1);
	}
	let images = 0;
	for (const file of files) {
		const r = await attachNewsImages(file, { dryRun });
		images += r.added;
		console.log(`${r.added ? '🖼 ' : '· '}${basename(file)}  配图 ${r.added} 张${r.cover ? `，封面 ${r.cover}` : ''}`);
	}
	console.log(`${dryRun ? '预览（未改文件）' : '完成'}：${files.length} 篇，新增配图 ${images} 张`);
}

if (import.meta.url === `file://${process.argv[1]}`) {
	main().catch(err => {
		console.error(err);
		process.exit(1);
	});
}

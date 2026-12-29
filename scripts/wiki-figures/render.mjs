#!/usr/bin/env node
/**
 * 把 scripts/wiki-figures/specs/{书}/{章}.json 里的配图写进章节正文。
 *
 * 正文里放占位：<!-- figure:编号 --><!-- /figure -->（各占一行也行），本脚本把两者之间的内容换成 HTML。
 * 图只用 HTML 和 CSS：官网会用 DOMPurify 清洗正文，脚本会被删掉，<style>、单选框和勾选框会保留。
 * 所以切换图用单选框做，清单用勾选框加 CSS 计数做，手机上直接换成竖排，不缩小文字。
 *
 * 用法：node scripts/wiki-figures/render.mjs            # 全部
 *       node scripts/wiki-figures/render.mjs 书 [章]    # 只处理一本或一章
 *       node scripts/wiki-figures/render.mjs --check    # 只检查，不写文件
 */
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const SPECS = join(HERE, 'specs');
const WIKI = join(HERE, '..', '..', 'src', 'content', 'wiki');

const esc = s =>
	String(s ?? '')
		.replace(/&/g, '&amp;')
		.replace(/</g, '&lt;')
		.replace(/>/g, '&gt;')
		.replace(/"/g, '&quot;');

const TONES = ['coral', 'sky', 'mint', 'sunshine', 'bubblegum'];
const tone = (t, i = 0) => `t-${TONES.includes(t) ? t : TONES[i % TONES.length]}`;
const list = items => (items?.length ? `<ul>${items.map(p => `<li>${esc(p)}</li>`).join('')}</ul>` : '');

const CSS = readFileSync(join(HERE, 'figure.css'), 'utf-8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/\s+/g, ' ').trim();

const need = (cond, msg) => {
	if (!cond) throw new Error(msg);
};

const TYPES = {
	/** 顺序步骤：steps[{title,text}] */
	flow(f) {
		need(f.steps?.length >= 2 && f.steps.length <= 6, 'flow 要 2 到 6 步');
		return `<ol class="jrf-flow">${f.steps
			.map((s, i) => `<li class="${tone(s.tone, i)}"><span class="jrf-n">${i + 1}</span><b>${esc(s.title)}</b><span>${esc(s.text)}</span></li>`)
			.join('')}</ol>`;
	},
	/** 分层：layers[{title,text,tag}]，从上到下 */
	layers(f) {
		need(f.layers?.length >= 2, 'layers 至少 2 层');
		return `<ol class="jrf-layers">${f.layers
			.map((s, i) => `<li class="${tone(s.tone, i)}"><b>${esc(s.title)}</b><span>${esc(s.text)}</span>${s.tag ? `<em>${esc(s.tag)}</em>` : ''}</li>`)
			.join('')}</ol>`;
	},
	/** 并排对比：cards[{title,text,points[]}] */
	compare(f) {
		need(f.cards?.length >= 2 && f.cards.length <= 4, 'compare 要 2 到 4 张卡');
		return `<div class="jrf-cards">${f.cards
			.map((c, i) => `<div class="${tone(c.tone, i)}"><b>${esc(c.title)}</b>${c.text ? `<span>${esc(c.text)}</span>` : ''}${list(c.points)}</div>`)
			.join('')}</div>`;
	},
	/** 谁给谁发什么：messages[{from,to,text}] */
	sequence(f) {
		need(f.messages?.length >= 2, 'sequence 至少 2 条');
		const who = [...new Set(f.messages.flatMap(m => [m.from, m.to]))];
		need(who.length <= 5, 'sequence 最多 5 个角色');
		return `<ol class="jrf-seq">${f.messages
			.map(m => `<li><span class="jrf-who"><i class="${tone(null, who.indexOf(m.from))}">${esc(m.from)}</i><u aria-label="发给">→</u><i class="${tone(null, who.indexOf(m.to))}">${esc(m.to)}</i></span><span>${esc(m.text)}</span></li>`)
			.join('')}</ol>`;
	},
	/** 可点切换：tabs[{tab,title,text,points[],note}] */
	tabs(f, id) {
		need(f.tabs?.length >= 2 && f.tabs.length <= 6, 'tabs 要 2 到 6 个');
		return `<div class="jrf-tabs">${f.tabs
			.map((t, i) => `<input type="radio" name="${id}" id="${id}-${i + 1}"${i ? '' : ' checked'}><label for="${id}-${i + 1}">${esc(t.tab)}</label>`)
			.join('')}${f.tabs
			.map((t, i) => `<div class="${tone(t.tone, i)}"><b>${esc(t.title)}</b>${t.text ? `<span>${esc(t.text)}</span>` : ''}${list(t.points)}${t.note ? `<em>${esc(t.note)}</em>` : ''}</div>`)
			.join('')}</div>`;
	},
	/** 可勾选清单：items[string]，最后显示勾了几项 */
	checklist(f, id) {
		need(f.items?.length >= 3 && f.items.length <= 10, 'checklist 要 3 到 10 项');
		return `<div class="jrf-check">${f.items
			.map((t, i) => `<div><input type="checkbox" id="${id}-${i + 1}"><label for="${id}-${i + 1}">${esc(t)}</label></div>`)
			.join('')}<p class="jrf-count" data-total="${f.items.length}"><span>已勾选</span></p></div>`;
	},
	/** 先想再看答案：questions[{q,a}] */
	reveal(f) {
		need(f.questions?.length >= 1 && f.questions.length <= 5, 'reveal 要 1 到 5 题');
		return `<div class="jrf-reveal">${f.questions
			.map(q => `<details><summary>${esc(q.q)}</summary><div>${esc(q.a)}</div></details>`)
			.join('')}</div>`;
	},
	/** 时间线：events[{date,text}] */
	timeline(f) {
		need(f.events?.length >= 2, 'timeline 至少 2 条');
		return `<ol class="jrf-time">${f.events.map(e => `<li><b>${esc(e.date)}</b><span>${esc(e.text)}</span></li>`).join('')}</ol>`;
	},
	/** 数字条：bars[{label,value,display}]，max 可选。数字必须来自一手来源 */
	bars(f) {
		need(f.bars?.length >= 2, 'bars 至少 2 条');
		const max = f.max ?? Math.max(...f.bars.map(b => b.value));
		return `<div class="jrf-bars">${f.bars
			.map(b => {
				need(Number.isFinite(b.value), `bars 的 value 要是数字：${b.label}`);
				return `<div><span>${esc(b.label)}</span><b>${esc(b.display ?? b.value)}</b><i><s style="width:${Math.max(1, Math.min(100, (b.value / max) * 100)).toFixed(1)}%"></s></i></div>`;
			})
			.join('')}</div>`;
	}
};

const HINT = { tabs: '点上面的按钮切换', checklist: '可以直接勾选，刷新后清空', reveal: '先自己想，再点开看' };

export function renderFigure(key, f, prefix, withCss) {
	need(TYPES[f.type], `不认识的图类型：${f.type}`);
	need(f.title && f.caption, `${key} 缺 title 或 caption`);
	const id = `jrf-${prefix}-${key}`;
	const body = TYPES[f.type](f, id);
	const hint = HINT[f.type] ? ` <small>${HINT[f.type]}</small>` : '';
	return `<div class="jrf" role="group" aria-label="${esc(f.title)}">${withCss ? `<style>${CSS}</style>` : ''}<p class="jrf-t">${esc(f.title)}${hint}</p>${body}<p class="jrf-c">${esc(f.caption)}</p></div>`;
}

export function renderChapter(md, spec, prefix) {
	const used = new Set();
	const out = md.replace(/<!-- figure:([\w-]+) -->[\s\S]*?<!-- \/figure -->/g, (_, key) => {
		need(spec[key], `正文引用了没有定义的图：${key}`);
		need(!used.has(key), `同一张图放了两次：${key}`);
		const html = renderFigure(key, spec[key], prefix, used.size === 0);
		used.add(key);
		return `<!-- figure:${key} -->\n${html}\n<!-- /figure -->`;
	});
	const unused = Object.keys(spec).filter(k => !used.has(k));
	need(!unused.length, `有图没放进正文：${unused.join(', ')}`);
	return out;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
	const args = process.argv.slice(2);
	const check = args.includes('--check');
	const [onlyBook, onlyChapter] = args.filter(a => !a.startsWith('--'));
	let failed = 0;
	let count = 0;
	for (const book of readdirSync(SPECS).filter(b => !onlyBook || b === onlyBook)) {
		for (const file of readdirSync(join(SPECS, book)).filter(f => f.endsWith('.json'))) {
			const chapter = file.replace('.json', '');
			if (onlyChapter && chapter !== onlyChapter) continue;
			const path = join(WIKI, book, `${chapter}.md`);
			try {
				need(existsSync(path), '没有对应的章节正文');
				const md = readFileSync(path, 'utf-8');
				const next = renderChapter(md, JSON.parse(readFileSync(join(SPECS, book, file), 'utf-8')), `${book.split('-').map(w => w[0]).join('')}${chapter.slice(0, 2)}`);
				if (next !== md) {
					if (check) throw new Error('正文里的图不是最新的，重新运行本脚本');
					writeFileSync(path, next);
				}
				count += 1;
			} catch (e) {
				failed += 1;
				console.error(`❌ ${book}/${chapter}: ${e.message}`);
			}
		}
	}
	console.log(`${failed ? '⚠️' : '✅'} ${count} 章配图${check ? '检查通过' : '已写入'}${failed ? `，${failed} 章失败` : ''}`);
	process.exit(failed ? 1 : 0);
}

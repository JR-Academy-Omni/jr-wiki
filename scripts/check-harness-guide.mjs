#!/usr/bin/env node
// 检查 Harness Engineering 教程：文章里的 Python 代码块按顺序拼起来，要和 examples/ 里能跑的源文件一致。
import { readFileSync, readdirSync } from 'node:fs';

const book = new URL('../src/content/wiki/harness-engineering/', import.meta.url);
const code = new URL('../examples/harness-engineering/', import.meta.url);
const pairs = { 29: 'mini_harness.py', 30: 'guarded_harness.py', 31: 'resumable_harness.py', 32: 'eval_harness.py',
	52: 'retry_harness.py', 53: 'compact_harness.py', 54: 'mcp_server.py', 55: 'trace_report.py', 56: 'subagent_harness.py' };
// 只忽略空行，块与块之间的空行没法从文章里还原
const lines = (text) => text.split('\n').filter((line) => line.trim());

let failed = false;
for (const [order, file] of Object.entries(pairs)) {
	const name = readdirSync(book).find((item) => item.startsWith(`${order}-`));
	const article = readFileSync(new URL(name, book), 'utf8');
	const blocks = [...article.matchAll(/^```python\n([\s\S]*?)^```$/gm)].map((match) => match[1]);
	const got = lines(blocks.join('\n'));
	const want = lines(readFileSync(new URL(file, code), 'utf8'));
	const at = want.findIndex((line, i) => line !== got[i]);
	if (at === -1 && got.length === want.length) {
		console.log(`✓ ${name} 和 ${file} 一致（${blocks.length} 段）`);
	} else {
		failed = true;
		const i = at === -1 ? want.length : at;
		console.error(`✗ ${name} 和 ${file} 不一致\n  源文件：${want[i]}\n  文章：  ${got[i]}`);
	}
}
process.exit(failed ? 1 : 0);

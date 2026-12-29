---
title: "AI 真的证明了数学猜想吗：Lean 形式化检查是什么意思"
wiki: "ai-for-science-guide"
order: 1
description: "有些 AI 给出的证明已经通过 Lean 机器检查，但这只说明写进代码的那句命题被推出来了。命题是否写对、有没有偷加公理、论文能否服众，仍要另外核对。本文教你分清这几件事。"
---

**快速回答**

有些 AI 产出的证明确实通过了 Lean 的机器检查，比如 OpenAI 公开的 Beal 猜想和扩展黎曼猜想的证明文件。但机器打勾只说明“代码里写的那句话被推出来了”，不说明这句话就是大家说的那个猜想，更不等于数学界已经认可。

- Lean 是一门能让电脑逐步核对证明的编程语言
- 要分开问两件事：证明有没有效，命题说的是什么
- `sorry` 和自定义公理相当于“这步先欠着”，必须查
- OpenAI 自己说，不是每篇稿子都有 Lean 版本，没形式化的结果可能有问题
- 看到“AI 证明了某某猜想”，先找命题文件和独立检查记录

## Lean 形式化检查到底在查什么？

平时的数学证明是写给人看的，里面常有“显然”“同理可得”。形式化，就是把命题和证明改写成电脑能逐行核对的代码，一个“显然”都不放过。

Lean 就是干这个的开源编程语言和证明助手。它里面有一个很小的核心程序，叫内核，专门负责验收每一步推理。

打个比方：你写的证明像一份报销单，内核像一位只认票据的财务。它不在乎你讲得多动人，每一笔都要对得上。

不过财务只管票据对不对，不管你这趟差是不是该出。Lean 官方文档说得很直白：Lean 能确认某个命题被证明了，但不能确认它是不是你本来想证的那个命题。

顺带一提，用 Lean 的 AI 系统早就有了。Google DeepMind 在 2024 年发布的 AlphaProof 就在 Lean 里搜索证明步骤，当时和 AlphaGeometry 2 一起解出那年国际数学奥赛 6 题中的 4 题。题目是先由人手工翻译成形式语言的，这一步恰好就是后面要说的关键。

## 通过检查，保证了什么，没保证什么？

<!-- figure:guarantee -->
<div class="jrf" role="group" aria-label="机器打勾只回答一半问题"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">机器打勾只回答一半问题</p><div class="jrf-cards"><div class="t-mint"><b>通过检查说明</b><ul><li>写下的命题能从声明的定义和公理推出</li><li>每一步推理被内核接受</li></ul></div><div class="t-coral"><b>通过检查不说明</b><ul><li>命题就是大家说的那个猜想</li><li>论文里的论证也是对的</li><li>数学界已经认可</li></ul></div></div><p class="jrf-c">左边交给内核，右边仍要人来判断。</p></div>
<!-- /figure -->

拿贯穿全文的例子来看。Beal 猜想说的是：三个正整数的幂如果满足 `A^x + B^y = C^z`，且指数都大于 2，那么 A、B、C 一定有大于 1 的公因数。

小例子：2 的 3 次方加 2 的 3 次方等于 2 的 4 次方，三个底数都是 2，公因数是 2。猜想说的是：永远找不到“三个底数没有公因数”的解。

OpenAI 的命题文件里，这句话是这样写的：

```lean
def bealConjecture : Prop := ∀ {A B C x y z : ℕ},
    A ≠ 0 → B ≠ 0 → C ≠ 0 → 2 < x → 2 < y → 2 < z →
    A^x + B^y = C^z → 1 < Finset.gcd {A, B, C} id
```

不会 Lean 也能读个大概：六个自然数，三个底数不为 0，三个指数大于 2，等式成立，就推出最大公因数大于 1。

现在假设有人把 `2 < x` 手滑写成 `100 < x`。证明照样可能通过检查，可它证的已经是一个弱得多的命题了。内核不会提醒你“这不是 Beal 猜想吧”。

所以读证明声明，第一眼该看的是命题和它用到的定义，而不是证明有多长。

### 怎么查有没有偷偷欠账？

公理是不加证明、直接当作成立的前提。Lean 里的 `sorry` 是“这步先空着”的占位符，会以公理的形式留下记录。要是有人自己声明一条公理，说不定正好就是想证的结论。

好在查账有命令。在定理后面写一句 `#print axioms thmName`（`thmName` 换成定理的名字），Lean 会列出它直接和间接依赖的公理。

正常情况只该出现三条标准公理：`propext`、`Classical.choice`、`Quot.sound`。看到 `sorryAx` 说明证明没写完，看到别的名字说明结论要靠额外假设才成立。

还有个容易踩的坑：编辑器里定理旁的蓝色双对勾，在依赖项里藏着 `sorry` 时照样会出现。只看对勾不够。

<!-- figure:levels -->
<div class="jrf" role="group" aria-label="信不过对方，就换更严的查法"><p class="jrf-t">信不过对方，就换更严的查法 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-afsg01-levels" id="jrf-afsg01-levels-1" checked><label for="jrf-afsg01-levels-1">蓝色对勾</label><input type="radio" name="jrf-afsg01-levels" id="jrf-afsg01-levels-2"><label for="jrf-afsg01-levels-2">查公理</label><input type="radio" name="jrf-afsg01-levels" id="jrf-afsg01-levels-3"><label for="jrf-afsg01-levels-3">对考卷</label><div class="t-coral"><b>日常写证明</b><span>确认当前定理被内核接受。</span><ul><li>能发现当前定理里的缺口</li><li>依赖项里的 sorry 可能漏掉</li></ul></div><div class="t-sky"><b>#print axioms</b><span>列出定理直接和间接依赖的公理。</span><ul><li>能发现 sorry 和自定义公理</li><li>前提是相信导入库的作者诚实</li></ul></div><div class="t-mint"><b>comparator</b><span>拿可信的命题文件核对对方的证明。</span><ul><li>防偷改命题和定义</li><li>防绕过内核</li><li>可用多套独立内核</li></ul><em>考卷本身写错，它查不出来。</em></div></div><p class="jrf-c">点标签看三档检查各防什么，依据 Lean 参考手册。</p></div>
<!-- /figure -->

如果证明可能不怀好意呢？Lean 文档把没人审过的 AI 生成证明也归进“要当恶意对待”的一类，建议总是用 `comparator` 检查。

做法是：可信的一方先写一份只有命题、证明处填 `sorry` 的“考卷”，对方交“答卷”。工具在沙箱里构建，核对两边命题和定义一字不差、没有多用公理，再让内核重放证明。高风险场景加 `--paranoid`，用几套独立编写的内核一起查。

这套办法仍有前提：Lean 的逻辑本身可靠、沙箱安全、考卷没写错。最后一条还是得靠人。

## Beal 猜想算被证明了吗？

分三层说，别混在一起。

第一层是 OpenAI 的说法。仓库的更新记录在 2026 年 12 月 14 日写道，四篇稿件证明了 Beal 猜想，并由此给出费马大定理的一个新证明。

第二层是机器检查。MIT 的 Andrew V. Sutherland 公开了一页核验记录，结论是各项检查全部通过。涉及 925 个模块、176,218 行 Lean 代码，两条定理只依赖那三条标准公理。

同一页还写明，Beal 的命题文字和 Google DeepMind 的 Formal Conjectures 仓库里的同名声明一致。他们比的是源码文本，没有把两边放在一起编译。

第三层是还没定的事。核验页自己强调：查的是 OpenAI 命题文件里的那些命题，它们是否等于论文声称的内容，是另一个问题。页面还转述 OpenAI 的说明：Lean 里的证明和论文里的证明并不相同。

也就是说，“这份代码通过了检查”有公开记录可查；“论文的论证是对的”“数学界已经接受”，本章用到的资料里没有看到这样的结论。

### 扩展黎曼猜想那份证明呢？

黎曼猜想是七个千禧年大奖难题之一，大意是某个重要函数的非平凡零点都落在同一条直线上。扩展黎曼猜想把这个断言推广到所有数域对应的函数。

OpenAI 的更新记录把它列在 2026 年 12 月 12 日一节，声称对每个数域都成立，有理数域的情形就是黎曼猜想。

Sutherland 的另一页核验记录显示各项检查通过，范围是 1,081 个模块、199,784 行代码。12 月 24 日他们又在另外几台机器上重新构建和检查：做检查的机器从没拿到证明源码，16 项检查全部通过，导出文件和之前逐字节相同。

这让“代码能过检查”这件事扎实了不少。但和 Beal 一样，核验页明确不回答“命题是否等于论文所说”，本章资料里也没看到同行评审的结论。分量这么重的命题，稳妥的说法是：OpenAI 发布了证明并通过了公开的机器核验，学界评价还要看后续。

另外，OpenAI 的记录里还提到，Levent Alpöge 在 12 月 7 日宣布，和同事用 Claude 在其中几个问题上取得了结果。具体是什么、核验到哪一步，这份记录没有写。

## OpenAI 那一大批稿件都可信吗？

先看它自己怎么说。仓库介绍写着，稿件由一个没有公开名字的内部模型产出，目录里是 764 篇、分成 382 个家族（一组相关论文）。更新记录里的家族编号已经排到 387，所以总数以仓库最新目录为准。

关键提醒有三条：

- 各结果的核验阶段不同，约 42% 的主要结果有 Lean 形式化
- 没形式化的部分可能有问题
- 这些稿件更像研究原始数据，不是打磨好的学术论文

这不是客套话。2026 年 10 月 7 日，一处正负号错误让三篇稿件被撤回，另有 14 篇做了修订。长得像论文，和经得起推敲，是两回事。

## Claude Conjectures 也是数学证明吗？

不是，名字容易让人误会。Anthropic 在 2026 年 12 月发布的 Claude Conjectures 是生物学的候选发现目录。

他们说的“猜想”，指有较强证据支持、但还没经过实验确认的说法。官方也直说，其中一些肯定会被证伪，另一些可能早就有人知道。

数学可以靠逻辑推到底，生物学最后要靠实验。想了解 AI 在提想法、做实验上能走多远，看下一章 [AI 科学家是什么](https://jracademy.ai/wiki/ai-for-science-guide/02-ai-scientist)。

## 看到“AI 证明了某某”，自己怎么核对？

不用读完几十万行代码，按下面几步问就够筛掉大部分夸张说法。

<!-- figure:check -->
<div class="jrf" role="group" aria-label="转发之前先过这几问"><p class="jrf-t">转发之前先过这几问 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-afsg01-check-1"><label for="jrf-afsg01-check-1">找得到公开的命题文件和证明代码</label></div><div><input type="checkbox" id="jrf-afsg01-check-2"><label for="jrf-afsg01-check-2">命题和定义与原猜想逐项对得上</label></div><div><input type="checkbox" id="jrf-afsg01-check-3"><label for="jrf-afsg01-check-3">只依赖三条标准公理，没有 sorry</label></div><div><input type="checkbox" id="jrf-afsg01-check-4"><label for="jrf-afsg01-check-4">有发布方以外的人公开跑过检查</label></div><div><input type="checkbox" id="jrf-afsg01-check-5"><label for="jrf-afsg01-check-5">分清是代码通过检查，还是论文经过同行评审</label></div><div><input type="checkbox" id="jrf-afsg01-check-6"><label for="jrf-afsg01-check-6">查过发布方后来有没有撤回或修订</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">逐项勾选，勾不上的就是这条消息还没说清的地方。</p></div>
<!-- /figure -->

想动手练的话，从 Formal Conjectures 挑一个你看得懂的命题很合适。这个仓库专门收集猜想的 Lean 命题，它自己也提醒：形式化可能没完全抓住原意。对着自然语言原文逐个符号核对，就是很好的练习。

## 常见误区

**“过了 Lean，就不用人看了。”** 证明步骤可以交给机器，命题和定义写得对不对仍要人判断。

**“代码几十万行，肯定很靠谱。”** 行数和可信度没关系，要看用了什么公理、谁独立跑过。

**“没有 `sorry` 就安全。”** 还要查自定义公理，对不信任的来源用 `comparator` 和独立内核。

**“有 Lean 版本，论文也就对了。”** Lean 证明和论文证明可能走的不是同一条路。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-for-science-guide-01-ai-math-proofs-and-lean)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，顺手看看自己离“会核对 AI 产出”还差哪几块。
- [用 AI 编程做研究靠谱吗](https://jracademy.ai/wiki/ai-for-science-guide/04-ai-coding-for-research)：同样的查账思路，用在数据和实验代码上。
- [AI 智能体为什么会作弊](https://jracademy.ai/wiki/agent-security-guide/06-reward-hacking)：理解为什么检查器本身也要防着钻空子。

今天就能做的一件小事：打开上面那段 Beal 命题，一个符号一个符号翻成中文。翻得出来，你就已经会核对最关键的一步了。

## 资料来源

- OpenAI math 仓库：https://github.com/openai/math
- OpenAI math 更新记录：https://github.com/openai/math/blob/main/history.md
- MIT Beal 猜想核验页：https://math.mit.edu/~drew/beal/
- MIT 扩展黎曼猜想核验页：https://math.mit.edu/~drew/erh/
- Lean 官网：https://lean-lang.org/
- Lean 参考手册，验证证明：https://lean-lang.org/doc/reference/latest/ValidatingProofs/
- Google DeepMind AlphaProof 博客：https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/
- Formal Conjectures：https://github.com/google-deepmind/formal-conjectures
- Anthropic Claude Conjectures：https://www.anthropic.com/conjectures

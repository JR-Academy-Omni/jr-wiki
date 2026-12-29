---
title: "AI 科学家是什么：从提问题到写论文，哪些环节真能交给 AI"
wiki: "ai-for-science-guide"
order: 2
description: "AI 科学家指能串起想法、实验、分析和写作的智能体系统。它能交出像样的初稿和候选想法，但独立评价发现过查新不准、实验报错、引用陈旧等问题，结论仍要由人核对和负责。"
---

**快速回答**

“AI 科学家”是指把提想法、做实验、分析数据、写论文串起来自动跑的 AI 系统。四个环节它都能出活，但每一环都可能出错，所以更像一个手脚很快、需要你盯着的研究助理。

- 想法环节能给候选方向，好不好要靠实验说话
- 实验和分析目前主要在能用代码或自动设备操作的问题上跑得通
- 写作最容易“看着像论文”，引用和数字要逐条查
- 学生入门，从文献整理和复现别人的结果开始最稳

## AI 科学家到底是什么？

智能体，就是能自己分步做事、调用工具、根据结果决定下一步的 AI 程序。AI 科学家是一组这样的程序按研究流程排好班：查文献、提假设、写代码跑实验、看结果、写报告。

它不是一个更聪明的聊天框。聊天框答完一句就停，它会接着干，一次可以跑很多步。

为了好懂，全章用一个例子：假设你想弄清“某种数据增强方法，能不能让小数据集上的图片分类更准”。数据增强就是把已有图片翻转、裁剪一下，多造些训练样本。

### 它是怎么一步步干活的？

<!-- figure:loop -->
<div class="jrf" role="group" aria-label="每一环的错都会传给下一环"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">每一环的错都会传给下一环</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>想法</b><span>查文献、提假设。你来查新。</span></li><li class="t-sky"><span class="jrf-n">2</span><b>实验</b><span>改代码、跑对比。你来查设置和报错。</span></li><li class="t-mint"><span class="jrf-n">3</span><b>分析</b><span>算指标、画图。你来核数字。</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>写作</b><span>起草报告。你来核引用和结论。</span></li></ol><p class="jrf-c">按顺序看四个环节，每步后面是你该把的关。</p></div>
<!-- /figure -->

放到例子里：它先搜别人做过什么，提出“换一种增强方式可能有效”；再改训练代码、跑对比；然后画图表、算差距；最后写成报告。

这条链子的麻烦在于，前一环的错会传给后一环。查新漏了一篇文献，后面做得再漂亮，也可能是在重新发明轮子。

## 提想法：AI 能想出新问题吗？

能给出值得一试的候选。Google 在 2025 年 2 月介绍的 AI co-scientist，是一个基于 Gemini 2.0 的多智能体系统：科学家用自然语言给出目标，它生成假设和实验方案，几个角色互相批评、排名、改进。

Google 报告说，它为急性髓系白血病提出的老药新用候选，在多个细胞系实验里显示抑制效果。注意，这是厂商自己的报告，细胞实验离临床用药还很远。

另一个例子是细菌基因传播机制。它独立提出的解释，和一个实验室做出但还没公开的发现一致。系统是辅助角色，实验证据来自人类团队原来的工作。

对你的例子来说：让它列十个可能的改进方向很划算，但“这个方向是不是早有人做过”得自己再搜一遍。

## 做实验和分析：它跑得动吗？

在机器学习这类“实验就是跑代码”的领域，已经能跑起来。Sakana AI 说他们的系统给定大方向后，能自己找文献、设计和编程做实验，并写完整篇论文；他们也写明，目前限于计算类实验。

数据分析这边，Kosmos 的论文称：给它一个开放目标和数据集，最长跑 12 小时，平均每次执行 42,000 行代码、读 1,500 篇论文。

论文里，独立科学家认为报告中 79.4% 的陈述是准确的。反过来算，大约五句里有一句没通过。它的好处是每条陈述都标了对应代码或原始文献，方便你回头查。

复现别人的工作，难度比想象的大。2025 年 4 月的 PaperBench 让智能体从零复现 20 篇 ICML 2024 论文，当时测到的最好成绩平均只有 21.0%，也没超过人类博士的基线。这是那时模型的水平，现在的数字本章资料里没有。

真实的化学实验也有类似故事。据 TechCrunch 报道，Molecule.one 和 Google DeepMind 的项目里，AI 和人都在实验前漏掉了两种原料不相容，研究者还发现 AI 解读引用文献时有幻觉。幻觉就是一本正经地说了没有的事。细节见下一章 [自动化实验室](https://jracademy.ai/wiki/ai-for-science-guide/03-self-driving-labs)。

### 天文爱好者用 Codex 找行星，说明了什么？

OpenAI 介绍过两位业余天文爱好者的经历。其中 Kevin Bond 是 OpenAI 的工程师，用 Codex 在开普勒望远镜约 100,000 颗恒星的公开数据里找“周期性变暗”，因为行星从恒星前面经过会挡掉一点光。

他的程序标出 200 多个信号，其中 10 个对应已确认的行星，这让他相信方法能认出目标。随后 SETI 研究所的一位天文学家独立搜索，找到了其中两个同样的信号。

重点是：它们是候选，不是已确认的行星。星星变暗还可能是两颗恒星互相遮挡，或仪器温度变化。确认可能要几个月到几年。

这个流程很值得照抄：用已知答案检验工具，再请人独立复查，最后老实叫它“候选”。

## 写论文：AI 写的能过审吗？

有过一次，但要看清条件。Sakana AI 向 ICLR 2025 的一个研讨会（workshop，比主会议规模小、门槛不同）投了全自动生成的稿件，其中一篇平均 6.33 分，超过了人类稿件的平均录用线。

他们事先征得组织方同意，并约定录用后撤稿，后来也撤了。相关工作之后发表在 Nature。他们自己列出的局限包括：想法有时很浅、方法严谨性和复杂代码吃力、会编出错误引用或重复图表。

独立评价更冷静。2025 年 2 月首次提交的一篇评测（时间早于 v2）发现：42% 的实验因代码错误失败；查新常把成熟概念当新东西；稿件引用中位数只有 5 条且多半陈旧；有些出现编造的数值结果。

同一篇评测也承认它是研究自动化的一大步：一篇完整论文花 6 到 15 美元、人工约 3.5 小时，质量像赶出来的本科生论文。

<!-- figure:systems -->
<div class="jrf" role="group" aria-label="四个例子，证据强度各不相同"><p class="jrf-t">四个例子，证据强度各不相同 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-afsg02-systems" id="jrf-afsg02-systems-1" checked><label for="jrf-afsg02-systems-1">Sakana</label><input type="radio" name="jrf-afsg02-systems" id="jrf-afsg02-systems-2"><label for="jrf-afsg02-systems-2">Google</label><input type="radio" name="jrf-afsg02-systems" id="jrf-afsg02-systems-3"><label for="jrf-afsg02-systems-3">Kosmos</label><input type="radio" name="jrf-afsg02-systems" id="jrf-afsg02-systems-4"><label for="jrf-afsg02-systems-4">找行星</label><div class="t-coral"><b>AI Scientist</b><span>从想法到论文的全流程，限于计算实验。</span><ul><li>一篇研讨会稿件过了录用线后撤回</li><li>独立评测发现实验报错和查新问题</li></ul><em>独立评测的提交时间早于 v2。</em></div><div class="t-sky"><b>AI co-scientist</b><span>帮科学家生成假设和实验方案。</span><ul><li>部分假设有实验支持</li><li>过程有专家参与</li></ul><em>结果来自厂商博客。</em></div><div class="t-mint"><b>数据驱动发现</b><span>读文献、跑分析、写带出处的报告。</span><ul><li>陈述可追到代码或文献</li><li>79.4% 的陈述被判准确</li></ul><em>数字来自作者论文。</em></div><div class="t-sunshine"><b>爱好者用 Codex</b><span>在公开光变数据里找周期性变暗。</span><ul><li>用已知行星检验程序</li><li>两个信号被独立搜到</li></ul><em>仍是候选，尚未确认。</em></div></div><p class="jrf-c">点标签看每个例子做到哪、由谁说的。</p></div>
<!-- /figure -->

## 哪些能交出去，哪些得自己扛？

适合交出去的：

- 按主题收集、归类文献，再由你抽查原文
- 写样板代码、批量跑对比实验、画初版图
- 整理实验记录，起草方法部分

得自己扛的：研究问题值不值得做、结果能不能支持结论、引用是否真实、署名和责任。

投稿和署名要按目标期刊或会议的现行规定来，能不能用 AI、要怎么声明，投稿前去官网读原文。本章资料里没有收各家条款，不替你下结论。

不适合硬上的情况：你自己还看不懂这个领域。看不懂就查不出错，它写得越流畅，你越容易信。

## 学生从哪里开始？

从“文献整理 + 复现”起步。挑一篇公开了代码和数据的小论文，让 AI 帮你读、帮你搭环境，你负责对数字。对得上，说明你掌握了流程；对不上，找原因本身就是很好的训练。

<!-- figure:start -->
<div class="jrf" role="group" aria-label="第一次复现，照这张单子走"><p class="jrf-t">第一次复现，照这张单子走 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-afsg02-start-1"><label for="jrf-afsg02-start-1">选一篇公开代码和数据的小论文</label></div><div><input type="checkbox" id="jrf-afsg02-start-2"><label for="jrf-afsg02-start-2">先写下你预期看到什么数字</label></div><div><input type="checkbox" id="jrf-afsg02-start-3"><label for="jrf-afsg02-start-3">让 AI 解释代码，你抽查关键几段</label></div><div><input type="checkbox" id="jrf-afsg02-start-4"><label for="jrf-afsg02-start-4">跑出结果，和论文表格逐项对</label></div><div><input type="checkbox" id="jrf-afsg02-start-5"><label for="jrf-afsg02-start-5">差异写清原因，查不出就写查不出</label></div><div><input type="checkbox" id="jrf-afsg02-start-6"><label for="jrf-afsg02-start-6">记下哪些步骤是 AI 做的</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">做完一项勾一项。</p></div>
<!-- /figure -->

具体怎么固定环境、怎么留痕，见 [用 AI 编程做研究靠谱吗](https://jracademy.ai/wiki/ai-for-science-guide/04-ai-coding-for-research)。

## 常见误区

**“过了同行评审，说明 AI 能独立做科研了。”** 上面那次是研讨会、三篇里过线一篇，远没到这个结论。

**“带引用就是查证过。”** 引用可能编造、过时，或者原文并不支持那句话。

**“准确率接近八成，够用了。”** 研究结论里混进一句错的，整条推理都可能歪。

**“它给的想法没见过，所以是新的。”** 没见过不等于没人做过，查新要自己做。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-for-science-guide-02-ai-scientist)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，方便你看清动手跑实验前还缺什么。
- [AI 证明数学猜想是怎么回事](https://jracademy.ai/wiki/ai-for-science-guide/01-ai-math-proofs-and-lean)：看看哪类结论可以交给机器验收。
- [智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)：想判断一个系统到底行不行，先学会测它。

今晚就能做：找一篇你读过的论文，让 AI 列出它的三个主要结论和对应证据，再自己翻原文核对一遍。

## 资料来源

- AI Scientist-v2 论文：https://arxiv.org/abs/2504.08066
- Sakana AI 关于 Nature 论文的说明：https://sakana.ai/ai-scientist-nature/
- 对 AI Scientist 的独立评测：https://arxiv.org/abs/2502.14297
- Google Research AI co-scientist 博客：https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/
- Kosmos 论文：https://arxiv.org/abs/2511.02824
- OpenAI 天文爱好者找行星：https://openai.com/index/searching-for-distant-planets-with-astra/
- PaperBench 论文：https://arxiv.org/abs/2504.01848
- TechCrunch 对 Molecule.one 实验的报道：https://techcrunch.com/2026/11/30/ai-is-close-to-making-real-world-scientific-discoveries-on-its-own/

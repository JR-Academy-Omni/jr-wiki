---
title: "自动化实验室是什么：AI 怎么自己设计、动手和修正实验"
wiki: "ai-for-science-guide"
order: 3
description: "自动化实验室把实验设计、机器人执行、结果测量和下一轮决策连成闭环。AI 负责挑下一批实验，设备负责动手。它适合可重复、可自动测量的问题，但系统报告的发现仍要由人独立确认。"
---

**快速回答**

自动化实验室（self-driving lab）是让 AI 决定做什么实验、让机器人去做、读回结果再决定下一步的系统。它的本事在于转得快、记得全，弱点是测量和分析一旦错了，整个循环会带着错往下跑。

- 核心是闭环：提假设、动手、测量、更新
- 挑下一批实验常用贝叶斯优化，省着试
- 公开案例里，人仍在改方案、备试剂、查问题
- “发现了新东西”要靠独立确认，不能只听系统自己说
- 软件工程师可以从 PyLabRobot 和 BayBE 入门

## 自动化实验室到底是什么？

普通的自动化设备是“照单执行”：你写好步骤，它重复一千遍。自动化实验室多了一步，看完结果自己决定下一张单子写什么。

一篇 2026 年的综述这样概括：它把实验设计、自动执行和基于数据的决策闭合成环。同一篇也点出难处：每次行动很贵，反馈有噪声还来得晚，有严格的安全限制，环境还会漂移。

漂移就是设备、试剂状态慢慢变化，同样的操作今天和下周结果不一样。

## 那个“闭环”怎么转？

<!-- figure:loop -->
<div class="jrf" role="group" aria-label="结果回到起点，下一轮才会更聪明"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">结果回到起点，下一轮才会更聪明</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>提假设</b><span>决定下一批试什么条件。</span></li><li class="t-sky"><span class="jrf-n">2</span><b>机器人做</b><span>校验方案后自动执行。</span></li><li class="t-mint"><span class="jrf-n">3</span><b>测量</b><span>仪器读数并分析。</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>更新</b><span>用新数据改估计，回到第一步。</span></li></ol><p class="jrf-c">四步走完回到第一步，循环往复。</p></div>
<!-- /figure -->

“更新”这一步最关键。没有它，只是一条更快的流水线；有了它，每一轮都在利用上一轮学到的东西。

所以设计系统时要先想清楚：每一轮读回什么数据、怎么判断这次测量算数、什么情况下停下来叫人。仪器报错的那一组如果被当成“效果很差”喂给模型，下一轮就可能绕开一个本来不错的区域。

### 贝叶斯优化是什么？拿调咖啡打比方

假设你想调出一杯好喝的浓缩咖啡，能调研磨粗细、水温、粉量。把组合全试一遍，咖啡豆先见底，你也先心悸。

贝叶斯优化的思路是：根据已经喝过的几杯，建一个“哪里可能好喝”的估计模型，再挑下一杯。

挑的时候要平衡两件事。一是在已知不错的设置附近继续微调，叫利用；二是去没试过的区域看看，叫探索。只利用容易困在“还行”，只探索等于瞎蒙。

这个比喻不是硬凑的，开源库 BayBE 的说明里，就把“找好喝的浓缩咖啡机设置”列为用途之一。它的循环写出来很短：

```python
from baybe import Campaign

campaign = Campaign(searchspace, objective, recommender)
df = campaign.recommend(
    batch_size=3
)
```

这里 `searchspace` 是可调参数和取值范围，`objective` 是目标，`recommender` 是选点策略，都要先定义好。你做完这三组实验，把分数填进表里，再调用 `campaign.add_measurements(df)`，下一次推荐就会参考它们。

换成化学反应，把水温换成压力、溶剂，把好喝程度换成产率，结构一模一样。

## 有哪些公开案例？

**蛋白合成。** OpenAI 在 2026 年 2 月介绍，他们和 Ginkgo Bioworks 把 GPT‑5 接到云实验室，做无细胞蛋白合成（不养活细胞，在试管混合液里造蛋白）。

六轮闭环里，系统在 580 块自动化实验板上测了超过 36,000 种反应配方，报告蛋白生产成本降低 40%。这是厂商自己发布的结果，并且写明只验证了一种蛋白 sfGFP 和一套系统，实验方案改进和试剂处理仍需要人监督。

一个很值得学的细节：实验执行前有程序化校验，挡掉那些纸面上合理、机器根本做不出来的方案。

**有机化学。** 据 TechCrunch 报道，Molecule.one 和 Google DeepMind 把 Gemini 4 Argon 接到前者的 Maria 平台。系统设计了 384 个实验，目标反应一开始没有实现，人类化学家查出两种初始原料不相容。

换掉有问题的原料后，96 次尝试成功 37 次，最后一轮 7 个实验里 6 个得到目标变化。团队发的是预印本，也就是还没经过同行评审的论文。

**把人话变成机器步骤。** 美国西北太平洋国家实验室的 AutoLabs，把自然语言需求翻译成移液机器人能执行的方案，多个智能体分工并自我纠错。

他们的测试发现，推理能力是最决定性的因素：换上强推理模型，配料用量计算的误差减少超过 85%。在复杂的多步任务上，F1 超过 0.89。F1 是兼顾“别漏步”和“别错步”的综合分，满分为 1。

另外，Periodic Labs 和 Lila 这些公司也公开表示在建 AI 加自动实验室的系统，官网讲的是目标和定位，成果要另看证据。

## 为什么结果一定要独立确认？

有个绕不开的例子。2023 年 Nature 上一篇论文（Szymanski 等）报告，自动实验室自主发现了 43 种新材料。

2024 年 3 月，PRX Energy 发表了一篇批评文章，逐个讨论这 43 个产物，指出分析中有四类常见缺陷，结论是那项工作里并没有发现新材料。作者认为约三分之二很可能是已知的“成分无序”版本。

成分无序可以这样理解：预测说几种元素各坐各的固定座位，实际上它们在抢同一批座位，做出来的常常是早就认识的合金或固溶体。

批评者还指出，对粉末 X 射线衍射数据做自动精修还不可靠。简单说，机器“验货”这一环没过关。

本章只拿到了批评文章，没拿到原论文和原作者回应，所以请把它读作一方有详细论证的质疑。顺带一提，TechCrunch 回顾伯克利和 DeepMind 2023 年的自动实验室时，说的是 57 个目标材料做出 36 个，和 43 这个数字口径不同，要引用请回到原论文核对。

<!-- figure:confirm -->
<div class="jrf" role="group" aria-label="系统报告“发现新材料”，你先问什么"><p class="jrf-t">系统报告“发现新材料”，你先问什么 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>数据分析是谁做的？</summary><div>如果只有自动分析，要请懂这种表征方法的人复查原始数据。</div></details><details><summary>这东西以前真的没有吗？</summary><div>查已知化合物和无序固溶体，预测里有序不代表做出来也有序。</div></details><details><summary>别人能重做出来吗？</summary><div>看有没有公开步骤和原始数据，以及独立团队的结果。</div></details></div><p class="jrf-c">先自己想，再点开看答案。</p></div>
<!-- /figure -->

## 什么时候适合用，什么时候别用？

<!-- figure:fit -->
<div class="jrf" role="group" aria-label="目标测得清、步骤能自动，才值得搭闭环"><p class="jrf-t">目标测得清、步骤能自动，才值得搭闭环</p><div class="jrf-cards"><div class="t-mint"><b>适合</b><ul><li>参数多，组合试不完</li><li>结果能自动打分</li><li>步骤机器做得稳</li><li>单次实验负担得起</li></ul></div><div class="t-coral"><b>先别用</b><ul><li>说不清怎样算成功</li><li>关键测量靠人眼判断</li><li>总共没几种组合</li><li>安全措施还没到位</li></ul></div></div><p class="jrf-c">对照自己的问题看哪边的条目多。</p></div>
<!-- /figure -->

一句话判断：如果你还说不清“怎样算成功”，先别急着买机器人。机器会很勤奋地优化一个错的指标。

组合只有十来种的话，手工做完往往更快，搭闭环的功夫不划算。涉及危险化学品或生物材料时，安全审批和人工把关不能省。

## 软件工程师从哪里入门？

不需要先有一间实验室。两个开源库可以上手：

- PyLabRobot：纯 Python 库，用同一套接口控制移液机器人、读板仪等设备，支持在 Jupyter 里一条条试指令。接真机前看清它的免责声明：用固件驱动风险自负，保修问题要问设备厂商。
- BayBE：用 `pip install baybe` 安装，做实验设计的贝叶斯优化。可以先拿一个你自己知道答案的函数当“假实验”练循环。

实验室缺的不少是软件活：执行前校验、记录每一步、失败了能恢复、数据能追溯。这些你写后端时早就练过。想了解 AI 怎么调用外部设备和工具，可以看 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。

## 常见误区

**“自动化实验室就是没有人。”** 上面的公开案例里，人都在改方案、处理试剂或排查问题。

**“实验做得多，结论就可靠。”** 测量方法有系统性偏差时，做得越多只是错得越稳。

**“模型说合成成功，就是成功。”** 表征分析要单独验证，最好由别人用别的方法再查。

**“发布了成绩，就能推广到别的体系。”** 一种蛋白上的结果，换一种未必成立。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-for-science-guide-03-self-driving-labs)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，看看自己离写好这类工程系统还差什么。
- [AI 科学家是什么](https://jracademy.ai/wiki/ai-for-science-guide/02-ai-scientist)：闭环之外的想法和写作环节。
- [机器人为什么先在仿真里练](https://jracademy.ai/wiki/embodied-ai-guide/02-robot-simulation-sim2real)：和实验室一样，都要面对理想和现实的落差。

现在就能动手：列出你手头一个要“调参数”的问题，写清可调项、取值范围和打分方式。这三样写得出来，闭环就有了起点。

## 资料来源

- 软物质自动化实验室综述：https://arxiv.org/abs/2601.17920
- BayBE 说明：https://github.com/emdgroup/baybe
- PyLabRobot 说明：https://github.com/PyLabRobot/pylabrobot
- OpenAI 无细胞蛋白合成：https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/
- TechCrunch 对 Molecule.one 实验的报道：https://techcrunch.com/2026/11/30/new-ai-driven-chemistry-discovery-points-the-way-to-alien-science/
- AutoLabs 论文页（PNNL）：https://www.pnnl.gov/publications/autolabs-cognitive-multi-agent-systems-self-correction-autonomous-chemical
- AutoLabs 预印本：https://arxiv.org/abs/2509.25651
- PRX Energy 批评文章：https://journals.aps.org/prxenergy/abstract/10.1103/PRXEnergy.3.011002
- Periodic Labs：https://periodic.com/
- Lila：https://www.lila.ai/

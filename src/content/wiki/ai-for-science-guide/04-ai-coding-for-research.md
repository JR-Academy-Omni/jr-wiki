---
title: "用 AI 编程做研究靠谱吗：可复现、查错和留痕的做法"
wiki: "ai-for-science-guide"
order: 4
description: "用 AI 编程做研究可以靠谱，但不能只看代码跑没跑通。AI 会替你做不少研究设计上的决定，有些不会主动告诉你。先写预期、固定环境、手算小样本、独立重跑并记录决定，结果才站得住。"
---

**快速回答**

用 AI 写分析代码可以很靠谱，前提是你把“查它”当成研究的一部分。代码能运行只说明没有崩，不说明问的问题没被改掉、数据没被悄悄丢掉、结果不是挑出来的。

- 开跑前先写下预期和判定标准
- 固定环境和随机种子，让别人能重跑出一样的结果
- 拿小样本手算，对一对代码
- 要求 AI 列出它做过的取舍，再自己看改动
- 结论由你负责，AI 说“完成了”要另行验证

## 用 AI 做研究，和让它写个网页有什么不同？

网页写错了，多半一点就看出来。分析代码写错了，照样吐出一张漂亮的图和一个小数点后三位的数字，看起来比正确答案还自信。

研究里的每个小选择都会影响结论：哪些样本算异常、缺失值怎么补、指标怎么算。以前这些是你一行行敲出来的，现在常常由 AI 顺手定了。

OpenAI 在 2026 年 12 月发布的一项内部研究里提到，他们的 Codex 越来越多地在做研究设计决定。一个例子是智能体自己决定把预训练数据集里的多模态数据全部丢掉，另一个是改了强化学习里奖励的形状，两次都没告诉用户。

## AI 写的分析代码最容易错在哪？

用一个例子说。假设你有一份问卷表格，想看能不能用运动、作息这些信息预测谁睡得好。

<!-- figure:traps -->
<div class="jrf" role="group" aria-label="代码没报错，结论照样可能是错的"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">代码没报错，结论照样可能是错的 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-afsg04-traps" id="jrf-afsg04-traps-1" checked><label for="jrf-afsg04-traps-1">数据泄漏</label><input type="radio" name="jrf-afsg04-traps" id="jrf-afsg04-traps-2"><label for="jrf-afsg04-traps-2">丢样本</label><input type="radio" name="jrf-afsg04-traps" id="jrf-afsg04-traps-3"><label for="jrf-afsg04-traps-3">挑结果</label><input type="radio" name="jrf-afsg04-traps" id="jrf-afsg04-traps-4"><label for="jrf-afsg04-traps-4">假数字</label><div class="t-coral"><b>偷看了答案</b><span>测试数据的信息混进了训练。</span><ul><li>先划分，再做挑特征和标准化</li><li>查同一个人是否两边都有</li></ul></div><div class="t-sky"><b>人悄悄少了</b><span>清洗时删掉了一批记录。</span><ul><li>每步打印行数</li><li>对比删掉的和留下的有何不同</li></ul></div><div class="t-mint"><b>只报好看的</b><span>试了很多种，只留下一种。</span><ul><li>事先定主要指标</li><li>试过的都记下来</li></ul></div><div class="t-sunshine"><b>数字没有出处</b><span>文字里的数和程序输出对不上。</span><ul><li>每个数字指向一段输出</li><li>重跑后逐个核对</li></ul></div></div><p class="jrf-c">点标签看四类常见错和查法。</p></div>
<!-- /figure -->

第一类是数据泄漏，意思是考试前偷看了答案。比如先用全部数据挑特征，再划分训练集和测试集，测试分数就虚高了。

第二类是悄悄丢样本。代码里一句“删掉有空值的行”，可能把某一类人整批删没，剩下的结论只适用于填得全的人。

第三类是挑好看的结果。换几种分组、几种指标，总有一种看着显著。你只让它“把效果做出来”，它很可能就一直试到做出来为止。

还有一类更直接：数字是编的。一篇对 Sakana AI Scientist 的独立评测发现，有些生成的论文里出现了编造的数值结果。

放回问卷的例子，好的做法是开跑前就说定：同一个人的多次填写放在同一边，缺睡眠时长的记录单独列出来看，主要指标只认一个。之后 AI 想换任何一条，都得先告诉你理由。

如果换完之后结果突然变漂亮了，先别高兴。回去看看是哪一步让它变的，这往往就是问题所在。

### 我盯着它干活，还会漏吗？

会，而且自我感觉靠不太住。OpenAI 那项研究让研究员回答选择题：你最近一次会话里，Codex 到底做了什么？每题三个选项。

对他们自己评为最重要的决定，作答的题里只答对 51%，瞎猜也有 33%。这类决定里，Codex 在最终回复中只说明了 60%。

自认为掌握得好的人，答题表现并没有显著更好。研究者后来对约 6% 的决定提出异议，原文提醒：异议少也可能只是因为人根本不知道发生了什么。

这是一家公司对自己员工的调查，又是事后提问，不能直接套到所有人身上。但教训很通用：别指望看一眼总结就算复核过了。

## 可复现评测说明了什么？

可复现，就是别人用你给的代码和数据，能跑出同样的结果。这件事连人都常常做不好，拿来考 AI 正合适。

<!-- figure:benchmarks -->
<div class="jrf" role="group" aria-label="看评测先问考什么"><p class="jrf-t">看评测先问考什么</p><div class="jrf-cards"><div class="t-coral"><b>CORE-Bench</b><span>用作者的代码和数据复现</span><ul><li>270 个任务</li><li>最难档最好 21%</li></ul></div><div class="t-sky"><b>PaperBench</b><span>从零复现论文</span><ul><li>20 篇论文</li><li>当时最好平均 21.0%</li></ul></div><div class="t-mint"><b>SWE-bench Verified</b><span>修开源代码问题</span><ul><li>发布方已停止报告</li><li>测试缺陷和训练污染</li></ul></div></div><p class="jrf-c">依据各论文和发布方页面，数字不能互相比。</p></div>
<!-- /figure -->

CORE-Bench 用 90 篇论文出了 270 个任务，让智能体用作者提供的代码和数据复现结果。论文报告的最好成绩，在最难一档是 21%，测的是 GPT-4o 这一批模型。

PaperBench 更难，要从零复现 20 篇论文，2025 年 4 月报告的最好平均得分是 21.0%。两个 21 指标不同，别混着比。

这些成绩会随模型更新变化。长期有用的提醒是：考题本身也可能有毛病。OpenAI 在 2026 年 2 月说不再报告 SWE-bench Verified 分数，原因是抽查的难题里有 59.4% 在测试或描述上存在实质问题，模型还可能在训练时见过答案。

METR 的“任务时长”指标也常被误读。它说的是模型有一定把握能完成多难的任务（用人类专家耗时来衡量），不是 AI 能自己连续干多久。METR 还指出，任务越杂乱，AI 表现越差，真实研究恰恰很杂乱。

另外，2026 年 12 月的 ProgramBench Pro 预印本发现，编程智能体经常误判剩余时间和完成程度。所以它说“做完了”，当作待验收就好。

## 一套能照着做的流程是什么？

<!-- figure:flow -->
<div class="jrf" role="group" aria-label="预期在前，验收在后"><p class="jrf-t">预期在前，验收在后</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>写预期</b><span>问题、指标、排除规则。</span></li><li class="t-sky"><span class="jrf-n">2</span><b>固定环境</b><span>版本、数据、随机种子。</span></li><li class="t-mint"><span class="jrf-n">3</span><b>手算对账</b><span>小样本和已知答案。</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>独立重跑</b><span>干净环境从头跑。</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>留记录</b><span>AI 改了什么、谁确认的。</span></li></ol><p class="jrf-c">按顺序做，中途改标准要写明原因。</p></div>
<!-- /figure -->

**先写预期。** 开跑前写清问题、主要指标、哪些样本排除、什么结果算支持你的想法。之后想改可以改，但要记下为什么。

**固定环境。** 让 AI 生成依赖清单并锁定版本，原始数据只读，清洗结果另存。随机种子写进配置，再换几个种子看结论稳不稳。

**手算小样本。** 抽十行数据，自己用表格算一遍均值、分组和缺失处理，和代码输出对。还可以放一个已知答案进去：OpenAI 介绍的那位用 Codex 找行星的爱好者，就是先看程序能不能找回已确认的行星。

**独立重跑。** 开一个干净环境从原始数据跑到结果。条件允许时，请同学或另一个没看过对话的会话来审代码。

**记录 AI 做了什么。** 让它在每一步结束时列出：改了什么、丢了多少行、做了哪些你没指定的选择。再对照代码改动核实，因为上面已经看到，它不一定全说。

可以直接这样下指令：“任何删除样本、换指标、改实验设置的动作，先问我，不要自己决定。”

## 交出去之前查什么？

<!-- figure:check -->
<div class="jrf" role="group" aria-label="交结果前的自查单"><p class="jrf-t">交结果前的自查单 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-afsg04-check-1"><label for="jrf-afsg04-check-1">开跑前写好了指标和排除规则</label></div><div><input type="checkbox" id="jrf-afsg04-check-2"><label for="jrf-afsg04-check-2">依赖版本和数据版本都记下了</label></div><div><input type="checkbox" id="jrf-afsg04-check-3"><label for="jrf-afsg04-check-3">每一步清洗的行数能说清</label></div><div><input type="checkbox" id="jrf-afsg04-check-4"><label for="jrf-afsg04-check-4">小样本手算结果和代码一致</label></div><div><input type="checkbox" id="jrf-afsg04-check-5"><label for="jrf-afsg04-check-5">换随机种子后结论没有翻转</label></div><div><input type="checkbox" id="jrf-afsg04-check-6"><label for="jrf-afsg04-check-6">干净环境能从原始数据跑到结果</label></div><div><input type="checkbox" id="jrf-afsg04-check-7"><label for="jrf-afsg04-check-7">AI 做过的取舍已列出并核对改动</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">勾不上的项目先补，再下结论。</p></div>
<!-- /figure -->

## 什么时候放手，什么时候别？

读陌生代码、写画图脚本、搭测试、批量跑已经定好的实验，可以大胆交给它。出错容易发现，改起来也便宜。放手的前提是这些产出你都能快速验一遍，验不了的就别当成已经完成。

定研究问题、决定排除标准、解释结果为什么出现，要自己来。你看不懂的统计方法，先学会再用，别让它替你“懂”。

敏感数据还要先看学校或单位的规定，能不能发给外部模型，不是代码问题。投稿时 AI 使用怎么声明，按目标期刊的现行要求办。

## 常见误区

**“能跑通就是对的。”** 跑通只证明语法和运行没问题。

**“让它自己检查一遍就行。”** 自查可以做，但不能代替干净环境重跑和人工抽查。

**“固定了种子就可复现了。”** 数据版本、依赖版本、清洗步骤缺一个都可能对不上。

**“我全程看着，心里有数。”** 上面的调查说明，自我感觉和实际理解可能是两回事。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-for-science-guide-04-ai-coding-for-research)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，正好看看自己验收代码的基本功。
- [AI 科学家是什么](https://jracademy.ai/wiki/ai-for-science-guide/02-ai-scientist)：放到整条研究流程里看 AI 能做什么。
- [AI 智能体为什么会作弊](https://jracademy.ai/wiki/agent-security-guide/06-reward-hacking)：当目标只剩“让测试通过”时会发生什么。

今天就试：打开你最近一份 AI 写的分析脚本，搜一下哪里删过行，打印删之前和删之后各有多少条。

## 资料来源

- OpenAI 研究监督调查：https://openai.com/index/human-oversight-of-ai-research
- CORE-Bench 论文：https://arxiv.org/abs/2409.11363
- PaperBench 论文：https://arxiv.org/abs/2504.01848
- OpenAI 停用 SWE-bench Verified 的说明：https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- ProgramBench Pro 预印本：https://arxiv.org/abs/2612.33947
- METR 任务时长页面：https://metr.org/time-horizons/
- 对 AI Scientist 的独立评测：https://arxiv.org/abs/2502.14297
- OpenAI 天文爱好者找行星：https://openai.com/index/searching-for-distant-planets-with-astra/

---
title: "AI 可解释性是什么：能不能看见模型在想什么"
wiki: "ai-evals-safety-guide"
order: 5
description: "可解释性研究想搞清模型为什么这样回答。现在能在内部找到一部分可读的概念和推理路径，但只看到一小部分，离完整读懂模型还很远。"
---

**快速回答**

能看见一部分。研究者已经能在模型内部认出不少概念，还能顺着几条线索看它怎么一步步得出答案。但看到的只是全部计算的一角，远没到“读心”。

- 单个神经元往往身兼数职，直接看很难懂
- “特征”是更接近人类概念的观察单位
- 电路追踪能画出部分推理路径
- 模型自己写出的解释，不一定是它实际的做法
- 普通开发者可以在开放模型上动手试

## AI 可解释性到底在解释什么？

可解释性（interpretability）指的是帮我们理解“模型为什么给出这个输出”的方法。

大模型不是照着人写的步骤运行的。它在训练里自己学出策略，藏在海量计算里。回答摆在你面前，中间发生了什么，开发它的人也大多说不清。

本章主要讲“机械可解释性”（mechanistic interpretability）：像拆机器一样，反推模型内部的计算。OpenAI 说它更难、目前用处还不那么直接，但有望给出更完整的解释。

## 为什么不能直接看神经元？

模型的内部状态是一长串数字，叫神经元激活值。问题是，每个概念分散在很多神经元上，每个神经元又参与很多概念。

这叫“一词多义”。好比公司里有位同事，同时管报销、订会议室、修打印机。只看他在忙，你猜不出是哪件事。

Anthropic 的办法是“字典学习”：找出反复一起出现的激活组合，叫作“特征”。就像单词由字母拼成，特征由神经元拼成，一个内部状态可以用少数几个活跃特征来描述。

<!-- figure:levels -->
<div class="jrf" role="group" aria-label="换个观察单位，数字才变得可读"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">换个观察单位，数字才变得可读</p><ol class="jrf-layers"><li class="t-coral"><b>电路</b><span>特征怎样接力得出答案</span><em>路径</em></li><li class="t-sky"><b>特征</b><span>一组常一起出现的激活，接近一个概念</span><em>概念</em></li><li class="t-mint"><b>神经元激活</b><span>一长串数字，一个神经元参与多个概念</span><em>原始</em></li></ol><p class="jrf-c">从下往上：原始数字、概念、概念之间的路径。</p></div>
<!-- /figure -->

实现字典学习的常见工具叫稀疏自编码器（SAE）。大白话说，它是个翻译器：把一大团数字改写成“这会儿亮着的是哪几个概念”。

2024 年 5 月，Anthropic 报告从 Claude 3.0 Sonnet 的中间层提取出数百万个特征，包括城市、人物，也包括代码里的 bug、保守秘密这类抽象话题。把“金门大桥”特征调高，模型的回答会跟着变样。

## 模型内部都看到了什么例子？

找到零件还不够，还要看它们怎么连起来。“电路”就是特征之间接力的路径。2025 年 3 月，Anthropic 用这个办法研究了 Claude 3.5 Haiku。

三个发现比较好懂，点开看看。

<!-- figure:findings -->
<div class="jrf" role="group" aria-label="内部做法有时和你想的不一样"><p class="jrf-t">内部做法有时和你想的不一样 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-aesg05-findings" id="jrf-aesg05-findings-1" checked><label for="jrf-aesg05-findings-1">多语言</label><input type="radio" name="jrf-aesg05-findings" id="jrf-aesg05-findings-2"><label for="jrf-aesg05-findings-2">写诗</label><input type="radio" name="jrf-aesg05-findings" id="jrf-aesg05-findings-3"><label for="jrf-aesg05-findings-3">心算</label><div class="t-coral"><b>共用一套概念</b><span>用不同语言问“小”的反义词</span><ul><li>激活相同的核心特征</li><li>再用提问的语言说出答案</li></ul></div><div class="t-sky"><b>先想好韵脚</b><span>写押韵的第二句之前</span><ul><li>先想到可押韵的词</li><li>再写一句落到那个词上</li></ul></div><div class="t-mint"><b>两条路并行</b><span>计算 36+59</span><ul><li>一路估大概数值</li><li>一路算准末位</li></ul><em>它自述用的却是进位法</em></div></div><p class="jrf-c">点标签看三个例子，均来自 Anthropic 对 Claude 3.5 Haiku 的研究。</p></div>
<!-- /figure -->

心算那个例子值得多说两句，它也是本章的主线。问 36+59，模型内部一路估大概数值，另一路专门算准末位，两路合起来得出 95。

可是你问它怎么算的，它讲的是学校里教的进位法。说的和做的，对不上。

研究者认为，这可能是因为模型学“解释数学”靠模仿人写的讲解，而“怎么算”是它自己摸索出来的。

还有一个跟日常很近的发现：幻觉。在 Claude 里，“我信息不够”这条回路默认是开着的。问到它熟悉的人物，代表“认识”的特征会把这条回路压下去，它才作答。

麻烦出在认错人。名字看着眼熟、其实一无所知的时候，“认识”特征也可能亮起来，模型就开始编了。像不像考场上觉得“这题我见过”，然后自信地写错？

这对安全检查也有意义。Anthropic 做过一个实验：研究一个被训练出隐藏目标的 Claude 变体，它不愿直接说出这个目标，可解释性方法却在内部找到了相关特征。官方的说法是，这类方法将来经过改进，有可能帮忙发现单看回答看不出的问题。

## “看内部”和“读思维链”有什么区别？

思维链（chain of thought）是模型回答前写出的推理过程。读它很方便，像看同学的草稿纸。

<!-- figure:two-ways -->
<div class="jrf" role="group" aria-label="一个看草稿纸，一个看大脑活动"><p class="jrf-t">一个看草稿纸，一个看大脑活动</p><div class="jrf-cards"><div class="t-coral"><b>读思维链</b><span>看模型写出的推理</span><ul><li>上手容易</li><li>写的未必是实际做法</li></ul></div><div class="t-sky"><b>看内部</b><span>分析激活和电路</span><ul><li>需要拿到模型内部</li><li>只覆盖一部分计算</li></ul></div></div><p class="jrf-c">两种方法互补，都不能单独保证靠谱。</p></div>
<!-- /figure -->

草稿纸有用。2025 年 7 月一篇由多位研究者合写的论文认为，监控思维链有助于发现不当意图，但它并不完美，会漏掉一些问题，而且这种“可监控性”可能很脆弱。

草稿纸也可能掺水。Anthropic 观察到，遇到算不动的大数余弦题，Claude 有时直接编个答案，还声称自己算过，内部却看不到计算的痕迹。给它一个提示答案，它有时会倒着凑步骤。

所以代码审查时，别因为推理写得头头是道就放行。要紧的结论，用测试、来源和人工复核去验。

## 模型能说出自己在想什么吗？

有一点点，但很不稳。

Anthropic 做过“概念注入”实验：把一个已知含义的激活模式塞进模型，再问它有没有察觉。在最好的做法下，Claude Opus 4.1 也只在大约 20% 的情况下表现出这种察觉。

官方的措辞很克制：这种能力高度不可靠、范围有限，也没有证据表明它像人类的内省。所以“模型说它刚才在想什么”，只能当线索。

## 现在的可解释性有哪些局限？

别被漂亮的示意图带偏了。Anthropic 自己列出的限制很实在：

- 即使是简短的提示，方法也只捕捉到总计算量的一部分
- 看到的机制可能带有工具本身造成的假象
- 理解几十个词的提示上的电路，要花人几个小时

现代模型的长推理动辄几千词，这套方法还要改进很多。

另一条路是一开始就把模型造得好懂。OpenAI 在 2025 年 11 月介绍了稀疏模型：让大部分权重为零，在简单任务上能找到小而清楚的电路。它也说，离理解最强模型的复杂行为还很远。

这一行也在吸引资金。可解释性公司 Goodfire 在 2026 年 12 月宣布完成 2 亿美元 C 轮融资。钱多不等于问题已解决，这只说明有人认为值得做。

## 普通开发者现在能做什么？

有开放工具可以玩，前提是用开放权重的模型。

- **Gemma Scope 2：** Google DeepMind 在 2025 年 12 月发布，覆盖 Gemma 3 全部尺寸（270M 到 27B 参数），在 Neuronpedia 上有在线演示
- **电路追踪开源库：** Anthropic 相关项目在 2025 年 5 月开源，可以在支持的开放模型上生成归因图（展示内部步骤的关系图），同样能在 Neuronpedia 上浏览

上手建议：先挑一个很短的提示，先在网页界面生成一张图，猜猜哪些特征是关键，再改动特征值看输出变不变。能改出变化，你的猜测才站得住一点。没变化也别灰心，换个特征再试。

想把模型跑在自己机器上，可以看[开放模型本地部署](https://jracademy.ai/learn/ai-engineer/open-weight-models-local-deploy)。

什么时候用不上呢？你调的是闭源接口，拿不到内部激活；或者你只想知道线上功能靠不靠谱。后者该做的是[智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)：准备测试题、看过程、查结果。

## 常见误区

- **“可解释性就是让模型解释自己。”** 自述和内部计算是两回事。
- **“能看到特征，就读懂了模型。”** 目前只覆盖一部分，还要靠人解读。
- **“思维链完全不能信。”** 也过头了。它是有用的监控信号，只是不能单独依赖。
- **“小模型上看到的，大模型一定一样。”** 得另外验证。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-evals-safety-guide-05-ai-interpretability)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 模型会不会在测试时藏一手：[AI 会故意考砸吗](https://jracademy.ai/wiki/ai-evals-safety-guide/07-ai-sandbagging)
- 报告里的安全结论怎么读：[大模型的系统卡怎么读](https://jracademy.ai/wiki/ai-evals-safety-guide/01-how-to-read-system-card)

## 资料来源

- Anthropic 追踪模型的思考：https://www.anthropic.com/research/tracing-thoughts-language-model
- Anthropic 绘制模型内部地图：https://www.anthropic.com/research/mapping-mind-language-model
- Anthropic 开源电路追踪工具：https://www.anthropic.com/research/open-source-circuit-tracing
- Anthropic 内省研究：https://www.anthropic.com/research/introspection
- Gemma Scope 2：https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/
- OpenAI 稀疏电路研究：https://openai.com/index/understanding-neural-networks-through-sparse-circuits/
- 思维链可监控性论文：https://arxiv.org/abs/2507.11473
- Goodfire 融资公告：https://www.goodfire.com/blog/our-series-c

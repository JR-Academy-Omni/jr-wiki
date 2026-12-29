---
title: "AI 决策模型是什么：分类、路由、审核这类小判断不必用大模型"
wiki: "open-models-guide"
order: 6
description: "决策模型从你给定的选项里挑一个，并给出每个选项的概率，不写长文。适合分类、路由、审核这类高频小判断；用之前要拿自己的数据检查概率准不准，再设好自动处理和转人工的门槛。"
---

**快速回答**

决策模型只做一件事：在你给的选项里做选择，并告诉你每个选项有多大把握。它不写解释、不写长文，所以通常又快又便宜。

- 适合分类、分派、审核、判断要不要调工具
- 价值在“带概率”，把握不够就转人工
- 概率不一定准，要用自己的数据检查
- 需要写内容、做长推理的活，还是交给大模型

## 决策模型到底是什么？

聊天模型是一个字一个字往外写。决策模型换了个交卷方式：题目和选项都给好，它直接在答题卡上涂，还顺手标上每个选项的把握。

按 TechCrunch 的说法，决策模型本质上也是大语言模型，只是不产出输出 token（模型生成的文字小块），而是被调成在预设选项里快速选择。

拿客服工单举例，这个例子我们一路用到底。用户写来一句“我的订单被扣了两次款”，你要决定交给哪个部门。

以 OpenAI 的 Decisions API 为例，请求里写清输入、问题和可选项，发到 `POST /v1/decisions`：

```json
{
  "model": "gpt-6-luna",
  "input": "I was charged twice for my order.",
  "questions": [{
    "type": "choice",
    "name": "department",
    "instructions": "Which department should handle this complaint?",
    "choices": [
      {"value": "billing", "description": "Payments, invoices, and refunds."},
      {"value": "technical", "description": "Problems using the product."},
      {"value": "shipping", "description": "Delivery and tracking."},
      {"value": "other", "description": "Requests outside these categories."}
    ]
  }]
}
```

官方文档给的响应示意里，`billing` 的概率是 0.95，另外三项分别是 0.02、0.01、0.02，还有一个单独的 `confidence` 字段，值是 0.93。

这个接口有三种题型：`predicate` 判断某个条件成不成立，`choice` 从几项里选一个，`score` 按你定的等级打分。其他家的接口写法可能不同，以各自文档为准。

同一张工单往往要判断好几件事：归哪个部门、急不急、用户有多生气。OpenAI 的文档写明，一次请求可以放 1 到 400 个问题，共用同一份输入。互不依赖的问题放一起问就行。

如果后一个问题要看前一个的答案，就分两次请求。比如先判断商品有没有损坏，确认有，再问该走哪种维修类别。

## 和让聊天模型回答“是”或“否”有什么区别？

看起来都是拿到一个答案，差别在答案后面带不带刻度。

让聊天模型按固定格式输出，它会告诉你选了哪项。Artificial Analysis（做模型评测的机构）在评测里就指出，这样拿不到每个选项的概率。决策模型是一次调用给出所有选项的概率。

<!-- figure:chat-vs-decision -->
<div class="jrf" role="group" aria-label="决策模型多给了一把刻度尺，程序才好设门槛"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">决策模型多给了一把刻度尺，程序才好设门槛</p><div class="jrf-cards"><div class="t-coral"><b>聊天模型</b><span>生成一段结构化文字，再由程序解析</span><ul><li>能告诉你选了哪项</li><li>固定格式输出不带各选项概率</li><li>还能写解释和回复</li></ul></div><div class="t-sky"><b>决策模型</b><span>在固定选项里直接选</span><ul><li>每个选项带概率</li><li>可按把握设门槛</li><li>不写长文</li></ul></div></div><p class="jrf-c">同一条扣款工单的两种拿答案方式。</p></div>
<!-- /figure -->

有人会说，那我让聊天模型顺便写一句“我有 90% 把握”不就行了？这是它写出来的一句话，和对各选项计算出的概率分布是两回事，别直接拿来当门槛。

另一个实际区别是分工。决策接口只返回答案，动作要你的程序自己执行。要生成解释、提取一大堆字段，OpenAI 文档建议改用 Structured Outputs；要让模型带参数调工具，用 function calling。

## 什么叫“校准”？

想想天气预报说“70% 会下雨”。一天下不下雨说明不了什么。把所有报过 70% 的日子攒起来，如果大约十天里有七天下了雨，这个预报就算校准得好。

模型也一样。它说 0.9 把握的那些工单，实际应该大约九成分对了。要是只对了六成，这个 0.9 就是虚胖。

校准和准确率是两件事。一个模型可以经常答对，但把握值乱标；也可以能力一般，却很清楚自己什么时候没底。

<!-- figure:calibration-check -->
<div class="jrf" role="group" aria-label="先猜一下：这样的把握值可信吗"><p class="jrf-t">先猜一下：这样的把握值可信吗 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>模型对一批工单都说把握 0.9，人工核对只对了六成。问题在哪？</summary><div>过度自信。把握值高于实际正确率，不能照着 0.9 设自动处理。</div></details><details><summary>预报说七成下雨，今天没下。预报错了吗？</summary><div>单看一天判断不了。要把所有报七成的日子攒起来，看下雨的比例是否接近七成。</div></details><details><summary>两个模型对的题一样多，还要比什么？</summary><div>比把握值准不准：答错时有没有给低把握，答对时有没有给高把握。</div></details></div><p class="jrf-c">想好答案再点开；题目里的数字是假设的场景。</p></div>
<!-- /figure -->

别默认厂商说校准了就完事。2017 年一篇常被引用的论文发现，现代神经网络的校准普遍不好。Artificial Analysis 在 Decision Index v1.0 发布时也观察到，决策模型整体偏过度自信，主要出在知识和推理类题目上。

## 阈值怎么设：自动办还是转人工？

阈值就是一条线：把握高过它，程序自动办；低于它，交给人或更强的模型。

线画在哪，看两种错误各要付多大代价。分错部门，多半是转一下，线可以低一点。如果是自动退款，错一次就是真金白银，线要高，甚至干脆只让它做初筛。

假设你给工单分流定了三档，数字只是起点，要用数据调：

| 情况 | 处理 | 理由 |
|---|---|---|
| 把握很高 | 自动分派 | 错了也好改 |
| 把握中等 | 人工确认 | 花几秒换安心 |
| 很低或选了 `other` | 进通用队列 | 可能没这一类 |

`other` 这个兜底选项很关键。OpenAI 文档建议，当类别覆盖不了所有输入时就加上它。没有兜底，模型只能硬挑一个，像考试不许空着的选择题。

<!-- figure:threshold-flow -->
<div class="jrf" role="group" aria-label="把握不够的单子要有去处，而不是硬办"><p class="jrf-t">把握不够的单子要有去处，而不是硬办</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>收到工单</b><span>附上问题和选项</span></li><li class="t-sky"><span class="jrf-n">2</span><b>模型作答</b><span>返回选项和概率</span></li><li class="t-mint"><span class="jrf-n">3</span><b>过门槛</b><span>高于线且不是 other 才自动分派</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>转人工</b><span>其余进人工或通用队列</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>回头抽查</b><span>用纠正结果调整阈值</span></li></ol><p class="jrf-c">工单分流的走法，阈值用自己的标注数据确定。</p></div>
<!-- /figure -->

## 什么任务适合，什么不适合？

适合的任务有个共同点：选项能提前列清楚，量大，每次判断很小。比如工单分派、内容打标签、把请求路由给不同模型、判断要不要调工具、优先级排序。

不适合的也好认。要写回复、写代码、解释原因的；选项根本列不出来的；要一步步推很久的；要很多背景知识的。Artificial Analysis 在 v1.0 发布时的结论是，决策模型速度和成本有优势，知识和推理落后于语言模型。

量很小也不必折腾。一天十条工单，人扫一眼比维护一套阈值划算。规则能写死的，比如按订单状态分流，直接写 `if` 就好，别请模型来猜。

涉及招聘、贷款、医疗这类影响人的决定，不要只凭一个概率自动拍板，这不是法律意见，具体要求看你所在地区的规定。

## 怎么用自己的数据小测一下？

不用搭平台，一张表就能开始。

先收集一批真实工单，去掉姓名、电话这类个人信息，由人标好正确部门。常见的、模棱两可的、压根不属于任何类的，都要放一些。

然后跑一遍，记下模型选了什么、把握多少。看三件事：整体对了多少；把握高的那一堆是不是真的更准；错得最自信的是哪几条。

再做一个小实验：把选项顺序打乱、换个问法重跑。答案跟着变，说明它不稳。Artificial Analysis 专门有个叫 AA-Symmetry 的评测查这个。

<!-- figure:test-checklist -->
<div class="jrf" role="group" aria-label="这几项做完，再让它自动办事"><p class="jrf-t">这几项做完，再让它自动办事 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-omg06-test-checklist-1"><label for="jrf-omg06-test-checklist-1">用的是自己的真实样本，已去掉个人信息</label></div><div><input type="checkbox" id="jrf-omg06-test-checklist-2"><label for="jrf-omg06-test-checklist-2">有模棱两可和不属于任何类的样本</label></div><div><input type="checkbox" id="jrf-omg06-test-checklist-3"><label for="jrf-omg06-test-checklist-3">看过高把握那一组的实际正确率</label></div><div><input type="checkbox" id="jrf-omg06-test-checklist-4"><label for="jrf-omg06-test-checklist-4">看过错得最自信的几条</label></div><div><input type="checkbox" id="jrf-omg06-test-checklist-5"><label for="jrf-omg06-test-checklist-5">打乱选项顺序重跑过</label></div><div><input type="checkbox" id="jrf-omg06-test-checklist-6"><label for="jrf-omg06-test-checklist-6">有兜底选项和人工队列</label></div><div><input type="checkbox" id="jrf-omg06-test-checklist-7"><label for="jrf-omg06-test-checklist-7">记下了模型名和版本</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">上线前的最小自测。</p></div>
<!-- /figure -->

公开榜单可以帮你圈候选。Artificial Analysis 的 Decision Index 截至本章写作时的版本是 v2.1，由六项评测加权组成，其中文档决策与抽取占 30%，工具调用占 10%。不同版本的题目和权重不一样，分数不能跨版本比，看的时候认准版本号。

OpenAI 文档也建议用你应用里带标注的例子来定阈值。榜单考的是它的题，你要的是过你的题。模型版本一换，记得重测一次。

小测做完，把样本和结果存好。以后换模型、改选项说明、加新类别，拿同一批题再跑一遍，前后一对比，是变好还是变差一眼就看得出来。别只凭“感觉新版更聪明”就直接换上去。

## 常见误区

**概率 0.99 就肯定对。** 那是模型的把握，不是事实保证。

**决策模型全面替代大模型。** 它接的是小判断，复杂的部分照样要大模型或人。两者常常是搭班子：先快速分流，难的往上交。

**阈值设一次就够了。** 用户说话的方式、业务类别都会变，定期抽查自动处理的那部分。

**能选就行，选项随便写。** 选项含义重叠，概率就会摊得很散。每个选项写一句清楚的说明，不同的问题拆开问。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fopen-models-guide-06-decision-models)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 想系统做评测，看 [智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。
- 想自己部署模型来做判断，回到 [近期开放模型对照](https://jracademy.ai/wiki/open-models-guide/04-open-model-families)。
- 还在纠结选哪类模型，看 [开放权重模型怎么选](https://jracademy.ai/wiki/open-models-guide/01-how-to-choose-open-models)。

## 资料来源

- OpenAI Decisions 文档：https://developers.openai.com/api/docs/guides/decisions
- TechCrunch 报道：https://techcrunch.com/2026/11/17/as-decision-model-use-skyrockets-is-customization-is-the-next-frontier/
- Artificial Analysis Decision Index v1.0：https://artificialanalysis.ai/articles/artificial-analysis-decision-index
- Artificial Analysis Decision Index v2.1：https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index
- On Calibration of Modern Neural Networks：https://arxiv.org/abs/1706.04599

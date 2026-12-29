---
title: "GPU、TPU、Trainium 有什么区别：AI 芯片怎么选"
wiki: "ai-infrastructure-guide"
order: 1
description: "GPU、TPU、Trainium 都在加速矩阵乘法：GPU 由很多较小的计算单元组成，更通用；TPU 用少量大矩阵单元；Trainium 是 AWS 自研 AI 芯片。选的时候先看框架支持和内存，多数人租着用就够。"
---

**快速回答**

三种芯片干的主要是同一件事：又快又省地做矩阵乘法。GPU 由很多较小的计算单元组成，什么活都接得住；TPU 是 Google 的专用芯片，单元少而大；Trainium 是 AWS 自研的 AI 芯片。对大多数人来说，先租、先确认自己的框架能跑，比纠结芯片型号有用得多。

- AI 模型的计算，大头是一批又一批的矩阵乘法
- GPU 胜在灵活，TPU 胜在结构简单、适合大矩阵运算
- 看芯片要看四样：算力、内存容量、内存带宽、芯片互连，外加软件
- 厂商公布的“快几倍”是厂商自己的说法，要用自己的任务验证

## AI 芯片到底在算什么？

打开一个深度学习模型，里面主要是矩阵乘法：两大张数字表格，按行按列相乘再相加。每一次乘或加叫一次 FLOP（浮点运算），芯片每秒能做多少次，就是常说的“算力”。

但光会算不够。数字得先从内存搬到计算单元，算完再搬回去。所以一段计算要花多久，取决于两件事：算得多快，搬得多快。

拿厨房打比方。计算单元是厨师，内存是仓库，带宽是仓库到灶台的那条过道。厨师手再快，过道只能一个人侧身走，大家照样站着等菜。

算得快还是搬得快，哪个卡住了，叫法也不一样：等计算叫“算力受限”，等数据叫“带宽受限”。同一颗芯片，跑不同的任务可能落在不同的一边。所以“哪颗芯片最快”这个问题，得先问一句：跑什么？

## 为什么只靠 CPU 不够？

CPU 像一位什么菜都会的大厨，灵活是它的长处。Google Cloud 的文档就建议：需要快速做原型、要最大灵活性，或者模型很小、训练不久，用 CPU 合适。

问题出在量上。大模型要重复做海量、格式几乎一样的乘加，这时你需要的不是一位全能大厨，而是一整条专门切菜的流水线。GPU、TPU、Trainium 这类加速器，就是为这种活准备的。

## GPU 和 TPU 的结构差在哪？

GPU 一开始是给游戏画面做渲染的，后来越来越像矩阵乘法机器。一颗 H100 里有 132 个 SM（可以理解成一个个小灶台），各自基本独立，能同时做很多不同的事。

每个 SM 里有专做矩阵乘法的 Tensor Core，也有更灵活的通用小核心。以 H100 为例，前者每秒约 990 TFLOP（bf16 格式），后者只有约 66。可见主力早就是矩阵单元了。

TPU（张量处理器）是 Google 为机器学习定制的芯片。它只有 1 到 2 个很大的 Tensor Core，核心是矩阵乘法单元 MXU，控制逻辑简单。好处是造起来便宜、行为好预测；代价是要靠编译器把活安排好。

编译器就是把你写的代码翻译成芯片指令的软件。TPU 上的代码要经过 XLA 这个编译器。GPU 则更常见“拿来就能跑”，不那么依赖编译器，但想榨出峰值性能时，也更难看清它内部在干嘛。

<!-- figure:chip-compare -->
<div class="jrf" role="group" aria-label="三种芯片取舍不同：灵活、简单、专心计算"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">三种芯片取舍不同：灵活、简单、专心计算 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-aig01-chip-compare" id="jrf-aig01-chip-compare-1" checked><label for="jrf-aig01-chip-compare-1">GPU</label><input type="radio" name="jrf-aig01-chip-compare" id="jrf-aig01-chip-compare-2"><label for="jrf-aig01-chip-compare-2">TPU</label><input type="radio" name="jrf-aig01-chip-compare" id="jrf-aig01-chip-compare-3"><label for="jrf-aig01-chip-compare-3">Trainium</label><div class="t-coral"><b>很多小灶台</b><span>许多较独立的计算单元，各自带矩阵单元。</span><ul><li>H100 有 132 个 SM</li><li>通用，新任务更容易直接跑起来</li></ul><em>想榨出峰值性能时，内部行为较难看清</em></div><div class="t-sky"><b>少数大灶台</b><span>1 到 2 个大 Tensor Core，控制简单。</span><ul><li>适合以矩阵计算为主的大模型</li><li>代码经 XLA 编译器</li></ul><em>分支多、高精度的任务不适合</em></div><div class="t-mint"><b>传菜和做菜分开</b><span>AWS 自研，让核心专心计算。</span><ul><li>单独的引擎搬数据</li><li>软件用 Neuron SDK</li></ul><em>结构思路来自 AWS 自己的介绍</em></div></div><p class="jrf-c">点开看每种芯片的结构思路和适合的场景。</p></div>
<!-- /figure -->

## Trainium 是什么路子？

Trainium 是 AWS 自研的 AI 芯片家族，目前到了第四代，用来做训练和推理（推理就是拿训练好的模型回答问题）。它以 EC2 UltraServer 这类形态提供，把多颗芯片连成一套系统。

按 AWS 的介绍，它的思路是让核心专心计算：用多级内存把数据备好，用单独的引擎搬数据，还有和计算分开的通信核心。好比厨房里专门安排了传菜员，厨师不用自己跑仓库。

软件上靠 Neuron SDK。AWS 说原生支持 PyTorch、JAX、vLLM 等常用工具。具体到你的代码能不能原样跑，可以看 [PyTorch 换到 TPU、Trainium 上跑](https://jracademy.ai/wiki/ai-infrastructure-guide/03-pytorch-on-tpu-trainium)这一章。

## 为什么不能只看算力？

看一组对照。H100 做 bf16 运算约每秒 9.89e14 次，TPU v6e 约 9.18e14 次，两者很接近。可内存带宽前者约 3.35TB/s，后者约 1.6TB/s。需要不停搬数据的任务，感受会很不一样。两颗芯片价格不同，这组数字没有按成本折算。

<!-- figure:bandwidth -->
<div class="jrf" role="group" aria-label="算力接近的芯片，内存带宽可以差一倍"><p class="jrf-t">算力接近的芯片，内存带宽可以差一倍</p><div class="jrf-bars"><div><span>TPU v6e</span><b>1.6</b><i><s style="width:20.0%"></s></i></div><div><span>Trainium2</span><b>2.9</b><i><s style="width:36.3%"></s></i></div><div><span>H100</span><b>3.35</b><i><s style="width:41.9%"></s></i></div><div><span>TPU7x</span><b>约 7</b><i><s style="width:87.5%"></s></i></div><div><span>B200</span><b>8</b><i><s style="width:100.0%"></s></i></div></div><p class="jrf-c">单颗芯片内存带宽约值（TB/s）。Trainium2 来自 AWS 官方页面，其余来自 How to Scale Your Model；价格不同，不代表性价比。</p></div>
<!-- /figure -->

买或租之前，至少看四样：

- **内存容量**：模型装不装得下
- **内存带宽**：权重和数据喂得快不快
- **芯片互连**：一颗装不下、要多颗合作时，彼此传话快不快
- **软件**：框架、算子、调试工具是否现成

互连这项容易被忽略。以 TPU7x 为例，单颗芯片读自己内存约每秒 7.4e12 字节，芯片之间三个方向合计约 5.4e11 字节，差了十几倍。模型切到多颗芯片上，传话就可能变成瓶颈。

内存这个话题值得单独聊，见 [HBM 是什么](https://jracademy.ai/wiki/ai-infrastructure-guide/02-hbm-memory)。

还有一点：标称算力是峰值。How to Scale Your Model 一书提到，H100 和 B200 通常只能达到标称峰值的 80% 到 85% 左右，TPU 平常使用能接近 95%。这说的是矩阵运算这类场景的经验值，不代表你的程序一定如此。

## 厂商说的“快几倍”能信吗？

可以当线索，别当结论。下面几条都是厂商自己的说法：

- Google 在 2026 年 4 月发布第八代 TPU 时称，用于推理的 TPU 8i 每美元性能比上一代好 80%
- NVIDIA 称 Rubin 平台相比 Blackwell，推理的每 token 成本最多降到十分之一
- AMD 称 MI455X 单颗带 432GB HBM4 内存，带宽最高 23.3 TB/s

注意“最多”“相比上一代”这些限定词。换个模型、换个批量大小（一次一起处理多少内容），结果可能完全不同。最靠谱的做法，是拿自己的任务跑一小段，记下速度和花费。

## 个人和小团队应该怎么选？

假设你要给社团做一个问答机器人，用开放模型，偶尔微调一下。你真正要回答的问题是这几个：

1. 能不能直接调现成的模型接口？能的话，芯片的事不用你操心
2. 要自己部署的话，模型装得进哪种内存？
3. 你用的框架和推理引擎，在目标芯片上支不支持？
4. 先租几个小时试跑，速度和账单能接受吗？

推理引擎是帮你高效跑模型的软件。想在自己电脑上跑，可以看[开放模型本地部署](https://jracademy.ai/learn/ai-engineer/open-weight-models-local-deploy)。

<!-- figure:pick-checklist -->
<div class="jrf" role="group" aria-label="选芯片前先过一遍这张单子"><p class="jrf-t">选芯片前先过一遍这张单子 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-aig01-pick-checklist-1"><label for="jrf-aig01-pick-checklist-1">现成的模型接口能不能满足需求</label></div><div><input type="checkbox" id="jrf-aig01-pick-checklist-2"><label for="jrf-aig01-pick-checklist-2">模型装得进目标芯片的内存吗</label></div><div><input type="checkbox" id="jrf-aig01-pick-checklist-3"><label for="jrf-aig01-pick-checklist-3">框架和推理引擎支持这颗芯片吗</label></div><div><input type="checkbox" id="jrf-aig01-pick-checklist-4"><label for="jrf-aig01-pick-checklist-4">代码里有没有自定义算子</label></div><div><input type="checkbox" id="jrf-aig01-pick-checklist-5"><label for="jrf-aig01-pick-checklist-5">用自己的任务测过速度吗</label></div><div><input type="checkbox" id="jrf-aig01-pick-checklist-6"><label for="jrf-aig01-pick-checklist-6">算过跑一个月的账单吗</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">答不上来的项目，先做小规模试跑。</p></div>
<!-- /figure -->

接着拿这个问答机器人走一遍。第一周先调现成接口，把问题和回答跑通。等你发现需要自己部署，再挑一个开放模型，按它的大小估内存，租一台机器试跑。

试跑时记四个数：装载是否成功、第一个字多久出来、每秒出多少字、这几个小时花了多少钱。有了这张小账本，换芯片值不值得就有据可依了。

什么时候考虑 TPU？Google 的文档说，适合以矩阵计算为主、训练要跑几周几个月、批量很大的模型。如果训练主循环里有自定义操作，或者需要高精度运算、分支很多，它就不合适。

什么时候留在 GPU？代码里有不少自定义的 PyTorch 或 JAX 操作时，GPU 通常更省心。Trainium 则适合本来就在 AWS 上、框架在 Neuron 支持范围内、又想压成本的团队，省多少要自己实测。

## 常见误区

**“TPU 一定比 GPU 快。”** 看任务。两者结构取舍不同，没有通吃的赢家。

**“算力数字越大越好。”** 数据喂不上，计算单元只能空等。

**“换芯片就是改一行代码。”** 有些情况很顺，但自定义算子、编译器行为、调试工具都可能让你多花几天。

**“学 AI 得先买张好显卡。”** 学原理、写应用，调接口或按小时租用就能起步。硬件等你清楚自己缺什么再说。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-infrastructure-guide-01-gpu-tpu-trainium)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，顺便看看算力、内存这类概念你掌握到哪了。
- [HBM 是什么：AI 芯片为什么总卡在内存上](https://jracademy.ai/wiki/ai-infrastructure-guide/02-hbm-memory)
- [PyTorch 代码能换到 TPU、Trainium 上跑吗](https://jracademy.ai/wiki/ai-infrastructure-guide/03-pytorch-on-tpu-trainium)

## 资料来源

- How to Scale Your Model：GPU：https://jax-ml.github.io/scaling-book/gpus/
- How to Scale Your Model：TPU：https://jax-ml.github.io/scaling-book/tpus/
- How to Scale Your Model：Rooflines：https://jax-ml.github.io/scaling-book/roofline/
- Google Cloud：Introduction to Cloud TPU：https://docs.cloud.google.com/tpu/docs/intro-to-tpu
- Google：第八代 TPU 发布：https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
- AWS Trainium：https://aws.amazon.com/ai/machine-learning/trainium/
- AWS Neuron：https://aws.amazon.com/ai/machine-learning/neuron/
- NVIDIA Rubin 平台发布：https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer
- AMD Instinct MI400：https://www.amd.com/en/products/accelerators/instinct/mi400.html

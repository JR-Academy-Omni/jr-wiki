---
title: "Qwen、DeepSeek、GLM、Kimi、Mistral、Gemma 有什么不同：近期开放模型对照"
wiki: "open-models-guide"
order: 4
description: "六家开放权重模型的差别主要在规模、输入类型、上下文和许可证。本章按官方模型卡逐家列出近期型号和适合先试的任务，模型卡没写的就直说没写，不做总排名，帮你先圈出两三个候选再实测。"
---

**快速回答**

没有哪一家“全面最强”，它们差在规模、能看什么、能记多长、许可证怎么写。先按你的机器和任务圈出两三个型号，再拿自己的题目跑一遍，比盯着榜单靠谱。

- 想在普通电脑上起步：先看 Gemma 4 12B、Qwen3.8-27B、gpt-oss-20b
- 手里有单张 H100 或 H200：可以看 Mistral 5 Nano 预览版
- 超大型号（总参数上千亿甚至上万亿）多半是机房或托管接口的活
- 许可证要按具体型号看，同一家也可能不一样
- 模型卡里的跑分大多是厂商自己整理的，当参考就好

## 对照之前，先看懂哪几个词？

模型卡是厂商随模型发布的说明书。里面最常见的几个词，说白了是这样：

总参数是模型的全部“家当”，决定硬盘和内存要装多少东西。激活参数是处理每个词时真正动用的那部分，多见于 MoE（混合专家，每次只叫几位“专家”上班）架构。

上下文是模型一次能看多少内容，按 token（模型切分文字的小块）计算。输入类型是它能接收文字、图片、音频还是视频。

打个比方：总参数像图书馆的藏书量，激活参数像这次真正翻开的几本。翻得少，查得快，但书架还是得放得下整座图书馆。

<!-- figure:total-vs-active -->
<div class="jrf" role="group" aria-label="总参数决定装不装得下，激活参数决定每步算多少"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">总参数决定装不装得下，激活参数决定每步算多少</p><div class="jrf-cards"><div class="t-coral"><b>总参数</b><span>模型的全部家当</span><ul><li>影响硬盘和内存占用</li><li>Qwen4-35B-A3B 是 35B，另有查表和加速部分</li></ul></div><div class="t-sky"><b>激活参数</b><span>每个词真正动用的部分</span><ul><li>影响计算量和速度</li><li>Qwen4-35B-A3B 是 3B</li></ul></div></div><p class="jrf-c">挑型号时两个数字要一起看；数字取自 Qwen4-35B-A3B 模型卡。</p></div>
<!-- /figure -->

机器装不装得下怎么估，看 [自己的电脑能跑什么模型](https://jracademy.ai/wiki/open-models-guide/03-run-models-locally)。

## 六家的近期型号分别是什么？

下面的数字都来自各家官方模型卡或官方公告。没写的就标“没写”，不替厂商猜。

### Qwen：小中型号给得很细

Qwen4-35B-A3B：总参数 35B、激活 3B，另有 20B 的 n-gram embedding（按常见词组查表的部分）和 2B 的加速模块，估内存时别只看 35B。原生上下文 1,048,576 token，带视觉编码器，支持图片和视频输入，许可证 Apache 2.0。

Qwen3.8-27B：27B 的稠密模型（每次全员上班），看得懂图片和视频，原生上下文 262,144，可扩展到 1,000,000，许可证同样是 Apache 2.0。

适合先试：本地看图读文档选 Qwen3.8-27B，长任务、长材料可以试 Qwen4-35B-A3B。

### DeepSeek：许可证清爽，规模卡上没写

DeepSeek-V4.1-Flash-1214 采用 MIT 许可证，模型卡标注为图文输入、文字输出，推荐参数里的上下文窗口是 1M token。总参数和激活参数，这张模型卡没写。

卡上的跑分是厂商发布的，其中也坦白说它仍落后于领先的闭源模型。适合先试：写代码、长步骤任务这类智能体工作。

### GLM：两个型号，许可证不一样

GLM-5.3-Flash 总参数 320B、激活 18B，是 GLM-5 系列第一个原生多模态模型（天生能处理文字以外的输入），MIT 许可证。模型卡没单独列上下文长度。

GLM-5.4 是新的旗舰，用的是 Loop Transformer（让部分网络层重复计算几遍）架构，卡上标为文字生成模型。许可证标的是 `other`，参数量和上下文没写。

适合先试：要宽松许可证和看图能力，看 GLM-5.3-Flash；想用 GLM-5.4，先把许可条款找出来读完。

### Kimi：大块头

Kimi K3.1 Pro 总参数 2.8T（T 是万亿）、激活 104B，上下文 1,048,576，输入是文字和图片，用自己的 Kimi K3.1 Pro License。

这个体量不是笔记本能碰的。适合先试：通过接口跑代码、金融研究这类长任务。卡上有好几项是它家内部测试，看分数时记得这一点。

### Mistral：NemoChonk 目前是预览版

Mistral 在 2026 年 12 月 17 日发布了 Mistral 5 预览版。Nano 总参数 95.2B、激活 6.7B，Flash 是 422B、激活 24B。

Nano 支持图文输入、文字输出，上下文 1M token，模型卡写明单张 H100 或 H200 可以跑。许可证是 Mistral 5 Ecosystem Open-Weight License，公告称它是修改版 MIT，主要限制赚到不少钱的模型托管商和大公司。

适合先试：公司有单张大显卡、想跑长文档或代码任务。预览版后面还会改，上生产前多留个心眼。

### Gemma：离个人电脑最近

Gemma 4 有 E2B、E4B、12B、26B A4B、31B 五个尺寸。12B 总参数 11.95B，上下文 256K，支持文字、图片、音频输入，模型卡另写了视频处理能力，输出是文字。许可证 Apache 2.0。

适合先试：笔记本上做语音转写、看图问答。注意 31B 不支持音频，别默认大号什么都会。

## 六家放在一张表里怎么看？

| 型号 | 总参数 / 激活 | 上下文 | 许可证 |
|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B | 1,048,576 | Apache 2.0 |
| Qwen3.8-27B | 27B / 稠密 | 262,144 起 | Apache 2.0 |
| DeepSeek V4.1 Flash 1214 | 没写 | 1M | MIT |
| GLM-5.3-Flash | 320B / 18B | 没单列 | MIT |
| GLM-5.4 | 没写 | 没写 | other |
| Kimi K3.1 Pro | 2.8T / 104B | 1,048,576 | 自定义 |
| Mistral 5 Nano 预览 | 95.2B / 6.7B | 1M | 自定义 |
| Gemma 4 12B | 11.95B / 稠密 | 256K | Apache 2.0 |

“自定义”不等于不能用，只是要逐条读。区别在哪，看 [开放模型许可证怎么看](https://jracademy.ai/wiki/open-models-guide/02-open-model-licenses)。

## 除了这六家，还有谁值得看一眼？

gpt-oss-20b 是 OpenAI 的开放权重型号：总参数 21B、激活 3.6B，Apache 2.0，文字生成，模型卡称 16GB 内存内可以运行。

Muse Glimmer 1.5 是 Meta 发布的 30B 稠密多模态模型，接收图片和视频，Apache 2.0，主打单张消费级显卡的电脑。

Inkling 2 Mini 总参数 26.4B、激活 3.4B，官方说整体内存占用约 20GB。

大型号这边还有几位。美团 LongCat-2.5 是 1.6 万亿总参数、约 480 亿激活，MIT。腾讯 Hy4.1 flash 是 220B / 12B，图文输入，用腾讯自家许可证。Amazon Ergo 是 1.1 万亿 / 550 亿，用 Amazon Ergo Open-Weights License。

## 到底该先试哪一个？

举个贯穿的例子。假设你要做一个“课程资料助手”：读 PDF 截图、回答问题，资料不能传到外面，手上只有一台笔记本。

第一步，数据不能外传，所以走本地。第二步，要看图，gpt-oss-20b 标的是文字生成，先放一边。第三步，看内存，从 Gemma 4 12B 试起，机器宽裕再试 Qwen3.8-27B。

第四步最关键：拿 20 道你自己的真实问题，两个模型各跑一遍，记下答错、看错、编造的次数。哪个错得你能接受，就用哪个。

<!-- figure:pick-by-need -->
<div class="jrf" role="group" aria-label="按你的处境挑候选，而不是按名气"><p class="jrf-t">按你的处境挑候选，而不是按名气 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-omg04-pick-by-need" id="jrf-omg04-pick-by-need-1" checked><label for="jrf-omg04-pick-by-need-1">笔记本</label><input type="radio" name="jrf-omg04-pick-by-need" id="jrf-omg04-pick-by-need-2"><label for="jrf-omg04-pick-by-need-2">单张大卡</label><input type="radio" name="jrf-omg04-pick-by-need" id="jrf-omg04-pick-by-need-3"><label for="jrf-omg04-pick-by-need-3">超大型号</label><input type="radio" name="jrf-omg04-pick-by-need" id="jrf-omg04-pick-by-need-4"><label for="jrf-omg04-pick-by-need-4">重许可证</label><div class="t-coral"><b>个人电脑起步</b><span>先求装得下、跑得动。</span><ul><li>Gemma 4 12B：可听可看</li><li>gpt-oss-20b：纯文字，16GB 内</li><li>Qwen3.8-27B：看图和视频</li></ul></div><div class="t-sky"><b>一张数据中心显卡</b><span>模型卡直接写明单卡可跑的情况。</span><ul><li>Mistral 5 Nano 预览版：单张 H100 或 H200</li><li>仍是预览版，上生产前要实测</li></ul></div><div class="t-mint"><b>机房或托管接口</b><span>个人电脑基本不用考虑。</span><ul><li>Kimi K3.1 Pro：总参数 2.8T</li><li>LongCat-2.5：总参数 1.6T</li><li>Amazon Ergo：总参数 1.1T</li></ul></div><div class="t-sunshine"><b>想要常见的宽松条款</b><span>仍要读原文，确认适用的型号。</span><ul><li>Apache 2.0：Qwen、Gemma 4、gpt-oss</li><li>MIT：DeepSeek V4.1 Flash、GLM-5.3-Flash</li></ul></div></div><p class="jrf-c">点不同处境看可以先试的型号，选定前仍要用自己的题目实测。</p></div>
<!-- /figure -->

反过来，如果只是偶尔问问、资料也不敏感，直接用托管接口更省事。为了一周用两次的小工具去折腾部署，有点像为喝一杯牛奶养头牛。

## 模型卡上的跑分该怎么看？

跑分像餐厅门口贴的推荐菜：有参考价值，但毕竟是自家贴的。看的时候多问三句。

第一，谁测的？同一张卡里常常混着第三方榜单的成绩和厂商内部题库。比如 Kimi K3.1 Pro 的卡上，几项标着 Internal 的就是自家测试，外人没法照着复做。

第二，用什么工具测的？智能体类任务会套一层执行框架（harness，负责给模型递工具、收结果的程序）。DeepSeek 写明它的编程跑分用的是 Claude Code 框架。你换一套工具，手感可能就变了。

第三，设置和你一样吗？很多成绩是在最高推理强度下测的。推理强度就是让模型“想多久”，开得越高通常越慢、越费资源。你在笔记本上开低档跑，别指望复现卡上的分数。

所以正确姿势是：用跑分把十几个候选砍到两三个，剩下的交给你自己的题目。题目不用多，但要包含你最怕它出错的那几类，比如表格读错行、长文档漏条件、不知道还硬编。

## 常见误区

**同一家的模型，许可证都一样。** GLM-5.3-Flash 标 MIT，GLM-5.4 标 `other`，这就是现成的反例。

**激活参数小，电脑就装得下。** 激活参数主要影响计算量，存放模型还得看总参数。

**上下文写 1M，就能放心塞 1M。** 上下文越长越吃内存，本地跑时实际能开多大要自己试。

**模型卡分数最高的就是最适合你的。** 各家测试条件不同，有些还是内部题库。分数帮你排候选，不替你验收。

下载前过一遍这张清单：

<!-- figure:before-download -->
<div class="jrf" role="group" aria-label="下载前五项都能打勾，再开始拉权重"><p class="jrf-t">下载前五项都能打勾，再开始拉权重 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-omg04-before-download-1"><label for="jrf-omg04-before-download-1">确认的是具体型号和版本，不只是品牌名</label></div><div><input type="checkbox" id="jrf-omg04-before-download-2"><label for="jrf-omg04-before-download-2">看过总参数，估过自己的内存或显存</label></div><div><input type="checkbox" id="jrf-omg04-before-download-3"><label for="jrf-omg04-before-download-3">输入类型覆盖了任务需要的图片、音频或视频</label></div><div><input type="checkbox" id="jrf-omg04-before-download-4"><label for="jrf-omg04-before-download-4">读过许可证原文，自己的用途在允许范围内</label></div><div><input type="checkbox" id="jrf-omg04-before-download-5"><label for="jrf-omg04-before-download-5">准备好一组自己的真实题目做对比</label></div><p class="jrf-count" data-total="5"><span>已勾选</span></p></div><p class="jrf-c">勾完一项算一项，有空着的就回模型卡找答案。</p></div>
<!-- /figure -->

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fopen-models-guide-04-open-model-families)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 还没想清楚要不要自己部署，回到 [开放权重模型怎么选](https://jracademy.ai/wiki/open-models-guide/01-how-to-choose-open-models)。
- 想动手跑起来，看 [开放模型本地部署](https://jracademy.ai/learn/ai-engineer/open-weight-models-local-deploy)。
- 只是做分类、审核这类小判断，先看 [AI 决策模型是什么](https://jracademy.ai/wiki/open-models-guide/06-decision-models)。

## 资料来源

- Qwen4-35B-A3B 模型卡：https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen3.8-27B 模型卡：https://huggingface.co/Qwen/Qwen3.8-27B
- DeepSeek-V4.1-Flash-1214 模型卡：https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GLM-5.3-Flash 模型卡：https://huggingface.co/zai-org/GLM-5.3-Flash
- GLM-5.4 模型卡：https://huggingface.co/zai-org/GLM-5.4
- Kimi K3.1 Pro 模型卡：https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Mistral 5 公告：https://mistral.ai/news/mistral-5/
- Mistral 5 Nano 预览版模型卡：https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Gemma 4 12B 模型卡：https://huggingface.co/google/gemma-4-12B-it
- gpt-oss-20b 模型卡：https://huggingface.co/openai/gpt-oss-20b
- LongCat-2.5 模型卡：https://huggingface.co/meituan-longcat/LongCat-2.5
- Hy4.1 flash 模型卡：https://huggingface.co/tencent/Hy4.1-flash
- Inkling 2 Mini 公告：https://thinkingmachines.ai/news/inkling-2-mini/
- Muse Glimmer 1.5 公告：https://research.meta.ai/blog/muse-glimmer-1-5
- Amazon Ergo 公告：https://www.aboutamazon.com/amazon-ergo

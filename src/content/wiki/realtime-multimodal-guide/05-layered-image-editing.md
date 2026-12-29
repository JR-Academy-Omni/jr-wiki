---
title: "AI 图片怎么拆成图层编辑：可编辑图层的图片生成"
wiki: "realtime-multimodal-guide"
order: 5
description: "让支持分层的模型把一张扁平图拆成背景、物体、文字等透明图层，之后只改其中一层。可以用 Nano Banana 3 在线拆，或自己跑 Qwen-Image-Layered，拆完记得验收。"
---

**快速回答**

用支持分层的图片模型，把一张扁平图拆成背景、物体、文字几个透明图层，改哪层动哪层。这里讲两条路：调 Google 的 Nano Banana 3，或下载开源的 Qwen-Image-Layered 自己跑。

- 图层就是叠在一起的透明胶片，改一张不碰别的
- 模型要“脑补”被挡住的部分，这是最该检查的地方
- 普通像素图层里的字还是图，要改字得重做那一层或导出矢量
- 拆出来的文件不等于设计师手做的源文件

## 为什么以前改一个字要整张重画？

常见的 AI 出图是一张扁平图片。背景、人物、标题全压在同一块画布上，像一碗已经拌好的沙拉，想单独挑走酱汁是办不到的。

你让模型“把日期改成周日”，它往往得重新生成画面。结果日期对了，旁边的人脸和配色可能悄悄变了。

Qwen-Image-Layered 的论文把原因说得很清楚：像素图里所有内容融在单一画布上，编辑时很难保持一致。专业设计软件用图层，正是为了解决这个。

全章用一个例子：假设你要做一张社团招新海报，有背景插画、一只吉祥物、一行标题和一个日期，之后还要出英文版。

### 图层到底是什么？

图层就是一叠透明胶片。最下面是背景，上面依次放物体和文字，叠起来看是一张完整的海报。

每层是 RGBA 图：红绿蓝之外多一个 Alpha 通道，记录每个像素有多透明。没东西的地方是透明的，下面的层就能露出来。

<!-- figure:poster-layers -->
<div class="jrf" role="group" aria-label="一张海报其实是几张透明胶片叠出来的"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">一张海报其实是几张透明胶片叠出来的</p><ol class="jrf-layers"><li class="t-coral"><b>日期</b><span>换场次时只改这一层。</span><em>常改</em></li><li class="t-sky"><b>标题</b><span>出英文版时替换。</span><em>常改</em></li><li class="t-mint"><b>吉祥物</b><span>可以挪位置、缩放。</span></li><li class="t-sunshine"><b>背景插画</b><span>吉祥物挡住的部分由模型补出来。</span><em>重点查</em></li></ol><p class="jrf-c">从上往下看，上面的层盖住下面的层；改一层不动别层</p></div>
<!-- /figure -->

有了图层，挪吉祥物、换颜色、删掉某个元素，都只动一层。没动的层还是原来的像素，自然不会跑样。

## AI 怎么把一张扁平图拆开？

模型要做两件事。第一，认出哪些像素属于哪个东西，沿边缘切开。第二，把被挡住的地方补上。

第二件事很关键。吉祥物背后原本画的是什么，原图里根本没有记录。模型补出来的是“看起来合理”的内容，不是找回原稿。

<!-- figure:split-flow -->
<div class="jrf" role="group" aria-label="拆图层分五步，补全那一步最容易出错"><p class="jrf-t">拆图层分五步，补全那一步最容易出错</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>认对象</b><span>找出图里有哪些独立的东西。</span></li><li class="t-sky"><span class="jrf-n">2</span><b>切边缘</b><span>每个东西单独成一张透明图。</span></li><li class="t-mint"><span class="jrf-n">3</span><b>补背景</b><span>生成被挡住的内容。</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>改单层</b><span>只动要改的那一张。</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>合回去</b><span>按从下到上的顺序叠好导出。</span></li></ol><p class="jrf-c">招新海报从扁平图到改好版本的过程</p></div>
<!-- /figure -->

它和抠图、局部重绘是亲戚。抠图只拿出一个主体；遮罩编辑是圈一块区域让模型重画。分层是一次给你整叠。

遮罩也别想得太准。OpenAI 的图片文档写明，GPT Image 的遮罩完全靠提示引导，不一定严丝合缝地照着你圈的形状来。

## 现在用什么工具分层？

### Nano Banana 3 怎么分层？

Nano Banana 3 是 Google 在 2026 年 12 月 8 日发布的图片模型，官方说可以用提示词把扁平图拆成背景、物体和文字图层，并补上被遮住的部分。

普通用户可以在 Gemini app 等产品里试，具体功能随产品而不同。开发者走 Gemini API，发布文章写的是付费层级。

按接口文档，一次分层请求返回 3 到 6 张整画布大小的 PNG：

- 第 0 层是补全过的背景
- 第 1 层起是各个前景元素，保持原来的位置和大小
- 复杂的拆分可能要几分钟，文档建议客户端超时设到 300 秒以上

文档的建议是：在提示里把每一层要什么点名说清楚。招新海报就写“背景、吉祥物、标题、日期”四层，并要求不要居中、放大或裁切。

拿招新海报走一遍，大概是这个顺序：传原图，写清四层各是什么，拿回几张 PNG。先在任意支持图层的设计软件里叠起来，和原图对一下位置。

确认对得上，再动手改。改日期只替换日期层；吉祥物想往左挪，拖它那一层就行，背后露出来的是模型补的背景，这时正好看看补得像不像。

要改字更省事的是另一个功能：分层 SVG。它返回一个矢量文件，文字是可编辑的文本元素，外加一张压平的 PNG 预览。

接口里对应的任务名是 `svg_layering`。注意它和上面的 PNG 分层是两回事：一个给你可改的字，一个给你像素图层。

它生成的图都带 SynthID 隐形水印，发布文章说还带 C2PA 内容凭证。这两样怎么看，见 [AI 生成内容要怎么标](https://jracademy.ai/wiki/ai-rules-for-developers/06-ai-content-labels)。

### Qwen-Image-Layered 有什么不同？

它是千问团队公开的模型，专门做一件事：把输入图片分解成多个 RGBA 图层。权重可以下载，README 写明许可证是 Apache 2.0。

层数可以调，README 举例拆成 3 层或 8 层，某一层还能继续往下拆。附带的网页工具能把结果导出成 pptx、zip 和 psd 文件。

有两点容易误会，README 自己写了：

- 文字提示是用来描述整张图的，不能指定某一层放什么
- 公开的权重是为“图片拆图层”调的，直接从文字生成多层图的表现有限

改某一层的内容时，项目用 Qwen-Image-Edit 编辑那一层，再按从下到上的顺序合回去。

跑它需要自己准备显卡环境，示例代码用的是 `cuda`，推荐分辨率 640。团队在 2026 年还发了 1.5 版论文，下载前看清手上拿的是哪个版本。

### 两种做法怎么选？

| 看什么 | Nano Banana 3 | Qwen-Image-Layered |
|---|---|---|
| 怎么用 | 在线产品或 API | 下载权重自己跑 |
| 层数 | 接口写 3 到 6 层 | 可调，可递归拆 |
| 可编辑文字 | 分层 SVG 支持 | 输出是像素图层 |
| 授权 | 用前查 Google 条款 | Apache 2.0 |

图省事、要改文字，先试在线的。图片不方便传出去、想放进自己的流水线，看开源的。本地跑模型的门槛可以参考 [自己的电脑能跑什么模型](https://jracademy.ai/wiki/open-models-guide/03-run-models-locally)。

Apache 2.0 说的是模型本身。你拿去拆的图片有没有使用权，是另一回事。

## 适合哪些活，哪些不适合？

适合的：

- **海报和活动图**：换日期、换标题，画面其他部分不动
- **电商素材**：商品单独一层，换背景和尺寸
- **多语言版本**：文字层单独替换，插画复用
- **简单动效**：前景背景分开，做视差效果

不太适合的：

- 要印刷级的精确字体、间距和色彩规范
- 商品细节一丝都不能变的合规图
- 烟雾、玻璃、大量半透明交叠的画面，拆完务必放大看

它和设计软件源文件的差别在“结构”。设计师的源文件里常有图层命名、分组、参考线、字体设置和可调效果；模型拆出来的 PNG 只有一层层像素。

SVG 版本好一些，文字能改、有分组，但分组是否符合你的团队习惯，得打开看。

## 拆完怎么验收？

别只看叠起来好不好看，那个阶段什么都像对的。把图层一个个关掉看，问题才会露出来。

<!-- figure:qa -->
<div class="jrf" role="group" aria-label="交付前逐层检查，别只看合成图"><p class="jrf-t">交付前逐层检查，别只看合成图 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-rmg05-qa-1"><label for="jrf-rmg05-qa-1">单独打开背景层，补出来的地方没有残影和怪形状</label></div><div><input type="checkbox" id="jrf-rmg05-qa-2"><label for="jrf-rmg05-qa-2">放大看边缘，头发、细线没有缺口或白边</label></div><div><input type="checkbox" id="jrf-rmg05-qa-3"><label for="jrf-rmg05-qa-3">半透明和阴影没有整块丢失</label></div><div><input type="checkbox" id="jrf-rmg05-qa-4"><label for="jrf-rmg05-qa-4">所有层叠回去，和原图位置对得上</label></div><div><input type="checkbox" id="jrf-rmg05-qa-5"><label for="jrf-rmg05-qa-5">文字逐字核对，日期和专名没有写错</label></div><div><input type="checkbox" id="jrf-rmg05-qa-6"><label for="jrf-rmg05-qa-6">实际试改一层，其他层没有跟着变</label></div><div><input type="checkbox" id="jrf-rmg05-qa-7"><label for="jrf-rmg05-qa-7">原图、字体和商标有使用权</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">勾完再发出去</p></div>
<!-- /figure -->

发现某一层切得不好，不用全部推倒。把要求写得更具体再拆一次，比如点明“吉祥物的帽子要算在吉祥物层里”。

招新海报的英文版尤其要查文字。OpenAI 也在限制说明里提到，图片模型在文字的精确摆放和清晰度上仍可能出错。活动日期请人工逐字核对。

## 常见误区

**“拆出来就是原始源文件。”** 不是。被挡住的部分是模型补的，字体信息也可能对不上。

**“图层里的字可以直接改。”** 像素图层里的字是画出来的。想当文本改，要走 SVG 这类矢量输出。

**“层越多越好。”** 层多了管理麻烦，切错的机会也多。按你打算改什么来分层。

**“开源许可证管到所有东西。”** 它管模型的使用条件，不替你解决原图、字体、商标的授权。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Frealtime-multimodal-guide-05-layered-image-editing)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 想让图动起来，看 [AI 视频生成和世界生成怎么选](https://jracademy.ai/wiki/realtime-multimodal-guide/06-video-and-world-generation)
- 出图本身还想练，看 [GPT Image 2 入门](https://jracademy.ai/learn/ai-image/gpt-image-2-overview)
- 今天就能做的一件事：找一张旧海报，先写下你想改的三处，再决定要拆哪几层

## 资料来源

- Google Nano Banana 3 发布文章：https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/
- Gemini API 图片生成文档：https://ai.google.dev/gemini-api/docs/image-generation
- Qwen-Image-Layered README：https://github.com/QwenLM/Qwen-Image-Layered
- Qwen-Image-Layered 论文：https://arxiv.org/abs/2512.15603
- OpenAI 图片生成文档：https://developers.openai.com/api/docs/guides/image-generation

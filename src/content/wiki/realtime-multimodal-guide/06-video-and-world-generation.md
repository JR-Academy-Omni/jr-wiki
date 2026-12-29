---
title: "AI 视频生成和世界生成怎么选：做一段视频，还是做一个能走进去的场景"
wiki: "realtime-multimodal-guide"
order: 6
description: "要固定镜头的成片，用视频生成；要能走动、能交互的场景，用世界生成。选型前先看官方弃用页的停用日期，Sora 接口和 Gemini API 里的几个 Veo 型号都已停用。"
---

**快速回答**

观众只需要看，就做视频；用户要自己走、自己动手，才考虑世界生成。多数课程片头、产品演示、社媒短片属于前者。动手选工具之前，先翻官方弃用页看停用日期。

- 视频生成：镜头由你定，输出一个文件，可以剪辑和发布
- 世界生成：路线由用户定，场景跟着走动和指令变化
- 有的产品实时生成画面，有的生成可导出的 3D 场景，两种差很多
- 接口会停用，提示词、素材和分镜要自己留一份

## 视频生成和世界生成有什么区别？

一句话：视频像看电影，世界像进游乐场。

视频生成给你一段定好的画面。第 3 秒看到什么，每个观众都一样。世界生成给你一个场景，往左走还是往右走，看到的东西不同。

全章用一个例子：假设你要介绍一家虚拟的老茶馆。

想要“镜头从门口推到柜台，老板抬头打招呼”，这是视频。想让访客自己进门、绕到后院看看，这是世界。

### 怎么判断自己要哪一种？

<!-- figure:choose -->
<div class="jrf" role="group" aria-label="先看用户要做什么，再决定生成什么"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">先看用户要做什么，再决定生成什么 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-rmg06-choose" id="jrf-rmg06-choose-1" checked><label for="jrf-rmg06-choose-1">只是看</label><input type="radio" name="jrf-rmg06-choose" id="jrf-rmg06-choose-2"><label for="jrf-rmg06-choose-2">边走边看</label><input type="radio" name="jrf-rmg06-choose" id="jrf-rmg06-choose-3"><label for="jrf-rmg06-choose-3">要带走</label><div class="t-coral"><b>做视频</b><span>镜头和节奏由你决定，输出一个文件。</span><ul><li>课程片头、产品演示、社媒短片</li><li>容易审核和剪辑</li><li>长内容要分镜头拼</li></ul></div><div class="t-sky"><b>实时生成的世界</b><span>用户移动，画面当场生成。</span><ul><li>氛围探索、互动体验原型</li><li>连续时长有限</li><li>细节可能漂移</li></ul></div><div class="t-mint"><b>生成 3D 场景</b><span>生成持久场景，可导出资产。</span><ul><li>游戏引擎、空间设计</li><li>可录制飞行镜头</li><li>导出后还要人工清理检查</li></ul></div></div><p class="jrf-c">点开你最像的那种需求</p></div>
<!-- /figure -->

有个省钱的判断法：把需求写成一句话。动词是“看、播、发”，选视频；动词是“走、逛、试”，再看世界生成。

拿不准就先做视频，给三五个人看看他们会不会想“走进去”。成片好控制、好审核、好发布，做完还能当世界场景的参考图。

## 做视频现在能用什么？

拿 Gemini API 里的 Gemini Omni 1.2 Flash（`gemini-omni-1.2-flash`）举例。它接收文字、图片、视频，生成带原生声音、最长 15 秒的视频。

常用能力和限制，按接口文档：

- **对话式修改**：用自然语言继续改，改灯光时可以加一句“其他保持不变”
- **参考图**：最多 6 张，帮角色和物体保持一致
- **首尾帧**：给开头和结尾两张图生成过渡，时长限 3 到 10 秒
- **续写**：每次接 3 到 10 秒，总长最多 30 秒，只能往结尾接
- **地区限制**：欧洲经济区、瑞士、英国用户目前不能编辑或续写自己上传的视频

默认输出 720p。能力清单会跟着版本变，开工前对一下官方发布记录，具体开通范围以你账号里看到的为准。

做完视频想知道 AI 标识怎么处理，看 [AI 生成内容要怎么标](https://jracademy.ai/wiki/ai-rules-for-developers/06-ai-content-labels)。

### 视频提示词怎么写？

接口文档的建议很朴素：写清场景、镜头怎么动、光线和气氛。声音也可以写，不写的话模型会自己配一条它觉得合适的音轨。

茶馆第二个镜头可以这样写：“傍晚的老茶馆，镜头从门口缓缓推向柜台，暖黄色灯光，有轻轻的茶具碰撞声，不要背景音乐。”

想让某件事在特定时间发生，用大白话说就行，比如“两秒后老板抬头”。文档说没有固定语法。

改片时反过来，越短越好：“把灯光改暗一点，其他保持不变。”一股脑提五个要求，出了问题你都不知道是哪一句惹的。

招牌和字幕这类文字要单独检查。更稳的做法是生成时少放字，剪辑时自己加。

## 为什么选型要先看停用日期？

因为视频生成的接口换得很快。你照着一篇旧教程写好流程，跑起来可能已经没这个型号了。

<!-- figure:dates -->
<div class="jrf" role="group" aria-label="旧教程里的视频接口，有几个已经停了"><p class="jrf-t">旧教程里的视频接口，有几个已经停了</p><ol class="jrf-time"><li><b>2026-04-26</b><span>Sora 网页和 App 停止</span></li><li><b>2026-06-30</b><span>Gemini API 的 Veo 3.0 与 2.0 一批型号停用日期</span></li><li><b>2026-09-24</b><span>Sora API 停止</span></li><li><b>2026-10-22</b><span>Gemini API 的 Veo 3.1 预览型号停用日期</span></li></ol><p class="jrf-c">日期来自 OpenAI 与 Google 的官方页面</p></div>
<!-- /figure -->

几条现状，都来自官方页面：

- Sora 的网页和 App 在 2026 年 4 月 26 日停止，Sora API 在 9 月 24 日停止
- OpenAI 弃用页对 Videos API 写的是没有一对一的替代品
- Gemini API 弃用页里，Veo 3.1 的几个预览型号停用日期是 2026 年 10 月 22 日，推荐换成 `gemini-omni-1.2-flash`

注意范围：上面说的是这些接口和型号。Google 的另一个企业平台上还有 Veo 3.1 正式版，弃用通知把它列为替代选项之一。

Gemini 弃用页还提醒，表里的停用日期是最早可能下线的时间，确切日期会提前通知。每个月扫一眼这页，比出事后救火划算。

## 能走进去的世界，现在有哪些做法？

先分两类。一类边走边生成画面，像一场实时直播；另一类先生成一个 3D 场景，存下来反复看、还能导出。

**Genie 4（Google DeepMind）**：用一段文字或一张图开场，探索中用提示词改天气、加角色。官方说目前连续交互大约一分钟，画面细节和物体可能逐渐漂移。

它可以在 Project Genie 里用，先向符合条件的 Google AI Ultra 订阅者开放，官方页面还列了 Gemini API 和 AI Studio。同一页又写着先给受信测试者，能不能用要登录自己看。

**Marble（World Labs）**：从文字、图片、视频或粗略的 3D 结构生成持久的 3D 世界。可以导出网格和模型给游戏引擎或 Blender 用，官方给的“创建世界”预计时间约 5 分钟。

**Runway GWM-1**：2025 年 12 月发布，逐帧实时生成，能用镜头姿态等动作控制。其中可探索环境这一支叫 GWM Worlds；发布页给的是 GWM-1 早期访问申请表。

挑之前问自己三件事：能连续走多久、成果能不能导出、账号现在能不能开通。宣传片里的效果再好看，这三条有一条过不了，项目就推不动。

茶馆如果要放进游戏引擎里继续做，看能导出 3D 资产的；只想快速感受空间氛围，实时生成的更直接。

## 分镜流程怎么走？

不管做哪种，先写分镜再点生成。分镜就是把片子拆成一个个镜头，写清每个镜头看到什么、怎么动、什么声音。

<!-- figure:storyboard -->
<div class="jrf" role="group" aria-label="先写分镜，再一个镜头一个镜头地做"><p class="jrf-t">先写分镜，再一个镜头一个镜头地做</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>写一句话</b><span>给谁看，看完记住什么。</span></li><li class="t-sky"><span class="jrf-n">2</span><b>拆镜头</b><span>每个镜头写画面、动作、声音。</span></li><li class="t-mint"><span class="jrf-n">3</span><b>备参考图</b><span>固定角色和场景的样子。</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>逐个生成</b><span>不满意只改一件事。</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>剪辑核对</b><span>查文字、人脸、招牌，再标注 AI 生成。</span></li></ol><p class="jrf-c">老茶馆短片的制作顺序</p></div>
<!-- /figure -->

茶馆视频可以这样拆：门口招牌、推门进店、老板抬头。三个镜头分别生成，比让模型一口气演完好改得多。

接口文档建议，改视频的提示词越简单越好，写得太啰嗦容易改出意料之外的东西。一次只改一件事。

做世界场景时，分镜换成“路线图”：入口在哪、能走到哪三个点、每个点要看到什么。

想要统一画风，可以先把关键画面做成图片再喂给模型，图片的拆层改法见 [可编辑图层](https://jracademy.ai/wiki/realtime-multimodal-guide/05-layered-image-editing)。

成片或场景交出去之前，再过一遍人工检查：人物前后是不是同一张脸，招牌有没有乱码，用到的参考图你有没有使用权。涉及真实的人和地点，要更小心一点。世界场景还要自己走一圈，绕到背面和角落看看，那里最容易出现穿帮。

## 常见误区

**“世界生成是更高级的视频，所以应该优先用。”** 是两种东西。观众只看一遍的内容，做成可走动场景只会多出审核量。

**“能实时走动，就能当游戏用。”** 目前公开的限制说得很明白：时长有限，细节会漂，复杂交互仍是研究难题。

**“生成的场景和真实地点一样。”** Genie 4 页面写明，还不能完全准确地模拟现实地点。招生、导览类内容要用实拍核对。

**“接口接好就不用管了。”** 上面的停用日期就是反例。代码里把模型名做成配置项，素材和提示词本地存档。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Frealtime-multimodal-guide-06-video-and-world-generation)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 片子还缺配乐，看 [AI 音乐生成怎么用](https://jracademy.ai/wiki/realtime-multimodal-guide/07-ai-music-generation)
- 对机器人训练里的仿真好奇，看 [机器人为什么先在仿真里练](https://jracademy.ai/wiki/embodied-ai-guide/02-robot-simulation-sim2real)
- 今天就能做的一件事：把你想做的内容写成一句话，圈出动词，再写三个镜头

## 资料来源

- Gemini Omni Flash 接口文档：https://ai.google.dev/gemini-api/docs/omni
- Gemini API 弃用页：https://ai.google.dev/gemini-api/docs/deprecations
- Gemini API 发布记录：https://ai.google.dev/gemini-api/docs/changelog
- OpenAI 弃用页：https://developers.openai.com/api/docs/deprecations
- OpenAI Sora 停用说明：https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
- Genie 4 页面：https://deepmind.google/models/genie/
- World Labs Marble 文档：https://docs.worldlabs.ai/
- Runway GWM-1 发布页：https://runwayml.com/research/introducing-runway-gwm-1

---
title: "能看屏幕和摄像头的 AI 怎么工作：实时视觉模型的用法和边界"
wiki: "realtime-multimodal-guide"
order: 2
description: "实时视觉模型在通话中持续接收声音和画面帧，边看边听边说。本章讲它和上传截图的区别、帧率的影响、适合带着做和排错的场景、读小字和快动作的短板，以及开共享前要关什么。"
---

**快速回答**

能看屏幕和摄像头的 AI，是在对话过程中不停接收画面帧和声音，一边看一边决定要不要开口。它很适合“手上正忙，需要有人在旁边指点”的事。要精确读数、画面里有隐私时，别指望它，也别给它看。

- 它看到的是一帧一帧的画面，帧与帧之间的事可能漏掉
- 和上传截图比，多了时间感和主动插话
- 适合带着做、排错、练口语、读招牌菜单
- 小字、快动作、“你刚才到底做没做”都可能看错
- 开共享前先关通知、密码管理器和无关窗口

## 实时视觉和上传一张截图，有什么不一样？

上传截图像给朋友发照片：你挑好角度，发过去，问一句，它答一句。画面停在那一刻。

实时视觉更像开着视频通话。模型持续处理你的语音和画面，还要判断什么时候该说话。OpenAI 在 2026 年 12 月发布的 GPT-Live-1.2 就支持全双工视频，全双工的意思是听、说、看可以同时进行。

咱们用一个例子讲到底：假设你刚买了新路由器。摄像头对着机器背面，它帮你认网线该插哪个口；接着你共享手机屏幕，它带你一页页填设置。

<!-- figure:photo-vs-live -->
<div class="jrf" role="group" aria-label="截图看一个瞬间，实时视觉跟着过程走"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">截图看一个瞬间，实时视觉跟着过程走</p><div class="jrf-cards"><div class="t-coral"><b>上传截图</b><span>一问一答</span><ul><li>画面固定</li><li>你决定给它看什么</li><li>适合看报错、读长文</li></ul></div><div class="t-sky"><b>实时视频或屏幕</b><span>边看边听边说</span><ul><li>持续接收画面</li><li>会判断何时插话</li><li>适合带着做、排错</li></ul></div></div><p class="jrf-c">按你要问的是“这是什么”还是“下一步怎么做”来选。</p></div>
<!-- /figure -->

如果只是想问“这个报错什么意思”，一张清楚的截图往往就够了，还能放大了看。

### 它怎么知道什么时候该开口？

这是实时模型和一问一答最不一样的地方。没人按发送键，它得自己判断：现在插话是帮忙，还是添乱。

Thinking Machines 放过两个对照很鲜明的演示。一个是辅导作业的场景，学生一出错，它及时提醒。另一个是诊室场景，它在就诊前向医生做简报，医生和病人交谈时保持安静、只做记录，被叫到才说话。

所以开场先交代清楚规矩很划算。比如“我插错口马上喊停，插对了不用夸”。GPT-Live-1.2 还让开发者用 `speech_eagerness` 参数调接话快慢。

## 画面是怎么送进模型的？

模型并不是像人眼那样连续地看。画面按帧送进去，帧率（FPS）就是每秒几张。声音走另一路，模型把两边对在一起理解。

拿 Google 的 Gemini Live API 来说，输入画面可以走 WebRTC 视频轨道，或每秒 1 帧的 JPEG；另一套 `BidiGenerateContent` 接口写的是 JPEG 不超过 1 FPS。Gemini Live Duplex 1 是持续的 1 FPS 视觉。

Thinking Machines 的 Inkling Interaction 也类似：试玩页面用 1 FPS，官方说明模型和 API 支持更高帧率。他们自己讲得很直白，帧率高能抓住快动作，但处理成本也更高。

分辨率呢？本章查的几份官方页面没写统一的数字，接入前到所用接口的文档里确认。

<!-- figure:frame-path -->
<div class="jrf" role="group" aria-label="模型拿到的是一张张帧，间隙里的事可能漏掉"><p class="jrf-t">模型拿到的是一张张帧，间隙里的事可能漏掉</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>采集</b><span>摄像头或屏幕共享提供画面</span></li><li class="t-sky"><span class="jrf-n">2</span><b>取帧</b><span>按帧率送入，例如每秒 1 帧</span></li><li class="t-mint"><span class="jrf-n">3</span><b>理解</b><span>画面和你的话放在一起看</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>回应</b><span>开口、保持安静，或交给后台处理</span></li></ol><p class="jrf-c">从左到右是画面进入对话的过程。</p></div>
<!-- /figure -->

1 FPS 意味着什么？你飞快地插上网线又拔掉，它可能压根没看见。所以动作做慢一点，做完停一下。

### 接路由器这件事，实际会怎么聊？

假设你这样开场：“我要装这台路由器，一步一步来，每步等我做完。”然后把摄像头对准背面接口。

它认接口时，你把标签凑近、停稳。它说插哪个口，你插好后让镜头再停两秒，问一句“对了吗”。指示灯是什么颜色，也顺口念给它听，多一路信息少一次误判。

轮到手机设置，切成屏幕共享。到输入 Wi-Fi 密码那一步，先停掉共享，填完再开。最后别只听它说“装好了”，自己打开一个网页确认。

## 哪些场景适合用它？

一句话：眼睛和手都占着，打字不方便，错了也能马上发现的事。

- **带着做。** 组装家具、换轮胎、照着菜谱做饭，让它看一步说一步。
- **排错。** 洗碗机不工作、路由器灯不对，把现场给它看。
- **软件上手。** 共享屏幕，让它带你找设置项、搭第一个仪表盘。
- **学习和练口语。** 指着身边的东西用外语描述，或者让它在你做题时适时提醒。
- **读身边的文字。** 旅行时看菜单、路牌、博物馆说明。

它对视障或低视力的人也可能很有帮助。OpenAI 提到，Be My Eyes 这款应用一直在测试用 GPT-Live-1.2 提供周围环境的实时指引。

练口语时可以提前说好规则，比如“我说完一整句再纠正”。想了解声音这一半怎么搭，看[实时语音怎么选](https://jracademy.ai/wiki/realtime-multimodal-guide/01-voice-agents)。

## 哪些事别指望它？

先看厂商自己承认的短板。OpenAI 写的是：可能漏掉快动作、读错小字，或者说你完成了某一步，其实你跳过了。

Thinking Machines 也说，模型看不清时通常会告诉你，但文字半清不楚时，可能直接编一个出来。

所以这些情况要换办法：

- 精确读数：电表、药品剂量、序列号、验证码，自己看，或拍清晰照片再核对
- 医疗、电气、车辆这类错了会伤人的判断，找专业人士
- 需要抓住瞬间的事，比如很快的手势
- 画面里有别人的脸、证件、病历、公司机密

病历要单独说一句：Thinking Machines 写明 Inkling Interaction 不符合 HIPAA（美国医疗隐私法规），不应用于受保护的健康信息。别的产品能不能用，也要查各自的条款。

<!-- figure:can-it -->
<div class="jrf" role="group" aria-label="先猜再看：这几件事能放心交给它吗"><p class="jrf-t">先猜再看：这几件事能放心交给它吗 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>让它看着我把书桌的板子装对顺序</summary><div>适合。动作慢、看得清，装错了也能返工。</div></details><details><summary>让它读药盒上的剂量小字</summary><div>别只靠它。小字可能读错，自己核对或问药师。</div></details><details><summary>我很快按了一下按钮，问它按的哪个</summary><div>不一定看到。低帧率下，瞬间动作可能落在两帧之间。</div></details><details><summary>它说第三步完成了</summary><div>再看一眼。厂商写明它可能把跳过的步骤说成已完成。</div></details></div><p class="jrf-c">点开看答案。</p></div>
<!-- /figure -->

## 开共享之前要关掉什么？

屏幕共享很诚实，你屏幕上弹出什么，它就看到什么。

数据怎么处理要看产品说明。比如 Inkling Interaction 的试玩页面写明，会话会被录下并保存用于信任与安全目的，可能由公司和服务商审查，不用于训练模型。ChatGPT 这边，OpenAI 说摄像头只在你打开实时视频时启用。

开摄像头前也扫一眼背景：白板上的内容、桌上的快递单、家里其他人。

<!-- figure:before-share -->
<div class="jrf" role="group" aria-label="点开始共享前，花一分钟清场"><p class="jrf-t">点开始共享前，花一分钟清场 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-rmg02-before-share-1"><label for="jrf-rmg02-before-share-1">打开勿扰模式，关掉消息和邮件通知</label></div><div><input type="checkbox" id="jrf-rmg02-before-share-2"><label for="jrf-rmg02-before-share-2">退出密码管理器和网银页面</label></div><div><input type="checkbox" id="jrf-rmg02-before-share-3"><label for="jrf-rmg02-before-share-3">关掉无关窗口和标签页</label></div><div><input type="checkbox" id="jrf-rmg02-before-share-4"><label for="jrf-rmg02-before-share-4">收起证件、病历、快递单</label></div><div><input type="checkbox" id="jrf-rmg02-before-share-5"><label for="jrf-rmg02-before-share-5">身边人知道摄像头开着</label></div><div><input type="checkbox" id="jrf-rmg02-before-share-6"><label for="jrf-rmg02-before-share-6">查过这个产品怎么保存会话</label></div><div><input type="checkbox" id="jrf-rmg02-before-share-7"><label for="jrf-rmg02-before-share-7">用完立刻停止共享</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">点一下可以勾选。</p></div>
<!-- /figure -->

## 开发者想自己做一个，从哪里下手？

三条路可以看：OpenAI API 里的 GPT-Live-1.2 支持实时视频；Google 的 Gemini Live Duplex 1 面向全双工音视频；Inkling 的 Interaction API 目前是小范围预览。

Duplex 1 有两点要留意。它主要针对英文优化，其他语言表现可能不同；官方也写明不是给常开型应用准备的。

浏览器和手机端直连时，Google 建议由后端签发短期令牌，别把正式密钥放进前端。测试时拿暗光、反光、手抖、小字这些真实画面去试。

很长的通话还要考虑上下文。模型一次能记住的内容有限，历史太长就得压缩。Inkling 的做法是会话继续进行，另一个模型在旁边整理历史，整理好再无缝切过去。自己搭的话，关键信息（型号、已完成的步骤）最好由应用另外记一份。

费用也和画面有关。帧率越高处理成本越高，而且不同接口计费单位不一样，Gemini Live Duplex 1 就是按会话分钟数加思考 token 算（token 是模型计量内容的小单位）。先用低帧率跑通，确实漏掉了要紧动作再往上加。

## 常见误区

- **它在“看视频”，所以什么都不会漏。** 按帧采样，间隙里的事可能看不到。
- **它说看到了就是真的。** 关键步骤自己再确认一眼。
- **厂商榜单第一，就适合我。** 发布页的成绩是厂商自己整理的，拿你的场景试。
- **关掉对话框就等于没留下记录。** 保存和审查规则看各家条款。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Frealtime-multimodal-guide-02-realtime-vision)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 光看不动手还不够？读[AI 操作电脑是怎么做到的](https://jracademy.ai/wiki/realtime-multimodal-guide/03-computer-use-agents)。
- 回到声音部分：[AI 语音智能体怎么做](https://jracademy.ai/wiki/realtime-multimodal-guide/01-voice-agents)。

今天可以做个小实验：拿一张小票给手头的实时模型看，让它念金额，再自己对一遍。

## 资料来源

- OpenAI GPT-Live-1.2 发布文章：https://openai.com/index/introducing-gpt-live-1-2/
- Google Gemini Live API 概览：https://ai.google.dev/gemini-api/docs/live
- Thinking Machines Inkling Interaction：https://thinkingmachines.ai/news/inkling-interaction/

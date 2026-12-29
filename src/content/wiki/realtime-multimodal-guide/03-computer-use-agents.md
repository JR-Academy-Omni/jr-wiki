---
title: "AI 操作电脑是怎么做到的：截图、点击和什么时候该用"
wiki: "realtime-multimodal-guide"
order: 3
description: "AI 操作电脑靠一个循环：看屏幕截图，决定点哪里或打什么字，由你的程序执行，再截图检查。本章对比三家接口，讲清何时用接口更好、怎么隔离和设确认点、点歪的原因和评测看法。"
---

**快速回答**

模型自己碰不到你的鼠标。它看一张截图，说“点这里”，你的程序替它点，再截一张图给它看，如此循环到任务完成。有现成接口的活优先走接口，只能靠界面操作的活才轮到它。

- 核心是“看、想、做、再看”的循环
- 执行环境由你提供，权限也由你控制
- 放进隔离环境，只给任务需要的账号和网站
- 付款、发送、删除前要人点头
- 别只听它说做完了，去查实际结果

## AI 是怎么“用电脑”的？

想象你在电话里指挥一个看得见屏幕照片、但手伸不过来的朋友。他说“点右上角那个按钮”，你点完，再拍一张发过去。

模型和你的程序就是这么配合的。你发给它任务和当前画面，它返回一个动作：点击、滚动、按键或输入文字。你的代码执行，截新图传回去。这个来回叫智能体循环（agent loop）。

用一个例子贯穿全章：假设你要把一批报销单录进公司的旧系统，这个系统只有网页表单，没有接口。模型要做的是找到输入框、填金额、选类别、提交，再确认记录真的出现了。

<!-- figure:loop -->
<div class="jrf" role="group" aria-label="模型只提动作，动手和截图的是你的程序"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">模型只提动作，动手和截图的是你的程序</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>给任务</b><span>发送任务说明和当前截图</span></li><li class="t-sky"><span class="jrf-n">2</span><b>提动作</b><span>模型返回点击或输入</span></li><li class="t-mint"><span class="jrf-n">3</span><b>执行</b><span>先查权限，再操作环境</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>再截图</b><span>把结果传回，检查是否成功</span></li></ol><p class="jrf-c">第四步之后回到第二步，直到任务完成或被叫停。</p></div>
<!-- /figure -->

也有不靠逐张截图的做法。OpenAI 的 Skydive 是一款桌面产品，它给模型发整个桌面的实时视频，动作进行中模型也能看着。

### 录一张报销单，循环里发生了什么？

第一张截图是空表单。模型说点金额框，你点完回传新图；它看到光标在框里，再让你输入数字。类别下拉框没展开成功的话，下一张图会暴露问题，它可以换个办法重试。

走到“提交”按钮时，你的程序先拦下来，把金额和类别列给人看。人点了同意才放行。提交后再去记录列表里找这一条，找到了才算完，找不到就如实报失败，别急着重交，免得录两遍。

## Claude、OpenAI、Gemini 的接口有什么异同？

共同点很清楚：模型提出动作，环境和执行都在你这边。三家也都提醒要隔离运行、重要操作找人确认。

差别主要在动作怎么表达、坐标怎么算。

<!-- figure:three-apis -->
<div class="jrf" role="group" aria-label="三家都要你搭执行环境，差别在动作和坐标"><p class="jrf-t">三家都要你搭执行环境，差别在动作和坐标 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-rmg03-three-apis" id="jrf-rmg03-three-apis-1" checked><label for="jrf-rmg03-three-apis-1">Claude</label><input type="radio" name="jrf-rmg03-three-apis" id="jrf-rmg03-three-apis-2"><label for="jrf-rmg03-three-apis-2">OpenAI</label><input type="radio" name="jrf-rmg03-three-apis" id="jrf-rmg03-three-apis-3"><label for="jrf-rmg03-three-apis-3">Gemini</label><div class="t-coral"><b>Computer use 工具集</b><span>桌面截图加鼠标键盘控制。</span><ul><li>坐标按回传截图的像素</li><li>可一次返回一串动作</li><li>纯网页任务另有浏览器工具</li></ul></div><div class="t-sky"><b>Responses API</b><span>两种接法可选。</span><ul><li>写代码操作界面</li><li>computer 工具返回结构化动作</li><li>对 GPT-6 Astra 推荐写代码</li></ul></div><div class="t-mint"><b>Computer Use 工具</b><span>支持浏览器、手机、桌面环境。</span><ul><li>归一化坐标 0 到 1000</li><li>动作附带意图说明</li><li>可能要求用户确认或直接拦截</li></ul><em>环境支持范围指 Gemini 4 和 3.x 模型。</em></div></div><p class="jrf-c">点标签切换，内容依据各家官方文档。</p></div>
<!-- /figure -->

OpenAI 还有两条路：一是让模型写代码，用 Playwright 或 PyAutoGUI 这类库去操作，一次调用可以带循环和条件判断；二是用 `computer` 工具返回结构化的鼠标键盘动作。对 GPT-6 Astra，官方推荐写代码这条。

Claude 可以一次返回一小串动作，你要按顺序执行，有一步失败就停下。所以确认检查得放在每个动作执行之前，不能等整串跑完。

具体支持哪些模型变动很快，接入时看各家文档的模型列表。

## 已经有 API 了，还要让它点屏幕吗？

多半不用。调接口拿到的是结构化结果，不怕按钮换位置，也不用一张张传截图。成本上，OpenAI 文档写明截图按图片输入计费，托管环境可能另收费。

报销这个例子里，如果系统哪天开放了录入接口，就该换过去。能用 [MCP](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide) 或函数调用接上的功能，OpenAI 也说可以保留原接口。

如果任务完全在网页里，Anthropic 建议看它的浏览器工具，直接读写页面，不需要整套桌面。三种路线的取舍见[浏览器智能体怎么选](https://jracademy.ai/wiki/realtime-multimodal-guide/04-browser-agents)。

适合点屏幕的活：没有接口的旧软件、跨几个桌面应用的流程、界面自动化测试。不适合的：要求分秒必争、要求一点不能错、或者必须接触大量敏感信息又没人盯着。Claude 文档就提醒，延迟对真人实时协作来说可能太慢。

## 怎么让它安全地跑起来？

先记住一点：屏幕上的文字是外部内容，不是你的命令。网页或图片里藏一句话，想让模型改去干别的，这叫提示注入。防法是让它没机会闯祸，外加让人把关。

**隔离环境。** 用专门的虚拟机或容器，或全新的浏览器配置。网站用白名单，只放任务需要的。

**最小权限。** 给它单独的账号，能录报销就够了，别给审批和付款权限。密码别出现在页面文字和截图里。

**确认点。** 活可以先干到最后一步前，再停下来问人。问的时候说清要做什么、数据发给谁。OpenAI 提醒，把敏感数据打进表单就已经算传出去了。

**限额和取消。** 设步数、时间或费用上限，随时能停。

**查结果。** 回系统里核对记录，别只看它最后那句总结。

截图会发给模型服务商。Claude 的这个工具在客户端执行，截图和操作记录存在你的环境里，但 API 请求本身仍按各自的数据保留政策处理。上线前看清条款，也要告诉用户风险、取得同意。

更完整的思路见[智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security)。

<!-- figure:before-run -->
<div class="jrf" role="group" aria-label="放它动手前，先确认闯祸范围够小"><p class="jrf-t">放它动手前，先确认闯祸范围够小 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-rmg03-before-run-1"><label for="jrf-rmg03-before-run-1">跑在专用虚拟机、容器或全新浏览器里</label></div><div><input type="checkbox" id="jrf-rmg03-before-run-2"><label for="jrf-rmg03-before-run-2">网站和动作有白名单</label></div><div><input type="checkbox" id="jrf-rmg03-before-run-3"><label for="jrf-rmg03-before-run-3">账号只有任务需要的权限</label></div><div><input type="checkbox" id="jrf-rmg03-before-run-4"><label for="jrf-rmg03-before-run-4">付款、发送、删除前要人确认</label></div><div><input type="checkbox" id="jrf-rmg03-before-run-5"><label for="jrf-rmg03-before-run-5">设了步数、时间或费用上限</label></div><div><input type="checkbox" id="jrf-rmg03-before-run-6"><label for="jrf-rmg03-before-run-6">能随时取消和接管</label></div><div><input type="checkbox" id="jrf-rmg03-before-run-7"><label for="jrf-rmg03-before-run-7">完成后核对系统里的实际记录</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">点一下可以勾选。</p></div>
<!-- /figure -->

## 为什么它会点歪？

最常见的坑是坐标缩放。你截了一张大屏，缩小后发给模型，它按小图给坐标，你直接拿去点大屏，就整体偏了。

Claude 按你回传截图的像素给坐标，接口不会替你缩图，超过尺寸限制的图会被拒收。缩了图，就要记下比例，点击时换算回去。macOS 的 Retina 屏还要算上 2 倍像素比。

Gemini 给的是归一化坐标，横竖都按 0 到 1000 表示，要按实际屏幕换算成像素。两家写法混用，一定点错。

还有几种情况：目标太小，缩图后细节没了；宽高比被拉变形；页面上有两个长得差不多的按钮。滚动和电子表格操作，Claude 文档也点名说可能不稳。

排查时把点击位置画在截图上存下来，一眼就知道是算错了还是认错了。

## OSWorld 这类评测该怎么看？

OSWorld 是让智能体在真实电脑环境里完成开放任务的评测，原版有 369 个任务，用 134 个执行类检查函数判断结果。也就是看电脑里的状态对不对，不只听模型怎么说。

看分数时先问三件事：版本是哪个、题量是否一样、谁测的。原版里有 8 个 Google Drive 任务可能在初始化时出问题，官方允许排除，只跑 361 个。

拿产品例子说，OpenAI 称 Skydive 在 OSWorld 2.1 上准确率和同一模型的原有电脑操作功能接近，每个任务从约 11 分钟缩到约 2 分钟。这是厂商自己测的，2.1 和上面的原版也不能混着比。

Skydive 通过 ChatGPT 桌面应用使用，会在发消息、永久删除文件等动作前请你过目。发布页写的是先上 macOS，另有 12 月 18 日的更新说 Windows 版已可用；套餐和地区限制以官方页面为准。

自己选型时，挑十个你的真实任务跑一遍，比任何榜单都管用。方法见[智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。

## 常见误区

- **它能像人一样接管整台电脑。** 它只能做你的环境允许的动作。
- **提示词里写“别乱点”就安全了。** 权限和拦截要做在程序和环境里。
- **有注入检测就不用隔离。** 检测是多一层，隔离和确认照样要。
- **演示里很快，我这里也一样。** 页面加载和应用渲染慢，它一样得等。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Frealtime-multimodal-guide-03-computer-use-agents)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 网页任务为主，接着读[浏览器智能体怎么选](https://jracademy.ai/wiki/realtime-multimodal-guide/04-browser-agents)。
- 想边看边聊而不是让它动手，读[实时视觉模型怎么用](https://jracademy.ai/wiki/realtime-multimodal-guide/02-realtime-vision)。

今天就能做的一件事：挑一个你每周都在重复点的流程，标出哪一步一旦点错就撤不回，那里就是第一个确认点。

## 资料来源

- Claude Computer use 工具文档：https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
- OpenAI Computer use 指南：https://developers.openai.com/api/docs/guides/tools-computer-use
- OpenAI Computer use 集成做法：https://developers.openai.com/api/docs/guides/tools-computer-use-integration
- Gemini Computer Use 文档：https://ai.google.dev/gemini-api/docs/computer-use
- OpenAI Skydive 发布页：https://openai.com/index/meet-skydive/
- OSWorld 项目页：https://os-world.github.io/

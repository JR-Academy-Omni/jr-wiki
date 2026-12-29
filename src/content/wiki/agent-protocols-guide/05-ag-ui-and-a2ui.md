---
title: "AG-UI 和 A2UI 有什么区别：智能体怎么把过程和界面传给前端"
wiki: "agent-protocols-guide"
order: 5
description: "AG-UI 是传事件流的通信协议，让前端实时看到智能体在做什么；A2UI 是用数据描述界面的规范，由你的组件画出来。两者能搭着用，MCP Apps 走的是嵌网页的路。"
---

**快速回答**

AG-UI 管“过程怎么传”：智能体干活时，把文字、工具调用、状态变化拆成一个个事件推给前端。A2UI 管“界面长什么样”：智能体用 JSON 描述要显示的组件，前端用自己的组件画出来。名字像，干的事不一样，还经常搭档。

- AG-UI 是事件协议，连接面向用户的应用和智能体后端
- A2UI 是生成式界面（由模型现场组界面）的规范，传的是数据，不是代码
- MCP Apps 是第三条路：工具直接给一整个 HTML 界面，放进沙箱里运行
- 只要纯文字聊天的话，A2UI 和 MCP Apps 都可以先不上

## 为什么只返回一段文字不够用？

假设你的航班延误了，你对助手说“帮我改签下一班直飞，要靠过道”。智能体得查航班、比时间、等你挑、再下单。

传统接口是“发请求、拿结果、结束”。智能体干活时间长、边做边吐中间结果，下一步做什么也不固定。用户盯着一个转圈的图标，很快就怀疑它是不是卡死了。

这里其实藏着两个问题。一是过程怎么实时传到屏幕上，二是需要用户挑选时，界面从哪来。AG-UI 解决前一个，A2UI 解决后一个。

<!-- figure:three-ways -->
<div class="jrf" role="group" aria-label="三条路传的东西不同：事件、界面描述、整个网页"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">三条路传的东西不同：事件、界面描述、整个网页</p><div class="jrf-cards"><div class="t-coral"><b>AG-UI</b><span>传事件流</span><ul><li>文字、工具调用、状态</li><li>解决过程可见</li></ul></div><div class="t-sky"><b>A2UI</b><span>传界面描述</span><ul><li>JSON 指定组件和数据</li><li>用你的组件来画</li></ul></div><div class="t-mint"><b>MCP Apps</b><span>传一整个网页</span><ul><li>工具提供 HTML 界面</li><li>在沙箱 iframe 里运行</li></ul></div></div><p class="jrf-c">按“线上传的是什么”来区分。</p></div>
<!-- /figure -->

## AG-UI 是什么，事件流长什么样？

AG-UI 全称 Agent–User Interaction Protocol，是一个开放、轻量、基于事件的协议。你可以把它想成外卖订单页的进度条：接单了、在做了、骑手出发了，一条条推给你。

它建在 HTTP、WebSocket 这些 Web 基础协议之上。客户端也不一定是网页，终端、手机 App、聊天平台都可以接，因为协议描述的是事件流，没有限定渲染目标。

改签这件事，前端收到的东西大致是这个顺序：

<!-- figure:event-flow -->
<div class="jrf" role="group" aria-label="一次运行有头有尾，中间的内容分段到达"><p class="jrf-t">一次运行有头有尾，中间的内容分段到达</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">前端</i><u aria-label="发给">→</u><i class="t-sky">智能体</i></span><span>改签下一班直飞</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-coral">前端</i></span><span>RunStarted</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-coral">前端</i></span><span>ToolCallStart：查航班</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-coral">前端</i></span><span>ToolCallArgs、ToolCallEnd</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-coral">前端</i></span><span>ToolCallResult：航班列表</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-coral">前端</i></span><span>TextMessageStart</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-coral">前端</i></span><span>TextMessageContent、End</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-coral">前端</i></span><span>RunFinished</span></li></ol><p class="jrf-c">改签场景下的事件顺序示意，省略了部分事件字段。</p></div>
<!-- /figure -->

每次运行以 `RunStarted` 开头，以 `RunFinished`（正常结束）或 `RunError`（出错）收尾，这两端是必须有的。中间的步骤事件 `StepStarted`、`StepFinished` 可有可无。

文字和工具调用都是分段到达的。前端按收到的顺序，把同一个 `messageId` 或 `toolCallId` 下的 `delta`（增量片段）拼起来。

## AG-UI 有哪些事件类型？

不用背全，先认几大类：

<!-- figure:event-types -->
<div class="jrf" role="group" aria-label="事件按用途分组，认组名就够上手"><p class="jrf-t">事件按用途分组，认组名就够上手 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-apg05-event-types" id="jrf-apg05-event-types-1" checked><label for="jrf-apg05-event-types-1">生命周期</label><input type="radio" name="jrf-apg05-event-types" id="jrf-apg05-event-types-2"><label for="jrf-apg05-event-types-2">文字</label><input type="radio" name="jrf-apg05-event-types" id="jrf-apg05-event-types-3"><label for="jrf-apg05-event-types-3">工具</label><input type="radio" name="jrf-apg05-event-types" id="jrf-apg05-event-types-4"><label for="jrf-apg05-event-types-4">状态</label><input type="radio" name="jrf-apg05-event-types" id="jrf-apg05-event-types-5"><label for="jrf-apg05-event-types-5">子智能体</label><input type="radio" name="jrf-apg05-event-types" id="jrf-apg05-event-types-6"><label for="jrf-apg05-event-types-6">扩展</label><div class="t-coral"><b>一次运行的边界</b><span>用来控制加载状态和进度。</span><ul><li>RunStarted、RunFinished、RunError</li><li>StepStarted、StepFinished 可选</li></ul></div><div class="t-sky"><b>流式回复</b><span>按顺序拼接增量。</span><ul><li>TextMessageStart</li><li>TextMessageContent</li><li>TextMessageEnd</li></ul></div><div class="t-mint"><b>让用户看到在调什么</b><span>参数也是分段传的。</span><ul><li>ToolCallStart、ToolCallArgs、ToolCallEnd</li><li>ToolCallResult 一次给出结果</li></ul></div><div class="t-sunshine"><b>前后端保持一致</b><span>快照加增量。</span><ul><li>StateSnapshot：整体替换</li><li>StateDelta：JSON Patch</li><li>MessagesSnapshot：消息历史</li></ul></div><div class="t-bubblegum"><b>分清谁在说话</b><span>并发子任务不会混成一团。</span><ul><li>SubagentStarted</li><li>SubagentFinished、SubagentError</li></ul></div><div class="t-coral"><b>标准事件不够用时</b><span>传自定义或外部事件。</span><ul><li>Custom：应用自己定义含义</li><li>Raw：原样透传外部事件</li></ul></div></div><p class="jrf-c">点标签看每组的代表事件。</p></div>
<!-- /figure -->

两个细节值得记。状态同步用“快照加增量”：`StateSnapshot` 给完整状态，前端整个替换；`StateDelta` 只给变化部分，格式是 JSON Patch（描述“改哪里、改成什么”的标准写法）。

还有一类是子智能体事件。改签助手同时派两个子任务去查航班和酒店时，事件会带上 `subagentRunId`，前端就能分开显示，不至于把两路输出搅成一锅粥。

需要人拍板时，`RunFinished` 的 `outcome` 可以是 `interrupt`。比如改签要补差价，运行暂停等你确认；客户端带着 `resume` 数组开一次新运行，接着往下走。

文档里也有还在变的部分。旧的 `THINKING_*` 事件已被 `REASONING_*` 取代；`MetaEvent` 等标着草案，定稿前可能改。官方页面没给出一个统一的协议版本号，做项目时锁好你用的 SDK 版本。

## A2UI 是什么，怎么用数据描述界面？

A2UI（Agent-to-User Interface）是开源的生成式界面框架，Apache 2.0 许可证。它的思路像点菜：智能体只能从你给的菜单里点，菜由你的厨房做。

这张“菜单”叫 catalog（组件目录），里面是你允许智能体使用的组件。智能体发 JSON 说“要一张卡片、两个选项、一个按钮”，渲染器用你框架里的原生组件画出来，全程不执行智能体给的代码。

下面是规范里创建界面（叫 surface）的一个示例消息：

```json
{
  "version": "1.0",
  "createSurface": {
    "surfaceId": "user_profile_card",
    "catalogId": "https://a2ui.org/specification/v1_0/catalogs/basic/catalog.json",
    "sendDataModel": true,
    "components": [
      {
        "id": "root",
        "component": "Column",
        "children": ["user_name"]
      },
      {
        "id": "user_name",
        "component": "Text",
        "text": {"@path": "/name"}
      }
    ],
    "dataModel": {
      "name": "John Doe"
    }
  }
}
```

组件是一张扁平列表，靠 `id` 互相引用；`@path` 表示这个值从数据里取。所以数据变了只发 `updateDataModel`，结构变了发 `updateComponents`，不用整页重画。

结构和数据分开还有个好处：界面可以渐进渲染。引用的组件或数据还没到，渲染器先放占位，后面到了再补上，用户不用对着白屏等。

什么时候轮到它出场？README 给的判断是：界面要按用户当下的需要动态拼、同一个智能体要服务多个平台，或者智能体是远端、第三方的。后一种情况下，用校验过的数据代替可执行代码，能帮你守住信任边界。

用户点按钮时，渲染器把 `action` 消息发回智能体。改签场景里，“选这班”就是一个 action。

## A2UI 现在是什么版本，成熟了吗？

官方规范页写明：当前规范是 v1.0，状态为 Current。README 列出了 React、Angular、Lit 渲染器，以及 Flutter 和 SwiftUI 的包。

成熟度要分开看：

- v1.0 和 0.9 系列相比改动不小，消息封装改了名，绑定写法加了 `@` 前缀，照旧教程写会对不上
- 有些包标着“尚未发布”，只能从源码用
- 决策模型支持标注为实验性
- 路线图上还有没做完的项目，比如 A2UI 跑在 MCP App 里时与宿主共享状态

新项目建议直接照 v1.0 规范写，并确认你选的渲染器支持哪个版本。仓库用 `specification/versions.json` 记录各版本状态。

A2UI 本身不规定传输方式，只要求消息按顺序可靠送达、边界清楚、能带元数据。

## AG-UI 和 MCP、A2A 是什么关系？

AG-UI 文档把这三个协议摆成互补关系：MCP 把智能体连到工具和上下文，A2A 把智能体连到别的智能体，AG-UI 把智能体通过应用连到用户。同一个智能体三个一起用很常见。

还是那个改签助手。它用 MCP 查航班数据库，用 A2A 问酒店那边的智能体能不能顺延入住，用 AG-UI 把进展一条条推到你手机上。需要你挑航班时，再送一份 A2UI 描述过来，屏幕上就出现几张可点的航班卡片。

分工清楚了，排查问题也容易。卡片没显示，先看事件有没有到前端；事件到了却画不出来，多半是组件目录或版本对不上。

## 三者怎么搭配，什么时候不用？

最常见的组合是 AG-UI 当管道、A2UI 当内容。A2UI 规范把 AG-UI 列为 Agent 和用户之间的标准传输绑定，同时也有 A2A 和 MCP 的扩展。

[MCP Apps](https://jracademy.ai/wiki/agent-protocols-guide/03-mcp-apps) 则是让 MCP 服务器返回一个可交互的 HTML 页面，在宿主控制的沙箱 iframe 里运行。

它适合复杂图表、3D 查看器这类现成网页应用。A2UI 界面也可以放进支持 MCP Apps 的宿主里。

按需求挑就行，不用三个一起上，先从眼前最痛的那个问题下手：

- 自己做前端、要看到实时过程：AG-UI
- 智能体要临场拼表单和卡片，还要贴合你的设计风格，或者对方是第三方、跨信任边界：A2UI
- 想让工具带着自己的界面，进别人的聊天产品：MCP Apps，先查目标宿主支不支持
- 界面固定就那几个：直接写死组件，让智能体只传数据

先猜再看，检查一下自己分清了没：

<!-- figure:quiz -->
<div class="jrf" role="group" aria-label="看需求选方案：先猜再点开"><p class="jrf-t">看需求选方案：先猜再点开 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>想让用户看到智能体正在调用哪个工具</summary><div>用 AG-UI 的工具调用事件。</div></details><details><summary>第三方智能体要在你的 App 里出一张表单，但不能跑它的代码</summary><div>用 A2UI，只开放你认可的组件目录。</div></details><details><summary>工具自带一个交互式 3D 地图网页</summary><div>适合 MCP Apps，前提是宿主支持。</div></details></div><p class="jrf-c">想一想线上需要传的是过程、界面描述还是网页。</p></div>
<!-- /figure -->

如果你的另一端是别的智能体而不是用户，那是 [A2A 协议](https://jracademy.ai/wiki/agent-protocols-guide/04-a2a-protocol) 的地盘。

## 常见误区

- **“A2UI 是 AG-UI 的新版本”**：两个独立项目，一个描述界面，一个传事件。
- **“A2UI 让模型写前端代码”**：它传的是经过 schema（数据格式约束）校验的数据，组件是你注册过的。
- **“传数据就绝对安全”**：按钮背后能做什么、付款要不要二次确认，仍然要你在后端把关。
- **“把模型思考过程全推给用户才透明”**：AG-UI 的推理事件支持只给摘要，原始内容可以加密传递。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-05-ag-ui-and-a2ui)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 先补界面嵌入这块：[MCP Apps 是什么](https://jracademy.ai/wiki/agent-protocols-guide/03-mcp-apps)
- 让网页功能被浏览器智能体直接调用：[WebMCP](https://jracademy.ai/wiki/agent-protocols-guide/06-webmcp)

马上能做的一步：把你聊天应用里“等待中”的那段时间列出来，看看哪些其实可以用一个步骤事件告诉用户。

## 资料来源

- AG-UI Overview：https://docs.ag-ui.com/introduction
- AG-UI Events：https://docs.ag-ui.com/concepts/events
- MCP, A2A, and AG-UI：https://docs.ag-ui.com/agentic-protocols
- A2UI 官网：https://a2ui.org/
- A2UI README：https://github.com/google/A2UI
- A2UI v1.0 Protocol：https://github.com/google/A2UI/blob/main/specification/v1_0/docs/a2ui_protocol.md
- MCP Apps：https://modelcontextprotocol.io/extensions/apps/overview

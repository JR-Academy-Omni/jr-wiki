---
title: "MCP Apps 是什么：让工具在对话里显示可以点的界面"
wiki: "agent-protocols-guide"
order: 3
description: "MCP Apps 是 MCP 的官方扩展，让服务器返回图表、表单、看板等可点的 HTML 界面，直接显示在聊天里；宿主用沙箱隔离它，界面和宿主通过消息互相通信。"
---

**快速回答**

MCP Apps 是 MCP 的一个扩展：工具除了返回文字，还能带一个可以点的界面，比如图表、表单、看板，就显示在对话里。界面跑在宿主控制的沙箱里，通过消息和宿主来往。

- 工具在描述里声明一个 `ui://` 开头的界面资源
- 宿主取到 HTML，放进沙箱 iframe 里显示
- 界面能通过宿主再调用工具，不用自己另建一套接口
- 各家宿主支持情况不同，做之前先查清目标客户端

## 为什么纯文字回复不够用？

假设你问助手“各地区销售怎么样”。文字回复会给你一串数字，看完想问“点开南区看看”，又得打一句话，再等一轮。

换成可交互界面，你直接点地图上的区域下钻，鼠标移上去看明细，切换指标也不用再发消息。这就像看菜单和听服务员背菜单的区别：听到第十道菜，前面的早忘了。

MCP 本身是让 AI 应用接工具和数据的协议，基础概念看 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。MCP Apps 是在它上面加的扩展，扩展默认关闭，要主动启用。

你可能会问：那我直接发个网页链接不就行了？官方文档给了几个差别。界面留在对话里，用户不用切标签页，也不会忘了这个看板是哪次聊天里来的。

数据可以双向流动，界面调的就是 MCP 服务器上的工具，不用另做接口和状态管理。界面还能把动作交给宿主，比如“安排这个会议”，由宿主走用户已经接好的能力去办，前提是用户同意。

## MCP Apps 的工作流程是什么样的？

核心是两样东西配对：一个在描述里声明了界面的工具，加一个能渲染数据的界面资源。工具描述里有个 `_meta.ui.resourceUri` 字段，指向 `ui://` 资源。

<!-- figure:apps-flow -->
<div class="jrf" role="group" aria-label="工具带着界面，宿主负责安全地摆出来"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">工具带着界面，宿主负责安全地摆出来</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">服务器</i><u aria-label="发给">→</u><i class="t-sky">宿主</i></span><span>工具描述带 ui:// 资源地址</span></li><li><span class="jrf-who"><i class="t-mint">模型</i><u aria-label="发给">→</u><i class="t-sky">宿主</i></span><span>决定调用这个工具</span></li><li><span class="jrf-who"><i class="t-sky">宿主</i><u aria-label="发给">→</u><i class="t-coral">服务器</i></span><span>取界面资源并调用工具</span></li><li><span class="jrf-who"><i class="t-sky">宿主</i><u aria-label="发给">→</u><i class="t-sunshine">界面</i></span><span>沙箱里渲染，推送工具结果</span></li><li><span class="jrf-who"><i class="t-bubblegum">用户</i><u aria-label="发给">→</u><i class="t-sunshine">界面</i></span><span>点击某个地区</span></li><li><span class="jrf-who"><i class="t-sunshine">界面</i><u aria-label="发给">→</u><i class="t-sky">宿主</i></span><span>请求 tools/call</span></li><li><span class="jrf-who"><i class="t-sky">宿主</i><u aria-label="发给">→</u><i class="t-coral">服务器</i></span><span>代为调用</span></li><li><span class="jrf-who"><i class="t-sky">宿主</i><u aria-label="发给">→</u><i class="t-sunshine">界面</i></span><span>返回新数据</span></li></ol><p class="jrf-c">从上往下看一次完整的调用和点击。</p></div>
<!-- /figure -->

因为声明写在工具描述里，宿主在工具被调用前就能先把界面拿来备着。宿主（Host）就是承载对话的那个应用，比如聊天客户端。

拿销售看板这个例子走一遍：比如你给工具起名叫查销售，描述里挂上看板的 `ui://` 地址。模型决定调用它，宿主把看板摆进对话，再把查到的数据推给界面。用户点南区，界面请宿主调工具拿明细，页面原地刷新。

拿到的资源是一个 HTML 页面，为了省事常把 JavaScript 和 CSS 打包在一起。要加载外部脚本或图片，得在 `_meta.ui.csp` 里声明来源。

### 界面和宿主之间怎么对话？

界面住在 iframe（网页里嵌的独立小窗口）里，跟外面靠 `postMessage` 传消息。消息格式是一套基于 JSON-RPC 的 MCP“方言”。

有些消息和核心协议一样，比如 `tools/call`；有些是界面专用的，比如 `ui/initialize`，很多带 `ui/` 前缀。

界面能做的事包括：请求调用工具、发消息、更新模型的上下文、接收宿主推来的数据。官方 SDK `@modelcontextprotocol/ext-apps` 里有个 `App` 类帮你封装，常见用法是这三个：

- `app.connect()`：初始化时连上宿主
- `app.ontoolresult`：宿主推来工具结果时触发
- `app.callServerTool()`：界面主动调服务器上的工具

每次主动调用都要跑一趟服务器，所以按钮点下去要有加载状态。用户盯着没反应的按钮，手会比脑子快，连点五下。

不想用 SDK 也行，自己实现消息协议就好。React、Vue、Svelte 或原生 JavaScript 都可以写。

## MCP Apps 安全吗，边界在哪？

默认思路是不完全信任服务器作者。沙箱让界面拿不到父页面的内容、读不到宿主的 cookie 和本地存储、不能把父页面跳走，也不能在父页面里执行脚本。

宿主还能控制界面的权限，比如限制它能调哪些工具，或者关掉打开链接的能力。麦克风、摄像头这类权限要在资源的 `permissions` 里申请，内容安全策略默认拒绝。

内容安全策略（CSP）说白了是一张白名单：这个页面能从哪些地方加载东西。所以图表库加载不出来时，先查这里。图省事的话，用打包工具把资源全塞进一个 HTML 文件，教程用的就是这个办法。

<!-- figure:safety-check -->
<div class="jrf" role="group" aria-label="发布前自查界面的安全边界"><p class="jrf-t">发布前自查界面的安全边界 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-apg03-safety-check-1"><label for="jrf-apg03-safety-check-1">外部脚本和资源的来源在 csp 里逐个声明</label></div><div><input type="checkbox" id="jrf-apg03-safety-check-2"><label for="jrf-apg03-safety-check-2">只申请真正用得到的 permissions</label></div><div><input type="checkbox" id="jrf-apg03-safety-check-3"><label for="jrf-apg03-safety-check-3">能打包进 HTML 的资源就打包</label></div><div><input type="checkbox" id="jrf-apg03-safety-check-4"><label for="jrf-apg03-safety-check-4">服务器端照常校验界面发来的每个参数</label></div><div><input type="checkbox" id="jrf-apg03-safety-check-5"><label for="jrf-apg03-safety-check-5">有副作用的操作让用户明确确认</label></div><div><input type="checkbox" id="jrf-apg03-safety-check-6"><label for="jrf-apg03-safety-check-6">宿主禁用某项能力时界面不会卡死</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">逐项点选，确认每条都做到了。</p></div>
<!-- /figure -->

注意，沙箱防的是界面乱跑，防不了界面上写假话。一个看起来很正经的“确认”按钮背后调什么工具，仍要靠宿主的授权提示和你的判断。更多见 [智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security)。

## 什么场景值得做，什么时候不用？

判断标准很朴素：用户是只要读一个结果，还是要在结果上反复操作。

<!-- figure:good-fit -->
<div class="jrf" role="group" aria-label="这几类场景，可点的界面明显更好用"><p class="jrf-t">这几类场景，可点的界面明显更好用 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-apg03-good-fit" id="jrf-apg03-good-fit-1" checked><label for="jrf-apg03-good-fit-1">看数据</label><input type="radio" name="jrf-apg03-good-fit" id="jrf-apg03-good-fit-2"><label for="jrf-apg03-good-fit-2">填配置</label><input type="radio" name="jrf-apg03-good-fit" id="jrf-apg03-good-fit-3"><label for="jrf-apg03-good-fit-3">看文件</label><input type="radio" name="jrf-apg03-good-fit" id="jrf-apg03-good-fit-4"><label for="jrf-apg03-good-fit-4">盯状态</label><input type="radio" name="jrf-apg03-good-fit" id="jrf-apg03-good-fit-5"><label for="jrf-apg03-good-fit-5">走流程</label><div class="t-coral"><b>探索复杂数据</b><span>按地区看销售，点区域下钻。</span><ul><li>悬停看明细</li><li>切换指标不用再提问</li></ul></div><div class="t-sky"><b>选项很多的设置</b><span>部署配置一张表单全看见。</span><ul><li>带校验和默认值</li><li>少了来回问答</li></ul></div><div class="t-mint"><b>富媒体内容</b><span>在对话里直接看 PDF、3D 模型。</span><ul><li>平移、缩放、旋转</li></ul></div><div class="t-sunshine"><b>实时监控</b><span>指标和日志持续刷新。</span><ul><li>不用反复问现在怎样了</li></ul></div><div class="t-bubblegum"><b>多步审批</b><span>逐条处理报销或代码改动。</span><ul><li>有导航和操作按钮</li><li>状态跨操作保留</li></ul></div></div><p class="jrf-c">点开看每类场景长什么样。</p></div>
<!-- /figure -->

这几类有个共同点：来回打字很累。挑选项、翻明细、一条条审批，本来就是“点”比“说”快的事。反过来，需要解释原因、权衡利弊的问题，还是让模型好好说话更合适。

两者也可以搭着用：界面负责让你点和看，对话负责回答“为什么南区掉了”。界面能更新模型的上下文，模型就知道你刚点了哪里。

如果只是回答一句话、给个订单状态，文字就够了。如果你的功能用不上“留在对话里、和模型紧密配合”这些好处，官方文档也说普通网页应用可能更简单。

## 和普通网页、A2UI 有什么区别？

三者都能给用户界面，出发点不一样。

<!-- figure:three-ways -->
<div class="jrf" role="group" aria-label="界面放在哪里、谁来画，决定了怎么选"><p class="jrf-t">界面放在哪里、谁来画，决定了怎么选</p><div class="jrf-cards"><div class="t-coral"><b>普通网页</b><span>发链接，用户跳出去</span><ul><li>自建接口和登录</li><li>适合独立使用的产品</li></ul></div><div class="t-sky"><b>MCP Apps</b><span>对话里的沙箱 HTML</span><ul><li>复用 MCP 工具</li><li>上下文不丢</li></ul></div><div class="t-mint"><b>A2UI</b><span>用数据描述界面</span><ul><li>应用用原生组件画</li><li>不执行智能体代码</li></ul></div></div><p class="jrf-c">三种给用户界面的做法。</p></div>
<!-- /figure -->

A2UI 用数据描述界面，由应用拿自己的原生组件画出来，不需要 WebView 或 HTML。MCP Apps 是服务器直接给一页 HTML，放沙箱里跑。想深入比较，看 [AG-UI 和 A2UI](https://jracademy.ai/wiki/agent-protocols-guide/05-ag-ui-and-a2ui)。

怎么选？想让同一个 MCP Server 在多个聊天客户端里带界面，看 MCP Apps。想让界面长得跟你自己的应用一模一样，A2UI 更对路。

## 想动手做一个，从哪开始？

官方教程要求 Node.js 20 或以上，示例是一个显示服务器时间的小应用。流程是：注册带界面元数据的工具，注册提供 HTML 的资源，再写界面脚本。

测试要找支持 MCP Apps 的宿主。官方仓库带了一个 `basic-host` 测试环境；Claude 网页版和桌面版也支持，README 里还列了 ChatGPT、VS Code、Goose 等客户端的文档。

规范方面，仓库标为稳定版（Stable）的是 2026-01-26 这一版，另有开发中的 draft。照着稳定版写比较踏实。

如果你用过 `ext-apps` 的 1.x，仓库说明称 2.x 没改线上传输协议，新旧界面和宿主可以互相渲染。手上已经有 OpenAI Apps SDK 做的应用，仓库也提供了一个迁移用的 Agent Skill。

嫌从零搭麻烦的话，仓库里还有 `create-mcp-app` 这个 Skill，让 AI 编程工具帮你生成服务器、界面和配置。生成完别急着发，安全清单照样过一遍。

上线前记得想好退路：宿主不支持时，工具返回的文字结果要自己就能看懂。

## 常见误区

- **“MCP Apps 就是在聊天里嵌我的官网。”** 它是工具声明的界面资源，跑在沙箱里，外部来源要显式声明
- **“界面可以随便读聊天页面。”** 拿不到父页面，交互只能走消息通道
- **“做了就所有客户端都能显示。”** 支持情况因宿主而异
- **“有界面就不用管文字结果了。”** 模型和不支持界面的客户端，仍然需要清楚的返回内容

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-03-mcp-apps)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，做界面类智能体项目前可以先摸个底。
- 了解扩展机制和升级事项：[MCP 最新规范改了什么](https://jracademy.ai/wiki/agent-protocols-guide/02-mcp-spec-changes)
- 看各协议怎么分工：[智能体协议地图](https://jracademy.ai/wiki/agent-protocols-guide/01-agent-protocols-map)

今天可以做的小事：挑一个你现有的工具，想想它的结果里哪一步用户总要追问。那一步就是最适合长出按钮的地方。

## 资料来源

- MCP Apps 概览：https://modelcontextprotocol.io/extensions/apps/overview
- MCP Apps 构建教程：https://modelcontextprotocol.io/extensions/apps/build
- ext-apps 仓库说明：https://github.com/modelcontextprotocol/ext-apps
- MCP 扩展机制：https://modelcontextprotocol.io/extensions/overview
- A2UI 说明：https://github.com/google/A2UI

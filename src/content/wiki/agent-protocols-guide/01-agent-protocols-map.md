---
title: "AI 智能体协议有哪些：MCP、A2A、AG-UI、WebMCP、AP2 各管哪一段"
wiki: "agent-protocols-guide"
order: 1
description: "按“谁跟谁说话”来分：MCP 接工具，A2A 接别的智能体，AG-UI 和 A2UI 接界面，WebMCP 接网页，AP2、x402、ACP、UCP 管购买和付款。多数项目先学 MCP 就够。"
---

**快速回答**

分清“谁在跟谁说话”就不乱了。智能体找工具用 MCP，找别的智能体用 A2A，跟界面打交道看 AG-UI 和 A2UI，操作网页看 WebMCP，买东西付钱看 AP2、x402、ACP、UCP。

- 协议就是双方约好的说话格式，省得每接一个对象都重写一套对接代码
- 这些协议大多是互补关系，一个系统里可以同时用好几个
- 成熟度差别很大，有的已经发到稳定版本，有的还在测试或提案阶段
- 大多数项目一开始只需要 MCP，其他的等需求冒出来再加

刷技术新闻刷到一堆缩写，脑子像打翻了字母汤？别慌，你不用全学。先搞清每个缩写站在哪个位置，用到时再翻细节。

## AI 智能体协议到底分哪几层？

智能体（Agent）说白了就是会自己决定下一步做什么、能动手调用东西的 AI 程序。它干活时要跟好几类对象打交道，每一类对象，就对应一组协议。

<!-- figure:layer-map -->
<div class="jrf" role="group" aria-label="看智能体在跟谁说话，就知道该看哪个协议"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">看智能体在跟谁说话，就知道该看哪个协议</p><ol class="jrf-layers"><li class="t-coral"><b>智能体 ↔ 工具</b><span>查数据库、调接口、读文件</span><em>MCP</em></li><li class="t-sky"><b>智能体 ↔ 智能体</b><span>发现对方、派任务、来回商量</span><em>A2A</em></li><li class="t-mint"><b>智能体 ↔ 界面</b><span>推送进度，生成可点的组件</span><em>AG-UI / A2UI</em></li><li class="t-sunshine"><b>智能体 ↔ 网页</b><span>网页声明自己能做什么</span><em>WebMCP</em></li><li class="t-bubblegum"><b>智能体 ↔ 付款</b><span>授权、收费、结账</span><em>AP2 / x402 / ACP / UCP</em></li></ol><p class="jrf-c">从上往下是智能体对外打交道的五类对象。</p></div>
<!-- /figure -->

生活里打个比方：MCP 像插座标准，让电器插上就能用；A2A 像同事之间派活的规矩；AG-UI 像前台，把后厨进度报给客人。

看一个新协议时，先问三个问题：它连的是哪两方？传的是什么？现在是稳定版本还是试用中？能答上来，这个协议在你脑子里就有位置了，不会再跟别的缩写搅在一起。

## MCP 和 A2A 有什么区别？

MCP（Model Context Protocol）把 AI 应用接到外部数据和工具上。它定义了三个角色：Host 是 AI 应用本身，Client 是应用里负责连接的部件，Server 是提供数据和功能的服务。想上手可以看 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。

A2A（Agent2Agent）管的是智能体之间的沟通，对方可以来自别的团队、别的公司、别的框架。它们能互相发现、商量、分派任务，还不用把内部逻辑亮给对方看。

A2A 官方文档有个好记的说法：MCP 是纵向的，让单个智能体本事更大；A2A 是横向的，让系统够得更远。

它们的官方文档用汽车修理铺讲过这事：修车的智能体通过 MCP 调诊断仪、查维修手册；要订零件时，再通过 A2A 跟供应商的智能体对话。扳手是工具，隔壁配件店的老板是同行，打交道的方式自然不一样。

判断方法也简单。对方是个输入输出很明确的功能，比如查天气、查数据库，就当工具接。对方会自己规划、会反问、要来回聊几轮，那它是同行，细节看 [A2A 这一章](https://jracademy.ai/wiki/agent-protocols-guide/04-a2a-protocol)。

## AG-UI、A2UI 和 WebMCP 管哪一段？

这三个名字最容易混，因为它们都跟“界面”沾边。

AG-UI 是基于事件的协议，连接智能体后端和面向用户的应用。智能体干活慢、过程长，它让前端能持续收到文字、状态和工具调用的进展，用户的操作也能传回给智能体。

A2UI 是一套生成界面的规范和框架。智能体用数据描述“我想要一个日期选择器”，应用拿自己的组件画出来，不执行智能体写的代码。

AG-UI 文档自己也说了，两者名字像、做的事很不一样，但能配合用。展开对比在 [AG-UI 和 A2UI](https://jracademy.ai/wiki/agent-protocols-guide/05-ag-ui-and-a2ui)。

另外，AG-UI 文档把它和 MCP、A2A 放在一起讲：一个接工具和上下文，一个接别的智能体，一个接用户，同一个智能体可以三个一起用。

WebMCP 方向又不同：网页主动告诉浏览器里的智能体“我有这些功能可以调”，智能体就不用靠猜按钮、模拟点击来办事。它目前是拟议中的 Web 标准，从 Chrome 149 起可以参加试用（origin trial），以后还可能改。

## 智能体付钱用 AP2、x402、ACP 还是 UCP？

钱这一段单独说，因为传统支付默认是真人在点“购买”。换成智能体下单，马上冒出三个问题：谁授权的、买的是不是本人想要的、出错了算谁的。

- **AP2**：用带密码学签名的授权凭证（mandate）证明用户同意了什么，可以作为 A2A 和 UCP 的扩展使用
- **x402**：借 HTTP 的 `402 Payment Required` 状态码，让客户端为 API 或内容付费，不用先注册账号，付款走加密货币一类方式
- **ACP**：这里指 Agentic Commerce Protocol，让买家、买家的智能体和商家完成一笔购买，由 OpenAI 和 Stripe 维护，目前是 beta
- **UCP**：覆盖找商品、购物车、结账到订单管理的电商通用协议，商家仍然是交易的记录商户（Merchant of Record）

它们不是严格的四选一，有的管授权，有的管收费，有的管整个购物流程。细讲在 [智能体付款](https://jracademy.ai/wiki/agent-protocols-guide/08-agent-payments)。

## 我现在要做一个功能，该先看哪个协议？

别从协议列表往下读，从你手上的需求往回找。点一下最像你的那一项。

<!-- figure:pick-one -->
<div class="jrf" role="group" aria-label="从你手上的需求出发找协议"><p class="jrf-t">从你手上的需求出发找协议 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-apg01-pick-one" id="jrf-apg01-pick-one-1" checked><label for="jrf-apg01-pick-one-1">接工具</label><input type="radio" name="jrf-apg01-pick-one" id="jrf-apg01-pick-one-2"><label for="jrf-apg01-pick-one-2">找帮手</label><input type="radio" name="jrf-apg01-pick-one" id="jrf-apg01-pick-one-3"><label for="jrf-apg01-pick-one-3">做界面</label><input type="radio" name="jrf-apg01-pick-one" id="jrf-apg01-pick-one-4"><label for="jrf-apg01-pick-one-4">开放网页</label><input type="radio" name="jrf-apg01-pick-one" id="jrf-apg01-pick-one-5"><label for="jrf-apg01-pick-one-5">要收钱</label><div class="t-coral"><b>让智能体查数据、调接口</b><span>先看 MCP。</span><ul><li>做一个 MCP Server 暴露功能</li><li>支持 MCP 的应用可以连上它</li></ul><em>大多数项目从这里开始就够了。</em></div><div class="t-sky"><b>跟别人家的智能体协作</b><span>看 A2A。</span><ul><li>对方会自己规划、会反问</li><li>跨团队或跨公司时更有价值</li></ul></div><div class="t-mint"><b>让用户看到过程、点得动</b><span>看 AG-UI 和 A2UI。</span><ul><li>传进度和状态：AG-UI</li><li>描述界面组件：A2UI</li></ul></div><div class="t-sunshine"><b>让浏览器智能体用好你的网站</b><span>看 WebMCP。</span><ul><li>用 JavaScript 或表单标注声明工具</li></ul><em>目前仍是提案和试用阶段。</em></div><div class="t-bubblegum"><b>让智能体能下单或付费</b><span>按场景看。</span><ul><li>授权凭证：AP2</li><li>按请求收费：x402</li><li>电商结账：ACP、UCP</li></ul></div></div><p class="jrf-c">点开最接近你需求的一项。</p></div>
<!-- /figure -->

如果好几项都像，按这个顺序来：先让智能体能干活（工具），再让用户看得舒服（界面），最后才考虑跨团队协作和付款。

## 订一张机票，这些协议怎么串起来？

假设你要做一个订机票助手，用户说一句“帮我订下个月去东京的机票，别太早起飞”。下面是一种可能的搭法。

<!-- figure:flight-flow -->
<div class="jrf" role="group" aria-label="订一张机票，不同的协议接力完成"><p class="jrf-t">订一张机票，不同的协议接力完成</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">用户</i><u aria-label="发给">→</u><i class="t-sky">订票助手</i></span><span>提需求，进度经 AG-UI 回传</span></li><li><span class="jrf-who"><i class="t-sky">订票助手</i><u aria-label="发给">→</u><i class="t-mint">日历工具</i></span><span>MCP：查空档</span></li><li><span class="jrf-who"><i class="t-sky">订票助手</i><u aria-label="发给">→</u><i class="t-sunshine">航司智能体</i></span><span>A2A：派查票任务</span></li><li><span class="jrf-who"><i class="t-sunshine">航司智能体</i><u aria-label="发给">→</u><i class="t-sky">订票助手</i></span><span>A2A：返回候选航班</span></li><li><span class="jrf-who"><i class="t-sky">订票助手</i><u aria-label="发给">→</u><i class="t-coral">用户</i></span><span>A2UI：航班卡片</span></li><li><span class="jrf-who"><i class="t-coral">用户</i><u aria-label="发给">→</u><i class="t-sky">订票助手</i></span><span>确认并授权（如 AP2）</span></li><li><span class="jrf-who"><i class="t-sky">订票助手</i><u aria-label="发给">→</u><i class="t-bubblegum">航司商家</i></span><span>UCP 或 ACP：结账</span></li></ol><p class="jrf-c">一种可能的搭法，箭头上标的是用到的协议。</p></div>
<!-- /figure -->

1. 用户在你的聊天界面提需求，AG-UI 把“正在查航班”这类进度实时推给前端
2. 助手通过 MCP 查用户日历和公司的差旅规定
3. 航司那边有自己的订票智能体，助手用 A2A 把任务派过去
4. 候选航班用 A2UI 画成可点选的卡片，比一大段文字好挑
5. 用户确认后，结账走 UCP 或 ACP 这类商务协议，授权凭证可以用 AP2

中间如果要调一个按次收费的航班数据接口，x402 可以派上用场。如果航司只有网站、没有智能体，而网页支持 WebMCP，浏览器里的智能体可以直接调它的查询功能。

注意，真做第一版时，只做第 2 步加一个普通聊天框就能跑起来。剩下的是长大以后的事。

想清楚每一步的失败情况也很重要。比如航班信息过期了怎么办，用户没点确认时谁能拦住下单。协议帮你把话传到，业务规则还得你自己写。

### 什么时候不需要这些协议？

协议解决的是“两边不是一家人”的对接问题。如果函数和智能体都写在同一个程序里，只有你自己用，直接写函数调用往往更省事。

A2A 也一样。一个智能体配几个工具能搞定的事，不必硬拆成一群智能体互相开会。开会这件事，人类已经够痛了。

付款协议更要克制：还没有真实交易场景，就先让用户跳到原来的结账页自己付。

接第三方的东西时记得防一手。MCP 规范明确提醒，工具相当于任意代码执行，非可信服务器给的工具描述不能直接相信。可以配合 [智能体安全风险](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map) 一起看。

## 常见误区

- **“A2A 会取代 MCP。”** A2A 官方文档的说法是两者互补：智能体之间用 A2A，各自内部用 MCP 接工具
- **“AG-UI 和 A2UI 是同一个东西的两个版本。”** 一个管应用和智能体怎么连，一个管界面长什么样
- **“装了 MCP 就安全了。”** MCP 规范写明协议层面没法强制执行安全原则，授权确认和权限控制要实现的人自己做
- **“出了协议就代表可以放心上生产。”** 先看状态：beta、试用、提案，都意味着接口可能变

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-01-agent-protocols-map)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，看看自己离做智能体项目还差哪块。
- 接着看 [MCP 最新规范改了什么](https://jracademy.ai/wiki/agent-protocols-guide/02-mcp-spec-changes)
- 想让工具在对话里长出按钮和图表，看 [MCP Apps](https://jracademy.ai/wiki/agent-protocols-guide/03-mcp-apps)

今天就能做的一件小事：拿你手上的项目，写下它要跟谁说话。多半只有“工具”这一项，那就从 MCP 开始。

## 资料来源

- MCP 规范：https://modelcontextprotocol.io/specification/latest
- A2A 与 MCP 对比：https://a2a-protocol.org/latest/topics/a2a-and-mcp/
- A2A 介绍：https://a2a-protocol.org/latest/topics/what-is-a2a/
- AG-UI 概览：https://docs.ag-ui.com/introduction
- AG-UI 协议关系：https://docs.ag-ui.com/agentic-protocols
- A2UI 说明：https://github.com/google/A2UI
- Chrome WebMCP 文档：https://developer.chrome.com/docs/ai/webmcp
- AP2 官网：https://ap2-protocol.org/
- x402 文档：https://docs.x402.org/introduction
- Agentic Commerce Protocol：https://github.com/agentic-commerce-protocol/agentic-commerce-protocol
- Universal Commerce Protocol：https://ucp.dev/

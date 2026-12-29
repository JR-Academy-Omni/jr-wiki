---
title: "MCP 最新规范改了什么：无状态、扩展机制和升级前要查的事"
wiki: "agent-protocols-guide"
order: 2
description: "2026-07-28 版 MCP 规范去掉了握手和协议级会话，每个请求自带版本与能力；扩展成为正式机制，Tasks 移出核心，授权更严，部分老功能进入弃用期，升级前要逐项检查。"
---

**快速回答**

MCP 2026-07-28 版最大的变化是协议变“无状态”了：握手和会话 ID 都没了，每个请求自己带齐信息。扩展成了正式机制，授权校验更严，几个老功能进入弃用期。

- `initialize` 握手和 `Mcp-Session-Id` 头被移除
- 新增 `server/discover`，服务器必须实现
- 服务器向客户端要东西，改成“返回缺什么，客户端带着答案重试”
- Tasks 从核心协议搬到官方扩展
- Roots、Sampling、Logging 弃用但窗口期内照常可用

MCP 是让 AI 应用接外部工具和数据的开放协议，还不熟的话先看 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。下面的“变化”都是相对上一版 2025-11-25 说的。

## MCP 变成“无状态”是什么意思？

以前像去熟人开的店：先打招呼登记（握手），拿个号（会话 ID），之后店员凭号认你。现在像寄快递，每个包裹上都写全了寄件信息，哪个分拣员拿到都能处理。

具体来说，每个请求要在 `_meta`（消息里放协议附加信息的字段）里带上协议版本和客户端能力，客户端身份也建议带上。版本对不上，会返回 `UnsupportedProtocolVersionError`。

<!-- figure:before-after -->
<div class="jrf" role="group" aria-label="最大的变化：请求不再依赖会话"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">最大的变化：请求不再依赖会话</p><div class="jrf-cards"><div class="t-coral"><b>上一版</b><span>先握手，再干活</span><ul><li>initialize 握手</li><li>用 Mcp-Session-Id 认会话</li><li>服务器可主动发请求</li></ul></div><div class="t-sky"><b>新版</b><span>每个请求自带信息</span><ul><li>版本和能力写在 _meta</li><li>可选用 server/discover 先问</li><li>缺信息就返回 input_required</li></ul></div></div><p class="jrf-c">左边是 2025-11-25 版的做法，右边是 2026-07-28 版。</p></div>
<!-- /figure -->

实际好处在部署上：请求可以落到任意一台服务器实例，前面放个普通的轮询负载均衡就行，不用靠共享存储记住谁是谁。

规范首页现在把基础协议概括成三条：JSON-RPC 消息格式、无状态且自带信息的请求、逐请求的能力协商。记住这三条，下面大部分改动都能推出来为什么。

官方博客给的请求长这样（节选）：

```
POST /mcp HTTP/1.1
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: search
{"jsonrpc":"2.0","id":1,"method":"tools/call",
 "params":{"name":"search","arguments":{"q":"otters"},
 "_meta":{"io.modelcontextprotocol/clientInfo":{"name":"my-app","version":"1.0"}}}}
```

注意，这个例子的 `_meta` 只写了客户端身份。按 changelog，协议版本和客户端能力这两个字段每个请求也要带，写代码以规范为准。

## 没有会话了，跨调用的状态放哪？

协议无状态，不等于你的应用不能有状态。做法是：工具生成一个显式的句柄（handle，可以理解成取件码），模型下次调用时当普通参数传回来。

比如你维护一个购物类的 MCP Server，原来把购物车挂在会话 ID 上。现在改成 `create_basket` 返回一个 `basket_id`，`add_item` 把它作为参数收下。

官方博客认为这比藏在传输层的会话状态好用，因为模型看得见这个句柄，能在不同工具之间传递。

上面这几个函数名和参数名是为了讲解起的，不是规范规定的。句柄会经过模型和客户端，服务器收到后要自己校验：这个调用者有没有权限碰这个购物车。

## 服务器想反问用户，现在怎么办？

工具执行到一半缺参数，或者需要用户点个确认，以前服务器可以主动给客户端发请求，这需要一条一直开着的流。

新做法叫 MRTR（Multi Round-Trip Requests，多次往返请求）。服务器返回 `resultType: "input_required"`，列出需要什么；客户端拿到答案后，带着 `inputResponses` 把原请求重发一次。

<!-- figure:mrtr -->
<div class="jrf" role="group" aria-label="服务器缺信息时，让客户端带着答案重试"><p class="jrf-t">服务器缺信息时，让客户端带着答案重试</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">客户端</i><u aria-label="发给">→</u><i class="t-sky">服务器</i></span><span>tools/call</span></li><li><span class="jrf-who"><i class="t-sky">服务器</i><u aria-label="发给">→</u><i class="t-coral">客户端</i></span><span>input_required，附 inputRequests</span></li><li><span class="jrf-who"><i class="t-coral">客户端</i><u aria-label="发给">→</u><i class="t-mint">用户</i></span><span>请确认或补充信息</span></li><li><span class="jrf-who"><i class="t-mint">用户</i><u aria-label="发给">→</u><i class="t-coral">客户端</i></span><span>给出答案</span></li><li><span class="jrf-who"><i class="t-coral">客户端</i><u aria-label="发给">→</u><i class="t-sky">服务器</i></span><span>重试原请求，带 inputResponses</span></li><li><span class="jrf-who"><i class="t-sky">服务器</i><u aria-label="发给">→</u><i class="t-coral">客户端</i></span><span>complete，返回结果</span></li></ol><p class="jrf-c">从上往下看：一次工具调用分两趟完成。</p></div>
<!-- /figure -->

连带着有个硬变化：所有结果现在都必须带 `resultType` 字段。普通结果是 `complete`。老服务器没给这个字段时，客户端要当作 `complete` 处理。

## 扩展机制和 Tasks 有什么变化？

扩展（extension）是核心协议之外的可选功能包。客户端和服务器各自声明支持哪些，双方都支持才启用。扩展默认关闭，SDK 也可以选择不实现。

客户端在每个请求的能力里声明，服务器在 `server/discover` 的返回里声明。扩展有 Experimental、Beta、Stable 三个阶段，也可能被并入核心规范。想看界面类扩展，读 [MCP Apps](https://jracademy.ai/wiki/agent-protocols-guide/03-mcp-apps)。

Tasks 是变化最大的一个，用来处理耗时很久的操作。它从核心里的实验功能搬到了 `io.modelcontextprotocol/tasks` 扩展，改动有这些：

- 阻塞等待的 `tasks/result` 换成用 `tasks/get` 轮询
- 新增 `tasks/update`，让客户端中途补充输入
- 删掉了 `tasks/list`
- 客户端声明支持后，由服务器决定某个请求要不要返回任务句柄

## 传输、缓存和授权还改了哪些？

传输层的几条最容易让老代码出问题：

- Streamable HTTP 的 POST 请求必须带 `Mcp-Method` 和 `Mcp-Name` 头，网关可以直接按头做路由和限流
- HTTP GET 端点和 `resources/subscribe` 换成 `subscriptions/listen` 长连接流
- SSE 断点续传没了，`Last-Event-ID` 不再支持，流断了就用新的请求 ID 重发
- 客户端关掉响应流就等于取消请求
- `ping`、`logging/setLevel` 被移除

缓存方面，`tools/list`、`resources/read` 等结果要带 `ttlMs` 和 `cacheScope`，告诉客户端能缓存多久、能不能被中间层共享。工具列表也建议按固定顺序返回，有利于提示词缓存命中。

授权方面，客户端收到 `iss`（发授权码的是谁）时必须先校验，再去换令牌。客户端凭证和签发它的授权服务器绑定，换了授权服务器要重新注册。

动态客户端注册（DCR）进入弃用，改推 Client ID Metadata Documents，旧方式为了兼容还能用。整套登录授权的思路见 [智能体身份与授权](https://jracademy.ai/wiki/agent-protocols-guide/07-agent-identity-authorization)。

别被吓到：授权在 MCP 里本来就是可选的。基于 HTTP 的实现建议照授权规范做；本地 stdio 方式则是从运行环境里取凭证，不走这套流程。

HTTP 状态码也有了明确要求：调用了服务器没实现的方法，返回 `404`；请求缺少必需的 `_meta` 字段，返回 `400`。排错时先看这两个，能省不少抓头发的时间。

另外，“资源找不到”的错误码从 `-32002` 改成了 `-32602`。你的客户端如果按旧数字判断，记得改。

## 升级前要查哪些事？怎么兼容旧客户端？

发布当天，官方博客称 TypeScript、Python、Go、C# 四个一级 SDK 已支持新版，Rust SDK 是 beta 支持。先升 SDK，再对着清单过代码。

同一份改动，写服务器和写客户端的人要忙的地方不一样：

| 改动 | 写服务器的人 | 写客户端的人 |
|---|---|---|
| 无状态 | 状态改用句柄 | 每个请求带版本和能力 |
| 发现接口 | 必须实现 `server/discover` | 按需先调用 |
| MRTR | 缺信息时返回清单 | 收集答案后重试 |
| 缓存字段 | 给出 `ttlMs` 等 | 按提示缓存 |
| 授权 | 校验令牌是发给自己的 | 校验 `iss` |

表里“校验令牌受众”是现行授权规范的要求，不一定是这一版新加的，升级时顺手复查很划算。

<!-- figure:upgrade-check -->
<div class="jrf" role="group" aria-label="升级前把这几项过一遍"><p class="jrf-t">升级前把这几项过一遍 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-apg02-upgrade-check-1"><label for="jrf-apg02-upgrade-check-1">代码里有没有依赖 Mcp-Session-Id 或会话状态</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-2"><label for="jrf-apg02-upgrade-check-2">服务器是否实现了 server/discover</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-3"><label for="jrf-apg02-upgrade-check-3">结果是否都带 resultType</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-4"><label for="jrf-apg02-upgrade-check-4">HTTP 请求是否带 Mcp-Method 和 Mcp-Name</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-5"><label for="jrf-apg02-upgrade-check-5">是否还靠 Last-Event-ID 续传或靠 GET 端点收通知</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-6"><label for="jrf-apg02-upgrade-check-6">列表和读取结果是否带 ttlMs 和 cacheScope</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-7"><label for="jrf-apg02-upgrade-check-7">客户端是否校验 iss，并按签发方保存凭证</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-8"><label for="jrf-apg02-upgrade-check-8">是否用了旧错误码 -32002</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-9"><label for="jrf-apg02-upgrade-check-9">是否在新代码里用 Roots、Sampling、Logging</label></div><div><input type="checkbox" id="jrf-apg02-upgrade-check-10"><label for="jrf-apg02-upgrade-check-10">用了 Tasks 的话，是否改成扩展版的接口</label></div><p class="jrf-count" data-total="10"><span>已勾选</span></p></div><p class="jrf-c">逐项点选，没打勾的就是待办。</p></div>
<!-- /figure -->

兼容旧版本时，规范要求互通两个时代的实现先识别对方是哪一代，再回退。在 stdio 上，`server/discover` 可以当探测手段；各传输方式的具体判断步骤，看规范的 Versioning 页面。

弃用的功能不会马上消失。规范定的弃用窗口最短十二个月，Roots、Sampling、Logging 在窗口内功能完整，但新写的代码别再用。

替代办法：目录和文件用工具参数或资源 URI 传；需要模型就直接调模型厂商的接口；日志写到 stderr 或用 OpenTelemetry。老的 HTTP+SSE 传输请迁到 Streamable HTTP。

## 常见误区

- **“无状态就是不能记东西。”** 状态可以有，只是要用句柄显式传递
- **“弃用等于已经删了。”** 弃用是进入倒计时，窗口期内还能用
- **“升级 SDK 就完事了。”** 依赖会话 ID 的逻辑要自己改，官方也承认这部分有迁移成本
- **“Tasks 是所有客户端都支持的。”** 它是扩展，各家宿主支持情况不同，没声明支持的客户端不能给它返回任务

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-02-mcp-spec-changes)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，顺手检查协议和工程基础扎不扎实。
- 回头看全局：[智能体协议地图](https://jracademy.ai/wiki/agent-protocols-guide/01-agent-protocols-map)
- 继续看扩展里最直观的一个：[MCP Apps](https://jracademy.ai/wiki/agent-protocols-guide/03-mcp-apps)

现在就可以做一步：在代码里搜 `Mcp-Session-Id` 和 `initialize`。搜到几处，你的改造工作量大概就心里有数了。

## 资料来源

- 规范变更记录：https://modelcontextprotocol.io/specification/2026-07-28/changelog
- 官方发布博客：https://blog.modelcontextprotocol.io/posts/2026-07-28/
- 传输层说明：https://modelcontextprotocol.io/specification/2026-07-28/basic/transports
- 扩展机制：https://modelcontextprotocol.io/extensions/overview
- Tasks 扩展：https://modelcontextprotocol.io/extensions/tasks/overview
- 授权规范：https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
- MCP 规范首页：https://modelcontextprotocol.io/specification/latest

---
title: "WebMCP 是什么：网页把自己的功能直接交给浏览器里的智能体"
wiki: "agent-protocols-guide"
order: 6
description: "WebMCP 是一项提议中的 Web 标准：网页用脚本或表单标注把功能登记成工具，浏览器里的智能体直接调用，不用靠看图猜按钮。目前还在试验阶段，接口可能变。"
---

**快速回答**

WebMCP 让网页把“搜索”“下单”“添加待办”这类功能登记成结构化工具，浏览器里的智能体直接调用，页面照常更新给用户看。它还是提议中的标准，Chrome 提供本地开关和试用（origin trial），别当成所有浏览器都能用的功能。

- 工具是写在网页里的 JavaScript 函数，带名字、说明和输入输出格式
- 它复用页面已有的登录状态和前端代码
- 它补充后端 MCP 服务器，不是替代
- 支付、删除这类动作要标明后果，并自己做确认和校验

## WebMCP 是什么，解决什么问题？

现在的浏览器智能体想帮你操作网页，常见办法是看截图、读页面结构，再模拟点击和打字。这就像让人蒙着说明书操作一台陌生的洗衣机：大多能蒙对，偶尔把羊毛衫煮了。

WebMCP 换了个思路：网站自己把说明书递过去。页面告诉智能体“我有这些功能，参数这么填”，智能体照着调用，步骤少，误解的空间也小。

贯穿本章的例子很简单：假设你做了一个待办清单网站，用户对浏览器里的助手说“帮我记一下明天买菜”。没有 WebMCP，助手得找输入框、打字、找按钮；有了它，直接调用 `addTodo`。

它也不排斥老办法。页面没提供对应工具时，智能体仍可以退回通用的浏览器自动化。

## WebMCP 和后端 MCP 服务器有什么区别？

两者共享一套词汇：工具、schema（参数格式约定）、参数。区别在工具住在哪，也就是代码在哪台机器上跑、能看到哪些东西。[MCP 服务器](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide) 跑在后端，WebMCP 的工具跑在你打开的这张网页里。

<!-- figure:backend-vs-web -->
<div class="jrf" role="group" aria-label="后端 MCP 在服务器上干活，WebMCP 在打开的页面里干活"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">后端 MCP 在服务器上干活，WebMCP 在打开的页面里干活</p><div class="jrf-cards"><div class="t-coral"><b>后端 MCP</b><span>智能体直接连服务</span><ul><li>不经过网页界面</li><li>状态和凭据要在服务端处理</li></ul></div><div class="t-sky"><b>WebMCP</b><span>智能体调页面里的函数</span><ul><li>复用前端代码和当前状态</li><li>用户看得见页面变化</li></ul></div></div><p class="jrf-c">两者互补，按任务需不需要页面来选。</p></div>
<!-- /figure -->

为什么不把 MCP 整个搬进浏览器？项目说明给的理由是：MCP 主要为服务端进程通信设计，缺少来源（origin）、浏览器权限、DOM 集成和标签页生命周期这些网页概念。

所以怎么选很直接。用户不打开网页也要能办的事，做后端 MCP；需要用户看着页面、和智能体一起操作的事，才轮到 WebMCP。

## 命令式 API 怎么写？

命令式就是用 JavaScript 登记工具。在 Chrome 试用版里，入口是 `document.modelContext.registerTool()`。下面是 Chrome 文档里的待办清单写法：

```javascript
const addTodoTool = {
  name: "addTodo",
  description: "Add a new item to the to-do list",
  inputSchema: {
    type: "object",
    properties: { text: { type: "string" } },
  },
  execute: async ({ text }) => {
    // You should handle the persistence logic here (omitted for demo)
    return `Added to-do: ${text}`;
  },
  annotations: {
    readOnlyHint: false,
    untrustedContentHint: true
  },
};
const controller = new AbortController();
await document.modelContext.registerTool(addTodoTool, { signal: controller.signal });

// Unregister the tool later...
controller.abort();
```

`execute` 里换成你原本给按钮用的保存逻辑就行。最后那句 `controller.abort()` 是撤销工具用的，页面切到别的视图时调用，登记完别顺手就执行了。

有个坑要提前知道：规范草稿和项目说明里已经改用 `window.toolManager.registerTool()`，字段结构也不一样，两边还没对齐。以后 Chrome 可能跟着改名，所以把登记代码集中放在一个文件里，到时只改一处，不用满项目翻。

如果应用要先拉配置、再异步登记工具，从 Chrome 160 起可以调用 `document.modelContext.waitForToolsUntil()` 并传一个 Promise，让智能体等登记完再读工具列表。最多等 10 秒，卡住的 Promise 不会让它一直干等。

另外，`execute` 的第二个参数带一个 `signal`，用户或智能体取消时会触发。把它传给 `fetch()` 这类耗时操作，取消才能真的停下来。改完数据记得同步刷新页面，让用户和智能体看到同一个状态。

## 声明式写法是什么？

声明式面向普通的 HTML 表单：加几个属性，表单就变成工具，字段就是参数。下面这段节选自 Chrome 文档的客服表单：

```html
<form toolname="supportRequestTool"
  tooldescription="Submit a request for support."
  action="/submit">

  <label for="firstName">First Name</label>
  <input type=text name=firstName>

  <select name="select" required
    toolparamdescription="Determines what team this request is routed to.">
    <option value="Customer happiness team">Return my purchase.</option>
    <option value="Distribution team">Check where my package is.</option>
  </select>

  <button type=submit>Submit</button>
</form>
```

`toolname` 和 `tooldescription` 说明工具叫什么、干什么，去掉任意一个，工具就撤销了。`toolparamdescription` 用来解释单个字段；不写的话，浏览器会用关联的 `label` 文字。

智能体调用时，浏览器聚焦表单、填好字段，用户看得见。这段没加 `toolautosubmit`，所以要用户自己点提交。加上它，模型调用时会直接提交并跳转，下单付款这类表单要想清楚再加。

不管哪种写法，一次调用大致这样走：

<!-- figure:call-flow -->
<div class="jrf" role="group" aria-label="动作由网站自己的代码执行，界面同步更新"><p class="jrf-t">动作由网站自己的代码执行，界面同步更新</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">网页</i><u aria-label="发给">→</u><i class="t-sky">浏览器</i></span><span>登记 addTodo 工具</span></li><li><span class="jrf-who"><i class="t-mint">用户</i><u aria-label="发给">→</u><i class="t-sunshine">智能体</i></span><span>记一下明天买菜</span></li><li><span class="jrf-who"><i class="t-sunshine">智能体</i><u aria-label="发给">→</u><i class="t-coral">网页</i></span><span>调用 addTodo</span></li><li><span class="jrf-who"><i class="t-coral">网页</i><u aria-label="发给">→</u><i class="t-bubblegum">后端</i></span><span>按需调用接口</span></li><li><span class="jrf-who"><i class="t-bubblegum">后端</i><u aria-label="发给">→</u><i class="t-coral">网页</i></span><span>返回结果</span></li><li><span class="jrf-who"><i class="t-coral">网页</i><u aria-label="发给">→</u><i class="t-mint">用户</i></span><span>列表里出现新待办</span></li><li><span class="jrf-who"><i class="t-coral">网页</i><u aria-label="发给">→</u><i class="t-sunshine">智能体</i></span><span>返回工具结果</span></li></ol><p class="jrf-c">以待办清单为例。</p></div>
<!-- /figure -->

## 现在哪些浏览器支持 WebMCP？

按官方资料，时间线是这样：

- 2026-02-10：Chrome 发文开放早期预览
- Chrome 149 起：可以参加 origin trial（让网站在真实用户环境里试用实验功能的报名机制）
- 本地开发：打开 `chrome://flags/#enable-webmcp-testing`，启用后重启

Chrome 文档明说它仍在讨论中，以后可能改。其他浏览器的支持情况，我们查到的这些资料里没提到。所以要按“渐进增强”来做：没有这个接口时，网站照常能用。

还有几个已知限制：智能体得先打开网站才知道有哪些工具；主要为有人在场的浏览器场景设计；界面很复杂的网站可能要先重构状态管理。

跨源 iframe 默认不能登记工具，父页面要用 `tools` 权限策略放行，写法是给 iframe 加 `allow="tools"`。规范草稿和项目说明里这个策略叫 `tool-composition`，名字同样没对齐，嵌第三方页面前务必实测。

## WebMCP 安全吗，怎么做用户确认？

网页登记工具，等于给智能体开了一批“快捷按钮”。先用 Chrome 文档里的提示字段，给每个工具标清楚后果：

<!-- figure:hints -->
<div class="jrf" role="group" aria-label="用提示字段告诉智能体：会不会改东西、后果多大、内容可不可信"><p class="jrf-t">用提示字段告诉智能体：会不会改东西、后果多大、内容可不可信 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-apg06-hints" id="jrf-apg06-hints-1" checked><label for="jrf-apg06-hints-1">只读</label><input type="radio" name="jrf-apg06-hints" id="jrf-apg06-hints-2"><label for="jrf-apg06-hints-2">高后果</label><input type="radio" name="jrf-apg06-hints" id="jrf-apg06-hints-3"><label for="jrf-apg06-hints-3">不可信</label><div class="t-coral"><b>readOnlyHint</b><span>只读信息，不改应用状态。</span><ul><li>例如搜商品、查订单状态</li><li>帮智能体判断能否放心调用</li></ul></div><div class="t-sky"><b>consequentialHint</b><span>重大、现实影响或不可撤销的动作。</span><ul><li>例如订票、转账、删数据</li><li>智能体或浏览器可据此要求确认</li></ul></div><div class="t-mint"><b>untrustedContentHint</b><span>返回内容含不可信数据。</span><ul><li>例如用户评论、外部网页数据</li><li>帮助防间接提示注入</li></ul></div></div><p class="jrf-c">Chrome 文档里的 annotations 布尔字段，默认都是 false。</p></div>
<!-- /figure -->

标注只是提示，不是锁。规范也提醒，网站本身可能不可信或被攻陷，智能体不能只靠网站自报的说明来判断安全。

网站这边要守住几条：

- `execute` 里重新校验输入、登录身份和权限，别指望 schema 帮你挡
- 付款、删除、发送这类操作，走页面上用户看得见的确认步骤
- 工具返回里含用户评论等外部内容时，设 `untrustedContentHint`
- 工具说明简短老实；Chrome 建议每个说明控制在 500 个字符内
- 要用 `exposedTo` 开放给别的来源时，只填你信得过的

设了 `consequentialHint: true`，智能体或浏览器就可以在执行前向用户要确认。注意是“可以”，不是一定会。

所以高风险确认别只押在智能体身上，自己的页面和后端要兜底。权限怎么收紧，可看 [智能体身份与授权](https://jracademy.ai/wiki/agent-protocols-guide/07-agent-identity-authorization)。

## 什么网站值得先试？

Chrome 举的场景有客服工单、电商挑选和结账、复杂的旅行预订。共同点是步骤多、字段容易填错、用户又想看着过程。

对照一下你的网站：

<!-- figure:should-try -->
<div class="jrf" role="group" aria-label="勾得越多，越值得做个小试验"><p class="jrf-t">勾得越多，越值得做个小试验 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-apg06-should-try-1"><label for="jrf-apg06-should-try-1">有步骤多、容易填错的表单或流程</label></div><div><input type="checkbox" id="jrf-apg06-should-try-2"><label for="jrf-apg06-should-try-2">用户需要看着页面确认结果</label></div><div><input type="checkbox" id="jrf-apg06-should-try-3"><label for="jrf-apg06-should-try-3">功能已经有现成的前端函数可以复用</label></div><div><input type="checkbox" id="jrf-apg06-should-try-4"><label for="jrf-apg06-should-try-4">没有 WebMCP 时网站照常可用</label></div><div><input type="checkbox" id="jrf-apg06-should-try-5"><label for="jrf-apg06-should-try-5">能说清每个操作的后果，并在后端校验</label></div><div><input type="checkbox" id="jrf-apg06-should-try-6"><label for="jrf-apg06-should-try-6">有人负责跟进接口变化</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">根据官方场景和限制整理的自查项。</p></div>
<!-- /figure -->

工具别贪多。每个工具的名字、说明和参数都占模型上下文，几十上百个会让智能体明显变笨或直接丢掉一些。一个工具只做一件事。

还没到上 WebMCP 的时候也没关系。用语义化 HTML、给输入框配好 `label`、布局别乱跳，这些今天就能让智能体和真人都更好用。

## 常见误区

- **“上了 WebMCP 就不用后端接口”**：它是前端入口，业务校验和数据仍在后端。
- **“现在所有智能体都能调用”**：目前是 Chrome 的试验能力，先确认用户环境。
- **“设了 `consequentialHint` 就一定会弹确认”**：它是提示信号，怎么处理由智能体或浏览器决定。
- **“表单加上 `toolname` 就会自动提交”**：没有 `toolautosubmit` 时，要用户自己点。
- **“搜索引擎或智能体不打开页面也能发现工具”**：要访问网站才知道。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-06-webmcp)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 把整站的结构和表单也理顺：[网站怎么给 AI 智能体用](https://jracademy.ai/wiki/agent-protocols-guide/09-agent-ready-website)
- 回头分清各协议的位置：[智能体协议地图](https://jracademy.ai/wiki/agent-protocols-guide/01-agent-protocols-map)

第一次试不用追求完整，跑通一个工具、看清它怎么被调用，就已经值回票价。

今天就能动手：挑网站上一个只读功能，比如搜索，打开本地开关，把它登记成第一个工具。

## 资料来源

- WebMCP 规范草稿：https://webmachinelearning.github.io/webmcp/
- WebMCP README：https://github.com/webmachinelearning/webmcp
- Chrome WebMCP 文档：https://developer.chrome.com/docs/ai/webmcp
- Chrome Imperative API：https://developer.chrome.com/docs/ai/webmcp/imperative-api
- Chrome Declarative API：https://developer.chrome.com/docs/ai/webmcp/declarative-api
- Chrome WebMCP 安全指南：https://developer.chrome.com/docs/ai/webmcp/secure-tools
- Chrome 早期预览公告：https://developer.chrome.com/blog/webmcp-epp
- web.dev 面向智能体的网站体验：https://web.dev/articles/ai-agent-site-ux

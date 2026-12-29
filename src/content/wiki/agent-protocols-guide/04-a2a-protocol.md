---
title: "A2A 协议是什么：两个智能体怎么互相派活"
wiki: "agent-protocols-guide"
order: 4
description: "A2A 是智能体之间互相通信的开放协议。对方用 Agent Card 介绍自己，你发消息派活，用任务状态跟进度，最后取回成果。这章讲清流程、鉴权和适用边界。"
---

**快速回答**

A2A（Agent2Agent）是让两个独立智能体互相派活的开放协议。对方先用一张 Agent Card 说明自己会什么、怎么连；你发消息过去，它可能直接回话，也可能开一个任务，让你一路跟到交付。

- Agent Card 是对方的“名片”，写着能力、接口地址和登录要求
- Task 是有编号、有状态的一件活，Artifact 是它交出来的成果
- 进度可以轮询、流式接收，或者让对方推送到你的回调地址
- 它管智能体和智能体，MCP 管智能体和工具，两者常常一起用

## A2A 协议是什么，解决什么问题？

打个比方：你自己查资料、点按钮，是在用工具；你把一件事托给另一个部门的同事，是在派活。同事可能反问你“几号出发”，可能忙半天才回话，也可能说这活接不了。

A2A 管的就是后面这种关系。它是开放标准，让不同框架、不同厂商做的智能体用同一套话交流。对方内部怎么推理、记了什么、用了哪些工具，都不用交出来。

贯穿全章的例子是官方文档也在用的场景：假设你要做一个旅行助手，用户说“帮我安排一趟出国旅行”。订机票、订酒店、换汇分别由别的团队的智能体负责。没有统一协议的话，每接一家都得单写一套对接代码。

角色只有两个。发起请求的一方叫 A2A Client（客户端），接活的一方叫 A2A Server（远端智能体）。旅行助手是客户端，订票智能体是远端。

## Agent Card 里写了什么？

Agent Card 是远端智能体公开的一份 JSON 说明。规范要求每个 A2A Server 都必须提供。常见的找法有三种：访问固定路径 `/.well-known/agent-card.json`、查智能体目录，或者提前在客户端里配好。

卡片上最该看的几项：

<!-- figure:agent-card -->
<div class="jrf" role="group" aria-label="派活之前，先看名片上的四件事"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">派活之前，先看名片上的四件事 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-apg04-agent-card" id="jrf-apg04-agent-card-1" checked><label for="jrf-apg04-agent-card-1">会什么</label><input type="radio" name="jrf-apg04-agent-card" id="jrf-apg04-agent-card-2"><label for="jrf-apg04-agent-card-2">怎么连</label><input type="radio" name="jrf-apg04-agent-card" id="jrf-apg04-agent-card-3"><label for="jrf-apg04-agent-card-3">支持啥</label><input type="radio" name="jrf-apg04-agent-card" id="jrf-apg04-agent-card-4"><label for="jrf-apg04-agent-card-4">怎么登录</label><div class="t-coral"><b>skills</b><span>列出对方的技能，每项有说明和关键词。</span><ul><li>id、name、description、tags 为必填</li><li>examples 可给出能处理的提问样例</li></ul></div><div class="t-sky"><b>supportedInterfaces</b><span>接口地址、传输绑定和协议版本。</span><ul><li>排在第一个的是首选</li><li>生产环境的 HTTP 地址必须是 HTTPS</li></ul></div><div class="t-mint"><b>capabilities</b><span>声明可选能力。</span><ul><li>streaming：流式更新</li><li>pushNotifications：推送通知</li><li>extendedAgentCard：登录后看更详细的卡片</li></ul></div><div class="t-sunshine"><b>securitySchemes</b><span>说明要用哪种认证方式。</span><ul><li>配合 securityRequirements 使用</li><li>凭据要事先另行获取</li></ul></div></div><p class="jrf-c">点标签查看 Agent Card 里对应的字段。</p></div>
<!-- /figure -->

注意，卡片是对方的自我介绍。规范允许用 JWS（一种数字签名格式）给卡片签名，方便你确认它没被改过、确实出自声称的提供方。签名是可选项，拿到卡片别默认它一定签过。

## Message、Task、Artifact 有什么区别？

三个词很容易混，记住它们各自回答的问题就行：

- **Message**：一次对话往来，说话的人是用户方或智能体方
- **Task**：一件要跟进的活，有唯一编号和生命周期
- **Artifact**：干活的产出，比如一份文档、一张图、一段结构化数据

Message 和 Artifact 里面装的都是 Part（内容块），一个 Part 只能是文本、文件字节、文件链接、结构化数据中的一种。

不是每句话都会生成任务。订票智能体被问“你支持哪些航线”，可以直接回一条 Message；收到“帮我订下周的票”，就可能开一个 Task。任务编号由远端生成，客户端不能自己编。

还有一个 `contextId`，用来把同一段对话里的多个任务归到一起。机票任务和酒店任务如果发给同一个远端，可以挂在同一个上下文下面。

## A2A 的任务有哪些状态？

任务从提交开始，进入处理中，中间可能停下来等你，最后走到一个结束状态。停下来等你的叫“中断状态”，结束的叫“终态”。

<!-- figure:task-path -->
<div class="jrf" role="group" aria-label="任务可以停下来等你，但结束了就不能续"><p class="jrf-t">任务可以停下来等你，但结束了就不能续</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>SUBMITTED</b><span>远端收下任务</span></li><li class="t-sky"><span class="jrf-n">2</span><b>WORKING</b><span>正在处理</span></li><li class="t-mint"><span class="jrf-n">3</span><b>INPUT_REQUIRED</b><span>缺信息，等你回话</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>WORKING</b><span>收到回复后继续</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>COMPLETED</b><span>成功结束，取走成果</span></li></ol><p class="jrf-c">一条常见路径；实际任务可能跳过中间的等待，也可能以失败、取消或拒绝收场。</p></div>
<!-- /figure -->

<!-- figure:task-states -->
<div class="jrf" role="group" aria-label="八个状态分三类：在跑、在等、结束"><p class="jrf-t">八个状态分三类：在跑、在等、结束 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-apg04-task-states" id="jrf-apg04-task-states-1" checked><label for="jrf-apg04-task-states-1">在跑</label><input type="radio" name="jrf-apg04-task-states" id="jrf-apg04-task-states-2"><label for="jrf-apg04-task-states-2">在等</label><input type="radio" name="jrf-apg04-task-states" id="jrf-apg04-task-states-3"><label for="jrf-apg04-task-states-3">结束</label><div class="t-coral"><b>还不用你管</b><span>任务正常推进。</span><ul><li>SUBMITTED：已提交并被确认</li><li>WORKING：正在处理</li></ul></div><div class="t-sky"><b>中断状态，轮到你了</b><span>补上信息或授权，任务才能继续。</span><ul><li>INPUT_REQUIRED：需要更多输入</li><li>AUTH_REQUIRED：需要认证或授权</li></ul></div><div class="t-mint"><b>终态，不再接收消息</b><span>要继续做事就开新任务。</span><ul><li>COMPLETED：成功完成</li><li>FAILED：出错结束</li><li>CANCELED：完成前被取消</li><li>REJECTED：对方决定不做</li></ul></div></div><p class="jrf-c">状态名省略了 TASK_STATE_ 前缀；另有一个表示未知的 UNSPECIFIED。</p></div>
<!-- /figure -->

有两点新手常踩。第一，终态的任务不能再收消息。想改签，就发一条新消息开新任务，用 `referenceTaskIds` 指向原来那个。

第二，`TASK_STATE_INPUT_REQUIRED` 不是报错。订票智能体问你“经停能接受吗”，你带着同一个任务编号回一条消息，它就接着干。

## 一次完整的派活是怎么走的？

旅行助手派订票的活，大致是下面这样。

<!-- figure:delegate-sequence -->
<div class="jrf" role="group" aria-label="一次派活：看名片、发消息、补信息、收成果"><p class="jrf-t">一次派活：看名片、发消息、补信息、收成果</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">旅行助手</i><u aria-label="发给">→</u><i class="t-sky">订票智能体</i></span><span>读取 Agent Card</span></li><li><span class="jrf-who"><i class="t-sky">订票智能体</i><u aria-label="发给">→</u><i class="t-coral">旅行助手</i></span><span>返回技能、接口和认证要求</span></li><li><span class="jrf-who"><i class="t-coral">旅行助手</i><u aria-label="发给">→</u><i class="t-sky">订票智能体</i></span><span>带凭据发流式消息：订机票</span></li><li><span class="jrf-who"><i class="t-sky">订票智能体</i><u aria-label="发给">→</u><i class="t-coral">旅行助手</i></span><span>Task，已提交</span></li><li><span class="jrf-who"><i class="t-sky">订票智能体</i><u aria-label="发给">→</u><i class="t-coral">旅行助手</i></span><span>状态：需要输入，经停可以吗</span></li><li><span class="jrf-who"><i class="t-coral">旅行助手</i><u aria-label="发给">→</u><i class="t-sky">订票智能体</i></span><span>同一任务编号回复：可以</span></li><li><span class="jrf-who"><i class="t-sky">订票智能体</i><u aria-label="发给">→</u><i class="t-coral">旅行助手</i></span><span>Artifact：行程单</span></li><li><span class="jrf-who"><i class="t-sky">订票智能体</i><u aria-label="发给">→</u><i class="t-coral">旅行助手</i></span><span>状态：已完成</span></li></ol><p class="jrf-c">以订票任务为例，使用流式接收更新。</p></div>
<!-- /figure -->

发消息默认是“阻塞”的：要等任务结束或者中断，调用才返回。活很久的话，把 `returnImmediately` 设为 true，先拿任务信息走人，之后再查进度。

请求里还要带上版本号请求头，比如 `A2A-Version: 1.0`。这个头空着，远端会按 0.3 版处理，新手很容易在这里对不上。

想动手的话，不用从零拼报文。A2A 是 Linux Foundation 旗下的开源项目，最初由 Google 贡献，采用 Apache 2.0 许可证。

仓库列出了 Python、Go、JavaScript、Java、.NET 和 Rust 的 SDK。先用 SDK 跑通一个最小的远端智能体，再回头看报文，会轻松很多。

协议本身定义了三种官方绑定（同一套操作的不同传输写法）：JSON-RPC、gRPC 和 HTTP+JSON。卡片里会写对方支持哪种，排在第一个的是首选。

按项目的更新日志，1.0.0 发布于 2026-03-12，1.0.1 发布于 2026-05-26。1.0.0 带了不少不兼容改动，跟着旧教程写代码前，先核对版本。

## 进度怎么拿：轮询、流式还是推送？

三种方式，像等外卖：自己隔一会儿刷一次，盯着骑手地图，或者等电话打过来。

- **轮询**：定时调用 Get Task。实现最简单，代价是有延迟，还可能白查。
- **流式**：用 SSE（服务器持续往下推事件）实时拿状态和成果分块，适合有人盯着屏幕等的场景。
- **推送通知**：远端向你的回调地址发 POST。适合跑很久的任务，前提是你的地址能被访问到。

流式和推送都是可选能力。卡片里没声明 `streaming` 或 `pushNotifications`，你硬调会直接收到错误，所以先看卡片再动手。

用推送时，回调地址是暴露在外面的入口。收到通知先验证身份凭据，核对任务编号是不是自己发起的；同一条通知可能送达多次，处理逻辑要做到重复执行也不出错。远端那一侧则应该拒绝内网和本机地址，防止被人借道访问内部服务。

## A2A 怎么鉴权？

A2A 沿用普通 Web 服务的做法。卡片里声明安全方案，客户端按要求事先拿到凭据，每个请求都带上。远端必须认证每一个进来的请求，生产环境必须走加密连接。

还有一种情况是干到一半才需要授权。比如订票智能体要动用户的付款账户，它会把任务置为 `TASK_STATE_AUTH_REQUIRED`。

这个状态只表示“我需要授权”，本身不代表任何授权。授权管到哪一步、多久失效、怎么撤销，协议不定义，得由你的实现或凭据签发方说清楚。凭据最好走带外通道（不经过智能体对话链路）直接交给需要它的一方。

身份和最小权限这块，可以接着看 [智能体身份与授权](https://jracademy.ai/wiki/agent-protocols-guide/07-agent-identity-authorization)。

## A2A 和 MCP 有什么分工，什么时候不需要？

一句话：MCP 是往深了长，给一个智能体接上工具和数据；A2A 是往外伸手，连到别的智能体。

修车铺的例子很直观：技师智能体用 MCP 调故障扫描仪，用 A2A 去问配件供应商有没有货。MCP 的基础见 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。

适合用 A2A 的信号：

- 对方属于别的团队或公司，各自部署、各自升级
- 任务要多轮来回，或者跑很久
- 对方不想公开内部提示词和工具

不需要的情况同样常见。子智能体和主智能体跑在同一个进程里、同一套代码维护，直接函数调用或用框架自带的编排就够了，硬套协议只是多写一层网络代码。只是查天气、查数据库这种有固定输入输出的功能，做成 MCP 工具更合适。

## 常见误区

- **“有了 A2A 就不用 MCP”**：两者管的不是同一段，常常同时出现。
- **“Agent Card 写了会做，就一定做得好”**：那是自我声明，上线前要拿自己的任务实测。
- **“连上了就可信”**：远端返回的内容也是外部输入，别让它直接改你的指令或触发高风险操作。
- **“授权状态等于已授权”**：不等于，批准和校验都得你自己实现。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-04-a2a-protocol)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 看清几个协议各管哪一段：[智能体协议地图](https://jracademy.ai/wiki/agent-protocols-guide/01-agent-protocols-map)
- 想把过程实时显示给用户：[AG-UI 和 A2UI](https://jracademy.ai/wiki/agent-protocols-guide/05-ag-ui-and-a2ui)

今天就能做的一件小事：挑一个你做过的多智能体小项目，问自己哪个子智能体真的归别人维护。一个都没有的话，先别上协议。

## 资料来源

- A2A Protocol Specification：https://a2a-protocol.org/latest/specification/
- What is A2A?：https://a2a-protocol.org/latest/topics/what-is-a2a/
- A2A and MCP：https://a2a-protocol.org/latest/topics/a2a-and-mcp/
- A2A README：https://github.com/a2aproject/A2A
- A2A Changelog：https://github.com/a2aproject/A2A/blob/main/CHANGELOG.md

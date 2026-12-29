---
title: "开源个人 AI 智能体怎么挑：OpenClaw、Hermes Agent、goose、OpenCode"
wiki: "open-models-guide"
order: 5
description: "想在聊天软件里随时喊一个助手，看 OpenClaw 和 Hermes Agent；想要桌面端通用助手看 goose；主要写代码看 OpenCode。装之前先查许可证、权限和沙箱，先用单独账号试。"
---

**快速回答**

按你想在哪儿用它、让它干什么来挑。要在手机聊天软件里指挥，看 OpenClaw 和 Hermes Agent；要桌面上的通用助手，看 goose；活儿主要是代码，看 OpenCode。

- 四个项目的代码都公开，许可证是 MIT 或 Apache 2.0
- 它们能读写文件、执行命令，权限比聊天机器人大得多
- 默认设置不等于适合你的设置
- 先在旧电脑或单独账号里试，别一上来就交出全部家当

## 个人 AI 智能体到底是什么？

智能体就是能自己拆步骤、调用工具把事做完的 AI。“个人”这个版本，通常有三个特点。

它常驻：在你的电脑或服务器上一直待命，有的能按时间表自己干活。它接聊天软件：你在手机上发一句，它在另一头开工。它能动手：读写文件、跑命令、连各种服务。

打个比方，聊天机器人像电话里给你支招的朋友，个人智能体像拿了你家钥匙的帮手。帮手很省事，前提是你想清楚哪几把钥匙能给。

下面这张图是一次任务的大致走法。

<!-- figure:agent-loop -->
<div class="jrf" role="group" aria-label="你的话会经过聊天平台和模型服务商，动手的是本机工具"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">你的话会经过聊天平台和模型服务商，动手的是本机工具</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">你</i><u aria-label="发给">→</u><i class="t-sky">聊天平台</i></span><span>发一句任务</span></li><li><span class="jrf-who"><i class="t-sky">聊天平台</i><u aria-label="发给">→</u><i class="t-mint">智能体</i></span><span>把消息转过来</span></li><li><span class="jrf-who"><i class="t-mint">智能体</i><u aria-label="发给">→</u><i class="t-sunshine">模型</i></span><span>带上任务和上下文问下一步</span></li><li><span class="jrf-who"><i class="t-sunshine">模型</i><u aria-label="发给">→</u><i class="t-mint">智能体</i></span><span>建议调用某个工具</span></li><li><span class="jrf-who"><i class="t-mint">智能体</i><u aria-label="发给">→</u><i class="t-bubblegum">本机工具</i></span><span>过审批后读文件或跑命令</span></li><li><span class="jrf-who"><i class="t-bubblegum">本机工具</i><u aria-label="发给">→</u><i class="t-mint">智能体</i></span><span>返回结果</span></li><li><span class="jrf-who"><i class="t-mint">智能体</i><u aria-label="发给">→</u><i class="t-coral">你</i></span><span>经聊天平台回话</span></li></ol><p class="jrf-c">以接聊天软件、用托管模型为例；换成本地模型时，模型那一段留在本机。</p></div>
<!-- /figure -->

模型只是其中的“脑子”。这几个项目大多能换模型，接托管接口或本地模型都行。提示词会发给你配置的模型服务商和聊天平台，所以“装在自己电脑上”不代表数据一步都不出门。想走本地模型，先看 [自己的电脑能跑什么模型](https://jracademy.ai/wiki/open-models-guide/03-run-models-locally)。

## 四个项目各是什么定位？

**OpenClaw**：跑在你自己设备上的开源个人助手，接 Discord、iMessage、Slack、Teams、Telegram、WhatsApp 等聊天渠道，状态、记忆和凭证存在你的硬件上。仓库写 MIT，由 OpenClaw Foundation 维护。

**Hermes Agent**：Nous Research 做的，主打越用越熟：记偏好、翻旧对话、把复杂任务沉淀成可复用的技能。可以放在笔记本或服务器上，手机接着聊。仓库 README 写 MIT。

**goose**：通用智能体，写代码、查资料、写作、自动化、数据分析都行，有桌面应用和命令行，通过 MCP（让智能体接外部工具的通用协议）连工具和数据。Apache 2.0，现在归在 Linux Foundation 旗下的 Agentic AI Foundation。

**OpenCode**：开源的 AI 编程智能体，以终端为主，也有 Beta 阶段的桌面应用。内置 `build`（默认，权限完整）和 `plan`（只读分析）两个角色。仓库许可证 MIT。

<!-- figure:four-projects -->
<div class="jrf" role="group" aria-label="先看你在哪儿用、干什么，再看名气"><p class="jrf-t">先看你在哪儿用、干什么，再看名气 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-omg05-four-projects" id="jrf-omg05-four-projects-1" checked><label for="jrf-omg05-four-projects-1">OpenClaw</label><input type="radio" name="jrf-omg05-four-projects" id="jrf-omg05-four-projects-2"><label for="jrf-omg05-four-projects-2">Hermes</label><input type="radio" name="jrf-omg05-four-projects" id="jrf-omg05-four-projects-3"><label for="jrf-omg05-four-projects-3">goose</label><input type="radio" name="jrf-omg05-four-projects" id="jrf-omg05-four-projects-4"><label for="jrf-omg05-four-projects-4">OpenCode</label><div class="t-coral"><b>聊天里的个人助手</b><span>在自己设备上运行，接多种聊天渠道。</span><ul><li>许可证 MIT</li><li>状态、记忆和凭证在本机</li></ul><em>主会话工具默认在主机运行，想隔离要配沙箱</em></div><div class="t-sky"><b>越用越熟的常驻助手</b><span>记忆、技能和定时任务是卖点。</span><ul><li>README 写 MIT</li><li>笔记本或服务器都能放</li></ul><em>审批默认 smart，可改 manual</em></div><div class="t-mint"><b>桌面通用智能体</b><span>代码、研究、写作、自动化、数据分析。</span><ul><li>许可证 Apache 2.0</li><li>桌面应用加命令行，用 MCP 接工具</li></ul></div><div class="t-sunshine"><b>编程智能体</b><span>主要在终端里帮你读写代码。</span><ul><li>许可证 MIT</li><li>plan 角色默认不改文件</li></ul><em>桌面应用还是 Beta</em></div></div><p class="jrf-c">点项目名看定位和要留意的地方。</p></div>
<!-- /figure -->

截至 2026 年 12 月 29 日，GitHub 接口返回的星数：

| 项目 | 星数 | 许可证 |
|---|---|---|
| OpenClaw | 397,000 | MIT |
| Hermes Agent | 276,985 | MIT（见 README） |
| OpenCode | 237,282 | MIT |
| goose | 58,332 | Apache 2.0 |

Hermes 那一行补充一句：GitHub 接口没有自动识别出它的许可证类型，MIT 是按仓库 README 写的。星数只说明关注的人多，不说明适合你，更不说明安全。

## 同一件事，四个怎么选？

假设你想让助手每周五整理一次下载文件夹，列出重复文件，再把清单发到手机上。

这件事要定时、要接聊天、要读文件。Hermes Agent 自带定时任务和多平台投递，OpenClaw 强项是聊天渠道，两个都可以进候选。goose 更像你坐在电脑前叫它干活的通用助手。OpenCode 是写代码的，用它干这个有点像拿手术刀切西瓜。

换一个任务，比如读懂一个陌生代码库，顺序就反过来了：先用 OpenCode 的 `plan` 角色看，它默认拒绝改文件，跑命令前会问你。

如果一个每周任务用系统自带的定时功能加十几行脚本就能搞定，那就用脚本。脚本不会“灵机一动”多删一个文件。需要理解内容、步骤每次都不一样的活，才值得请智能体。

## 装之前要看什么？

花十分钟看下面几样，比装完再后悔划算。

- **仓库是不是正主。** 认准组织名，goose 的仓库现在是 `aaif-goose/goose`。
- **许可证原文。** MIT 和 Apache 2.0 都比较宽松，细节看 [开放模型许可证怎么看](https://jracademy.ai/wiki/open-models-guide/02-open-model-licenses)，读许可证的思路是通用的。
- **安装方式。** 各家常给一行脚本安装命令，运行前先打开脚本地址看看内容。
- **联网和遥测。** OpenClaw 的 README 写明每天检查更新是默认开启的，匿名功能统计需要你主动开启。
- **插件和技能从哪来。** 第三方扩展也是能在你机器上跑的东西，参考 [装第三方 Skill 前要查什么](https://jracademy.ai/wiki/agent-security-guide/02-malicious-skills-supply-chain)。

## 安全设置该怎么调？

原则一句话：谁能指挥它、它能动什么、动之前问不问你。

OpenClaw 官方安全页说默认偏保守：网关只监听本机（容器部署例外），多数渠道遇到陌生人私信会先要配对码。可以用 `openclaw security audit` 检查设置有没有跑偏。

有两点容易漏。README 写明，主会话里的工具默认直接在主机上运行，除非你配置沙箱（把它关进隔离环境）。安全页还说，一个网关只算一个信任圈，互相不信任的人不要共用。

Hermes Agent 的安全页列了八层防护，包括用户授权、危险命令审批、文件写入限制和容器隔离。危险命令审批默认是 `smart` 模式：另一个模型先评估风险，低风险的直接放行。想每次都自己拍板，改成 `manual`。

`off` 模式和 `--yolo` 会跳过审批提示，个人电脑上别开。另外，用 Docker 这类容器后端时，危险命令检查会跳过，因为那时靠容器当边界，你就得把挂进容器的目录和凭证管好。

还有“谁能喊它”这一关。Hermes 的安全页写明，如果没有配置任何允许名单，也没有打开全员放行，网关会拒绝所有用户。别为了图省事把 `GATEWAY_ALLOW_ALL_USERS` 设成 `true`，那等于把钥匙挂在门口。

goose 和 OpenCode 这边，我们查到的仓库首页里没有完整的安全配置说明，上手前去各自官方文档找权限相关页面。更通用的做法见 [智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security)。

## 第一次试用怎么做才稳？

别急着接工作邮箱。先找一台旧电脑，或者在系统里新建一个单独的用户账号，里面只放测试文件。

聊天渠道用小号或单独的机器人账号，模型接口的密钥单独建一个，能设用量上限就设上。然后按清单过一遍：

<!-- figure:trial-checklist -->
<div class="jrf" role="group" aria-label="全部打勾再接真实账号"><p class="jrf-t">全部打勾再接真实账号 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-omg05-trial-checklist-1"><label for="jrf-omg05-trial-checklist-1">用旧电脑或单独的系统账号</label></div><div><input type="checkbox" id="jrf-omg05-trial-checklist-2"><label for="jrf-omg05-trial-checklist-2">目录里只放可以丢的测试文件</label></div><div><input type="checkbox" id="jrf-omg05-trial-checklist-3"><label for="jrf-omg05-trial-checklist-3">聊天渠道用单独账号，只允许自己发指令</label></div><div><input type="checkbox" id="jrf-omg05-trial-checklist-4"><label for="jrf-omg05-trial-checklist-4">模型密钥单独建，能限额就限额</label></div><div><input type="checkbox" id="jrf-omg05-trial-checklist-5"><label for="jrf-omg05-trial-checklist-5">危险操作需要我确认，没有开跳过审批</label></div><div><input type="checkbox" id="jrf-omg05-trial-checklist-6"><label for="jrf-omg05-trial-checklist-6">知道怎么立刻停掉它，并撤销密钥</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">第一次试用的最低要求。</p></div>
<!-- /figure -->

头几次给它的任务，挑那种做错了也不心疼的。比如让它列出某个文件夹里的文件、总结一份公开文档、起草一段回复但不发送。先看它怎么拆步骤，再让它动手改东西。

每次做完，翻一下执行记录：读了哪些文件，跑了什么命令，连了哪里。嘴上说“已完成”不算数，你自己打开结果看一眼才算。

万一发现不对劲，按这个顺序来：先停掉它，再撤销和更换可能泄露的密钥，然后查记录、留好证据。OpenClaw 官方安全页列的处置步骤也是围堵、轮换、审计、收集信息这几步。

跑顺一两周，看它有没有做过你没要求的事，再决定要不要给更多权限。权限加起来容易，出事后收回来就晚了。

## 常见误区

**开源就安全。** 代码公开方便别人查，不代表有人替你查过你装的那个版本和插件。

**装在本地，数据就不外传。** 用托管模型时，内容会发给模型服务商；接聊天软件时，消息也经过平台。

**只有我会给它发消息。** 网页、邮件、群消息里的内容它都可能读到，里面藏的指令叫提示注入。进来的内容一律当不可信输入。

**星数高的最好。** 四个项目解决的问题不一样，先看任务再看热度。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fopen-models-guide-05-personal-agents-open-source)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 想搞懂智能体怎么接工具，看 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。
- 想给智能体配本地模型，回到 [近期开放模型对照](https://jracademy.ai/wiki/open-models-guide/04-open-model-families)。
- 担心权限失控，接着读 [AI 智能体安全风险地图](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)。

## 资料来源

- OpenClaw README：https://github.com/openclaw/openclaw
- OpenClaw 安全文档：https://docs.openclaw.ai/gateway/security
- Hermes Agent README：https://github.com/NousResearch/hermes-agent
- Hermes Agent 安全文档：https://hermes-agent.nousresearch.com/docs/user-guide/security
- goose README：https://github.com/block/goose
- OpenCode README：https://github.com/anomalyco/opencode
- GitHub 接口（OpenClaw）：https://github.com/openclaw/openclaw
- GitHub 接口（Hermes Agent）：https://github.com/NousResearch/hermes-agent
- GitHub 接口（goose）：https://github.com/block/goose
- GitHub 接口（OpenCode）：https://github.com/anomalyco/opencode

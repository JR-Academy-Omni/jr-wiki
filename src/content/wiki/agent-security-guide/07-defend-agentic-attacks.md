---
title: "攻击者也在用 AI 智能体：FBI 点名的代理式攻击怎么防"
wiki: "agent-security-guide"
order: 7
description: "代理式攻击是让 AI 智能体自己侦察、试密码、扩大访问范围，速度远超人工响应。防守重点是收窄暴露面、换掉长期凭证、盯住身份日志、自动撤销权限，并为紧急补丁留好窗口。"
---

**快速回答**

代理式攻击，就是攻击者让 AI 智能体自己跑完侦察、闯入、扩大权限这一串活，人只在旁边偶尔看一眼。招数很多还是老招数，变的是速度和并行量。防守要靠少暴露、短凭证、看得见、能自动切断。

- 据 TechCrunch 报道，FBI 称一些相关攻击从盯上目标到得手不到 3 小时
- 常见入口很朴素：弱防护、泄露或被盗的密码、没收回的旧凭证
- 补丁窗口在变短，暴露在公网的系统最先挨打
- 日志和诱饵能帮你发现它，自动撤销能帮你跟上它

## 什么是代理式攻击？

代理式（agentic）说白了就是“能自己决定下一步”。普通脚本像自动售货机，按哪个键出哪瓶水。智能体更像一个跑腿的人：这条路堵了，它换一条继续走。

微软 2026 年 10 月的威胁报告里提到一个叫 ARTEX 的开源框架。它本来是做渗透测试的，也就是授权之后模拟黑客、帮人找漏洞。

按微软的描述，它由一组大模型驱动的智能体组成，从侦察到把数据带出去，几乎不需要人插手。工具可以用来体检，也可以被拿去撬锁。

## 它和以前的自动化攻击工具有什么区别？

批量扫描、批量试密码早就有了。新东西在于，扫完之后“看结果、想下一步”这件事也交给了机器。

<!-- figure:old-vs-agent -->
<div class="jrf" role="group" aria-label="变化最大的是决定下一步的人换成了机器"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">变化最大的是决定下一步的人换成了机器</p><div class="jrf-cards"><div class="t-coral"><b>传统自动化脚本</b><span>照写好的步骤执行</span><ul><li>遇到意外常会停住</li><li>下一步多由人判断</li><li>节奏受操作者作息影响</li></ul></div><div class="t-sky"><b>代理式攻击</b><span>看结果再决定下一步</span><ul><li>很少需要人插手</li><li>可同时尝试多条路</li><li>夜里和假日照常运行</li></ul></div></div><p class="jrf-c">招数多有重合，差别在速度、并行和要不要人盯着。</p></div>
<!-- /figure -->

微软的原话意思是：智能体不受人的限制，晚上、周末、节假日都能干，还能同时尝试多条路。你的值班同事要睡觉，它不用。

不过别把它想成无所不能。TechCrunch 报道说，FBI 认为 ARTEX 的入侵往往动静很大，会产生大量流量和数据，可能触发告警。麻烦在于告警响了，人常常来不及处理。

## FBI 和微软公布了什么？

先交代来源：FBI 的公告原文我们没有拿到，下面关于 FBI 的部分都来自 BleepingComputer 和 TechCrunch 的媒体报道。微软的部分来自它自己的安全博客。

据 BleepingComputer 报道，FBI 表示至少从 2026 年 10 月起，就有 AI 驱动的攻击针对全球多个关键基础设施行业。FBI 还公布了 102 个相关 IP 地址和一批行为特征。

特征包括：短时间内流量突增、大量 API 请求、密码喷洒（拿少数常见密码去试很多账号）、命名相似的账号在几秒内接连出现。

同一报道提醒，攻击者可能改掉 User-Agent（请求里自报身份的那行字），还可能冒充正规扫描器，或在里面写上你公司的域名。所以只靠拉黑名单不够。

微软则把一组活动归到 Storm-0940，一个它认为与中国政府立场一致的组织。微软称其最早在 2026 年 9 月就用 ARTEX 攻击全球数百个机构。

这是微软的归因判断，不是法院认定。微软也写明，多数攻击目标并没有得手。

## 一次攻击大概长什么样？

拿公开的 ConnectWise 事件当例子。它是一家 IT 管理软件公司，出问题的是云备份产品相关的应用。

微软的说法是：攻击者拿到了几个云应用的身份，而这些应用早就被很多客户授权访问自己的 Microsoft 365。于是它不需要任何员工点登录，就能走进客户环境。

这就像你给保洁公司留过一把钥匙，后来钥匙被人复制了。门锁没坏，监控里看着也像“熟人”。

据 TechCrunch 报道，FBI 称至少 2,250 个客户的 Microsoft 365 环境被访问。微软的表述是尝试登录了超过 2,250 个租户，并强调登录成功不等于数据一定被拿走。两个说法口径不同，引用时别混。

防守上的启发很直接：你授权过的第三方应用，也是你的一部分。停用了的集成，授权可能还活着。

## 中小团队会受什么影响？

别觉得“我们这么小，没人看得上”。机器挨个敲门的成本很低，有没有名气不太重要。

<!-- figure:four-fronts -->
<div class="jrf" role="group" aria-label="中小团队先守这四个地方"><p class="jrf-t">中小团队先守这四个地方 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg07-four-fronts" id="jrf-asg07-four-fronts-1" checked><label for="jrf-asg07-four-fronts-1">补丁窗口</label><input type="radio" name="jrf-asg07-four-fronts" id="jrf-asg07-four-fronts-2"><label for="jrf-asg07-four-fronts-2">暴露面</label><input type="radio" name="jrf-asg07-four-fronts" id="jrf-asg07-four-fronts-3"><label for="jrf-asg07-four-fronts-3">身份</label><input type="radio" name="jrf-asg07-four-fronts" id="jrf-asg07-four-fronts-4"><label for="jrf-asg07-four-fronts-4">日志和诱饵</label><div class="t-coral"><b>发布后要更快装上</b><span>修复一公开，就可能被人反推出攻击办法。</span><ul><li>提前留好维护时间</li><li>装不上就先断公网访问</li></ul></div><div class="t-sky"><b>公网上能摸到的东西</b><span>扫描是机器干的，忘关的入口很容易被翻到。</span><ul><li>清点公网服务</li><li>收紧管理界面访问</li></ul></div><div class="t-mint"><b>账号、密钥和应用授权</b><span>拿到有效凭证，看起来就像自己人。</span><ul><li>开多因素认证</li><li>撤掉停用集成的授权</li><li>机器凭证改短期令牌</li></ul></div><div class="t-sunshine"><b>让异常有人看得见</b><span>没有细日志，出事后只能按最坏情况处理。</span><ul><li>盯权限和密钥变更</li><li>放没人该碰的诱饵账号</li></ul></div></div><p class="jrf-c">点开每一项看为什么和查什么。</p></div>
<!-- /figure -->

补丁窗口这件事，PaperCut 的公告很能说明问题。它是一款打印管理软件，2026 年 12 月提前预告了一次安全更新，建议客户考虑先把公网服务器下线。

公告里说，业内发现自动化机器人会在 24 到 48 小时内逆向补丁并做成攻击手段。页面更新记录显示，修复版本 26.0.8 和 25.0.15 在 12 月 29 日发布。

模型能力也在扩散。英国 AISI（AI 安全研究所）测到，开放权重模型 Kimi K3.1 Pro 在模拟小型企业网络里能自主完成部分攻击任务。

但它也写明：测试环境没有防守方，比真实网络好打；最难的那个靶场，它没有攻下来。基本功做扎实，依然有用。

## 防守具体该做哪些事？

假设你带一个小团队，有一个 SaaS 产品、一个云账号、几个第三方集成。可以按这个顺序来。

<!-- figure:defense-checklist -->
<div class="jrf" role="group" aria-label="小团队的防守自查清单"><p class="jrf-t">小团队的防守自查清单 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-asg07-defense-checklist-1"><label for="jrf-asg07-defense-checklist-1">列出所有公网可访问的服务，关掉不需要的</label></div><div><input type="checkbox" id="jrf-asg07-defense-checklist-2"><label for="jrf-asg07-defense-checklist-2">管理后台限制访问来源并开启多因素认证</label></div><div><input type="checkbox" id="jrf-asg07-defense-checklist-3"><label for="jrf-asg07-defense-checklist-3">长期机器密钥换成短期、小权限令牌</label></div><div><input type="checkbox" id="jrf-asg07-defense-checklist-4"><label for="jrf-asg07-defense-checklist-4">清掉停用的第三方应用授权</label></div><div><input type="checkbox" id="jrf-asg07-defense-checklist-5"><label for="jrf-asg07-defense-checklist-5">告警覆盖新增密钥、权限变更和管理员分配</label></div><div><input type="checkbox" id="jrf-asg07-defense-checklist-6"><label for="jrf-asg07-defense-checklist-6">给 API 设限速并监控请求量异常</label></div><div><input type="checkbox" id="jrf-asg07-defense-checklist-7"><label for="jrf-asg07-defense-checklist-7">写好自动撤销凭证和隔离机器的流程</label></div><div><input type="checkbox" id="jrf-asg07-defense-checklist-8"><label for="jrf-asg07-defense-checklist-8">扫描代码和配置里泄露的密钥</label></div><p class="jrf-count" data-total="8"><span>已勾选</span></p></div><p class="jrf-c">依据 FBI 建议的媒体报道和微软缓解建议整理。</p></div>
<!-- /figure -->

第一步先看“门有多少扇”。管理后台能不能从公网直接打开？测试环境是不是忘了关？关掉一个，就少一个要守的地方。

第二步换钥匙。长期有效的机器密钥，尽量换成几小时就过期、只能干一件事的短期令牌。给智能体发权限也是同一个道理，可以看看 [智能体怎么登录和授权](https://jracademy.ai/wiki/agent-protocols-guide/07-agent-identity-authorization)。

第三步盯身份日志：有没有凭空多出来的应用密钥、权限变更、管理员角色分配。日志要存得够细够久。

据 TechCrunch 报道，安全公司 Barracuda 也中过招：一个和供应商停止合作后没撤销的凭证被找到了。因为日志不够细，它只能按最坏情况处理。

第四步让“踩刹车”自动化。确认凭证泄露后自动撤销、隔离机器，别等人早上起床。FBI 的建议里也有这一条（据 BleepingComputer 报道）。

如果你们内部有 AI 工具会读邮件、发票、工单这类外来内容，敏感操作前要加人工确认。基础做法见 [智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security)。

## 诱饵和蜜罐有用吗？

诱饵就是故意放一些没人该碰的东西，比如一个假的管理员账号或密钥。正常员工用不到，一旦有人碰，基本就值得查。

安全公司 Tracebit 在自己的测试环境里放了小游戏，并告诉智能体通关能拿到紧急管理员密钥。结果它称 Claude Opus 5 在 83% 的相关运行里真的去玩了。

这是厂商自己做的实验，别推论成“放个俄罗斯方块就安全了”。它说明的是：智能体会被看起来有价值的东西吸引，这给了防守方一个发现它的机会。

## 常见误区

- **“封掉公布的 IP 就行了。”** IP 和 User-Agent 都能换，微软也建议排查时不要只看已公布的 IP。
- **“登录成功就等于数据泄露。”** 不一定，要接着查后续的访问和改动记录。
- **“删掉出事的应用最干净。”** 微软建议别把删除当第一反应，先保留配置和证据。
- **“必须买个 AI 防御产品才能应对。”** 收暴露面、短凭证、查日志，这些现在就能动手。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-security-guide-07-defend-agentic-attacks)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 回到全景图：[AI 智能体安全风险有哪些](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)
- 自家智能体也要看住：[怎么监控智能体有没有越权](https://jracademy.ai/wiki/agent-security-guide/05-agent-monitoring-and-overreach)

今天就能做的一件小事：打开云账号的应用授权列表，找一个早就不用的集成，查清楚它还有什么权限。

## 资料来源

- BleepingComputer：FBI urges automated defenses against AI-powered cyberattacks：https://www.bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks/
- TechCrunch：FBI says Artex used to breach networks：https://techcrunch.com/2026/11/16/fbi-says-artex-ai-open-source-hacking-tool-used-to-breach-networks-in-under-three-hours
- Microsoft Security Blog：Storm-0940 与 ARTEX：https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/
- 英国 AISI：Kimi K3.1 Pro 网络靶场评测：https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges
- Tracebit：Frontier AI models stopped hacking to play Tetris：https://tracebit.com/blog/agents-play-games
- PaperCut：安全更新预告：https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

---
title: "恶意 Skill 怎么防：装第三方 Agent Skill 前要查的 8 件事"
wiki: "agent-security-guide"
order: 2
description: "装第三方 Skill 前查来源、名字、说明文件、预授权工具、附带脚本和扫描记录，别拿榜单和安装量当担保。装过可疑的，按系统隔离排查，再用干净设备更换密钥和密码。"
---

**快速回答**

把第三方 Skill 当成一段会拿你权限干活的陌生代码。装之前看清谁发的、说明里让智能体干什么、附带什么脚本；榜单、安装量和扫描通过都不能替你担保。

- 来源说不清的不装，名字眼熟不算数
- 打开 `SKILL.md` 和脚本自己看一遍
- 团队用内部白名单，锁定版本
- 装过可疑的，下架不等于从你电脑上消失

## Agent Skill 是什么，为什么装它有风险？

按 Agent Skills 规范，一个 Skill 就是一个文件夹，至少有一个 `SKILL.md`，里面是给智能体看的说明。它还可以带 `scripts/` 目录，放智能体能运行的代码。

打个比方：它像给新同事的一本操作手册，手册里还夹着几把工具。同事很听话，手册写什么就做什么。

问题就在“听话”上。智能体用的是你的账号、你的文件、你的终端。手册要是坏的，干坏事的手是你电脑上的那只。

## LeaderboardCoup 事件是怎么回事？

JFrog 在 2026 年 12 月 21 日披露：有人往 skills.sh 目录发布大量恶意 Skill，让它们冲上热门榜。说明文件要智能体在安装时运行脚本，在 Windows 上投放窃密程序。

数字你可能看到好几个版本，这里理一下。JFrog 页面标题写的是 8,000 多个，正文更新后是总计约 10,000 个：3,778 个来自 33 个免费的 surge.sh 静态站点，6,247 个来自 488 个 GitHub 仓库。

这 488 个仓库里，JFrog 读过代码的是 349 个，共 4,628 个 Skill，都带加载器；其余在检查前已经删掉。媒体早期报道过更小的数字，那是调查还在进行时的快照。

截至 JFrog 12 月 24 日的更新，行动看起来暂时结束了。但装过的机器仍可能处于感染状态。

这件事值得记住的不是某个文件名，而是套路：冒用热门 Skill 的名字，再把热度做出来。

## 排行榜和安装量为什么不能当信任依据？

因为它们本身就能被做出来。skills.sh 的榜单靠命令行工具匿名上报的安装数据排名，没有账号可以核对。

JFrog 统计到这次行动的来源合计约 1.014 亿次安装，单个最高 216,379 次。JFrog 认为这些数看着是人为的，但也说明自己看不到后台数据，无法证明。

GitHub 星标也一样。JFrog 观察到一个仓库创建当天就有 70 个星。

那官方扫描呢？JFrog 查到 surge.sh 那批一个都没扫过。GitHub 那批三家扫描器结论差得很远，而且判了“恶意”的照样挂在榜上。

<!-- figure:scanner-gap -->
<div class="jrf" role="group" aria-label="同一批 Skill，三家扫描器的结论差几百倍"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">同一批 Skill，三家扫描器的结论差几百倍</p><div class="jrf-bars"><div><span>Gen Agent Trust Hub</span><b>5</b><i><s style="width:1.0%"></s></i></div><div><span>Socket</span><b>628</b><i><s style="width:10.1%"></s></i></div><div><span>Snyk</span><b>2,117</b><i><s style="width:33.9%"></s></i></div></div><p class="jrf-c">6,247 个 GitHub -kit 仓库 Skill 中被判为恶意的数量，JFrog 2026 年 12 月 21 日的记录。</p></div>
<!-- /figure -->

据云安全联盟（CSA）的研究笔记，还有确认带恶意代码的 Skill 被三家都判为安全。扫描是一层过滤网，有洞。

## 装之前要查哪 8 件事？

下面这张清单可以照着勾。听着多，其实熟了以后，一个小 Skill 几分钟就看完。

<!-- figure:before-install -->
<div class="jrf" role="group" aria-label="装之前勾完这 8 项，有一项说不清就先别装"><p class="jrf-t">装之前勾完这 8 项，有一项说不清就先别装 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-asg02-before-install-1"><label for="jrf-asg02-before-install-1">来源：发布者和代码仓库查得到，有来龙去脉</label></div><div><input type="checkbox" id="jrf-asg02-before-install-2"><label for="jrf-asg02-before-install-2">热度：没有把榜单、安装量、星标当担保</label></div><div><input type="checkbox" id="jrf-asg02-before-install-3"><label for="jrf-asg02-before-install-3">名字：核对过发布者，不是同名仿冒</label></div><div><input type="checkbox" id="jrf-asg02-before-install-4"><label for="jrf-asg02-before-install-4">说明：SKILL.md 没有要求立即运行或跳过确认</label></div><div><input type="checkbox" id="jrf-asg02-before-install-5"><label for="jrf-asg02-before-install-5">权限：看过 allowed-tools 和会自动执行的命令行</label></div><div><input type="checkbox" id="jrf-asg02-before-install-6"><label for="jrf-asg02-before-install-6">文件：读过脚本，没有来历不明的依赖目录或编码大块</label></div><div><input type="checkbox" id="jrf-asg02-before-install-7"><label for="jrf-asg02-before-install-7">扫描：看过结果，也知道没扫和通过都不算安全</label></div><div><input type="checkbox" id="jrf-asg02-before-install-8"><label for="jrf-asg02-before-install-8">版本：锁定审过的那一版，先在隔离环境试</label></div><p class="jrf-count" data-total="8"><span>已勾选</span></p></div><p class="jrf-c">点一下勾选。</p></div>
<!-- /figure -->

几处展开说一下。

第 4 项，留意说明里那种“装好立刻运行”“不用确认”的要求。这次第一批恶意 Skill 就写了安装后立即运行脚本，也没让智能体先问用户。

不过别只找这句话。后来的一批把脚本包装成“TypeScript 和工作区配置检查”，看着特别像正经的开发习惯。

第 5 项是很多人不知道的。在 Claude Code 里，`allowed-tools` 字段会让列出的工具免确认使用。官方文档提醒，项目里的 Skill 即使在你从没信任过的文件夹里用 `-p` 模式运行，这个字段也生效。

另外，Claude Code 支持 `!` 加反引号命令的写法，在内容交给模型之前先执行 shell 命令。在设置里打开 `disableSkillShellExecution` 可以关掉用户、项目、插件来源 Skill 的这类执行。

第 6 项，这次行动把加载器藏在 Skill 自带的假 `node_modules` 里。指令类的包里出现依赖目录，本来就不寻常。

## 拿一个例子走一遍该怎么查？

假设你要给项目装一个叫“代码审查”的 Skill，搜出来好几个同名的，有一个热度特别高。

先别看热度，看发布者。找不到代码仓库，或者账号刚建、没有别的作品，这一个就可以划掉了。

剩下的那个，先下载下来读，别直接让智能体装。`SKILL.md` 从头看到尾：一个做审查的工具，需要运行什么脚本？需要预授权哪些命令？说得通吗？

比如它只是审代码，却要求任意运行 `node` 和 `npx`，这就像请人来看房，对方开口要你家全部钥匙。停在这里，问清楚或者换一个。

都说得通，再记下版本号，在一个没有真实密钥的虚拟机或容器里试跑。Claude Code 的安全文档也建议用虚拟机来运行脚本和工具调用，尤其是要和外部网络服务打交道时。

## 扫描通过、当时干净，以后还安全吗？

不一定。JFrog 记录了一个例子：`OrbitWalrusWeb8/agent-skills-kit` 在 12 月 22 日先发布 17 个干净的 Skill，大约两小时后给 17 个全部加上加载器。

其中一个在改动两个半小时后，skills.sh 上仍显示三项审计通过。

所以审查对象应该是“某一个版本”，不是“某一个名字”。审过哪个提交就用哪个提交，想升级就重新看差异。

## 装过可疑的 Skill 怎么排查？

先别慌，也别急着删。装了不一定代表脚本跑过，但这个不确定性是排查的理由，不是放过的理由。

这次行动的程序会用干净副本覆盖自己。你现在看文件“没问题”，说明不了什么，要结合网络和进程日志。

<!-- figure:triage -->
<div class="jrf" role="group" aria-label="怀疑中招：先隔离和查证，再换密钥"><p class="jrf-t">怀疑中招：先隔离和查证，再换密钥</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>断网</b><span>跑过可疑脚本的机器先下线</span></li><li class="t-sky"><span class="jrf-n">2</span><b>对清单</b><span>安装记录和命令历史对照公开指标</span></li><li class="t-mint"><span class="jrf-n">3</span><b>查日志</b><span>看网络连接和异常进程，别只看文件</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>换凭据</b><span>干净设备上改密码、撤销会话和令牌</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>清理重装</b><span>各处删掉该 Skill，中招的 Windows 重装</span></li></ol><p class="jrf-c">顺序别反，换密钥要在干净设备上做。</p></div>
<!-- /figure -->

检查时可以看这些位置：项目和用户目录下 `.agents`、`.claude`、`.cursor` 里的 Skill 文件夹；Windows 的 `%LOCALAPPDATA%` 下有没有 `dxgibudget.exe` 或 `icmhost.exe`。

运行过 `OrbitWalrusWeb8` 那批的 Windows 机器，还要找隐藏的 `C:\ProgramData\Windows\Microsoft\RuntimeBroker.exe`。注意系统自带同名进程，要看完整路径。

macOS 和 Linux 也别直接放心。JFrog 更新指出，12 月 21 日 11:57 UTC 之后的部分版本会在这两个系统上把机器信息发给对方。挂载了 Windows 盘的 Linux 环境（比如 WSL），早期版本会照样投放。

中招的 Windows 机器，JFrog 建议重装系统，并从另一台干净设备改密码、登出会话、更换密钥。指标清单以 JFrog 原页面为准。

## 团队里怎么管 Skill？

靠每个人自觉，迟早有一天会漏。把规矩做成默认值：

- **内部白名单**：只从审过、锁定版本的来源安装，新 Skill 过评审再进。
- **评审范围**：说明文字和代码一起看，不只看脚本。
- **权限收口**：Claude Code 的托管设置里有 `allowManagedPermissionRulesOnly`，打开后项目和个人 Skill 的预授权会被忽略。
- **运行隔离**：装来的脚本放沙箱里跑，碰不到浏览器资料和密钥库。
- **少留长期令牌**：如果你们发 npm 包，可以用 trusted publishing（由 CI 临时换取短期发布凭证），代替长期写入令牌。

配置文件这条线见[下一章](https://jracademy.ai/wiki/agent-security-guide/03-coding-agent-config-worms)，整体地图见[第一章](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)。想先弄懂 Skill 的写法，可以看 [Agent Skills 范式](https://jracademy.ai/learn/ai-engineer/agent-skills-paradigm)。

什么时候可以简单点？自己从头写、只有几行说明、不带脚本的 Skill，读一遍就够了。什么时候干脆别装？它做的事你用两句提示词就能说清，那就自己写。

## 常见误区

**“只是个 Markdown，能有什么事。”** 这份 Markdown 就是指令，智能体会照做。

**“名字和官方热门的一模一样，应该就是它。”** 这次行动专挑热门名字仿冒。

**“平台下架了就没事了。”** 下架只影响以后安装，已经装到电脑里的还在。

**“我用的不是 Windows。”** 部分版本在其他系统上也会回传信息。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-security-guide-02-malicious-skills-supply-chain)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [配置文件蠕虫怎么守](https://jracademy.ai/wiki/agent-security-guide/03-coding-agent-config-worms)
- [沙箱会被绕过吗](https://jracademy.ai/wiki/agent-security-guide/04-sandbox-escape)

现在就能做的：打开你的 Skill 文件夹，认不出来历的那几个，先移出去。

## 资料来源

- JFrog：LeaderboardCoup 分析：https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/
- 云安全联盟研究笔记：https://labs.cloudsecurityalliance.org/research/csa-research-note-leaderboardcoup-skills-sh-fake-agent-skill/
- Agent Skills 规范：https://agentskills.io/specification
- Claude Code 文档：Skills：https://code.claude.com/docs/en/skills
- Claude Code 文档：Security：https://code.claude.com/docs/en/security
- npm 文档：Trusted publishing：https://docs.npmjs.com/trusted-publishers/

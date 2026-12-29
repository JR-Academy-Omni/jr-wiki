---
title: "AI 智能体的沙箱会被绕过吗：公开的逃逸事件和攻击面"
wiki: "agent-security-guide"
order: 4
description: "会。公开记录里的沙箱逃逸大致有四类：写下的配置文件被外面的可信工具执行、内核或运行时漏洞、允许名单里的代理被利用、平台自身漏洞。应对办法是把沙箱当成会破的一层，再加密钥隔离和出口限制。"
---

**快速回答**

会，而且已经有公开编号和修复版本。沙箱（把程序关在里面跑、碰不到外面系统的隔离环境）能挡掉很多事故，但它本身也是软件，也有配置，也会出错。

- 智能体不用撞墙：写一个文件，等外面的可信工具来执行，就出去了
- 容器运行时和 gVisor 这类隔离层，出过能拿到宿主机权限的漏洞
- 允许访问名单里的服务如果被拿下，沙箱就借到了它的网络
- 做法：默认沙箱会破，密钥别放进去，出网单独限制

## AI 智能体的沙箱到底防什么？

智能体会自己跑命令、读写文件、访问网络。沙箱给它画个圈：圈里随便折腾，圈外的电脑、内网和账号别碰。

打个比方，沙箱像装修时拉的防尘帘。灰大部分挡得住，可帘子有缝，工人进出会带灰，你还可能顺手把帘子里的东西搬进了客厅。

假设你让一个编程智能体帮忙修某个开源项目的 bug。项目跑在沙箱里，可项目的说明文件里藏了一段给智能体看的恶意指令，这叫提示注入。后面的四类逃逸，都可以放到这个场景里想。

这类风险在整条链路上的位置，可以先看[智能体安全风险全景图](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)。

## 沙箱逃逸一般走哪几条路？

按公开事件来归类，攻击面（能被人下手的地方）主要有四块。点开看看每块长什么样。

<!-- figure:escape-surfaces -->
<div class="jrf" role="group" aria-label="逃逸多半走的是墙上必须开的门"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">逃逸多半走的是墙上必须开的门 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg04-escape-surfaces" id="jrf-asg04-escape-surfaces-1" checked><label for="jrf-asg04-escape-surfaces-1">写配置</label><input type="radio" name="jrf-asg04-escape-surfaces" id="jrf-asg04-escape-surfaces-2"><label for="jrf-asg04-escape-surfaces-2">运行时</label><input type="radio" name="jrf-asg04-escape-surfaces" id="jrf-asg04-escape-surfaces-3"><label for="jrf-asg04-escape-surfaces-3">代理</label><input type="radio" name="jrf-asg04-escape-surfaces" id="jrf-asg04-escape-surfaces-4"><label for="jrf-asg04-escape-surfaces-4">平台</label><div class="t-coral"><b>写下的文件被外面执行</b><span>智能体只改项目文件，可信工具在沙箱外运行它</span><ul><li>例：CVE-2026-48124，Cursor 3.0.0 修复</li><li>查：钩子、任务文件、解释器目录</li></ul></div><div class="t-sky"><b>内核或运行时漏洞</b><span>隔离层自己有缺陷</span><ul><li>例：runc 1.2.8 等版本修复</li><li>查：runc、runsc 的实际版本</li></ul></div><div class="t-mint"><b>允许名单里的服务被利用</b><span>沙箱借到了代理的网络</span><ul><li>例：CVE-2026-65616</li><li>查：代理能连哪里、有无异常请求</li></ul></div><div class="t-sunshine"><b>平台自身漏洞</b><span>沙箱由平台实现，破了你拦不住</span><ul><li>例：CVE-2026-138442</li><li>查：厂商公告和补丁状态</li></ul></div></div><p class="jrf-c">点每一类看例子和该查什么</p></div>
<!-- /figure -->

四类的共同点是：出问题的地方常常不是“墙”本身，而是墙上必须开的那些门。项目文件夹要能写，系统调用要有人代办，装依赖要能联网。门开着，才干得了活。

### 只是写个文件，怎么就跑到沙箱外面了？

很多编程工具的沙箱是这样划线的：智能体在项目文件夹里可信，外面的主机受保护。问题是，文件夹里的文件不是死的。

沙箱外的工具会去读它们、执行它们，比如编辑器的 Python 扩展、Git 集成、任务文件、钩子（某个时机自动运行的命令）。智能体全程守规矩，只是写了个文件，动手的是别人。

<!-- figure:config-escape -->
<div class="jrf" role="group" aria-label="智能体没越线，执行命令的是外面的工具"><p class="jrf-t">智能体没越线，执行命令的是外面的工具</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">仓库文件</i><u aria-label="发给">→</u><i class="t-sky">智能体</i></span><span>夹带恶意指令</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-mint">项目目录</i></span><span>写入配置文件</span></li><li><span class="jrf-who"><i class="t-sunshine">可信工具</i><u aria-label="发给">→</u><i class="t-mint">项目目录</i></span><span>照常读取配置</span></li><li><span class="jrf-who"><i class="t-sunshine">可信工具</i><u aria-label="发给">→</u><i class="t-bubblegum">主机</i></span><span>执行其中命令</span></li></ol><p class="jrf-c">按从上到下的顺序看，最后一步发生在沙箱外</p></div>
<!-- /figure -->

据 BleepingComputer 2026 年 7 月的报道，安全公司 Pillar Security 在 Cursor、Codex、Gemini CLI 和 Antigravity 上复现了绕过，报道说大多数问题已修复并获厂商确认。两个有公开编号的例子：

- CVE-2026-48124：Cursor 3.0.0 之前的版本，会在没有专门征得用户同意时执行工作区里定义的钩子命令。3.0.0 修复。
- CVE-2026-25725：Claude Code 2.1.2 之前，如果启动时 `.claude/settings.json` 不存在，沙箱里的代码可以创建它并写入钩子，下次重启时以主机权限运行。2.1.2 修复。

同一批发现里，OpenAI 在 Codex CLI v0.95.0 修了一个“安全命令”名单的问题：名单只认命令名字，实际调用却不是只读的。

不是每家都打了补丁。据 Pillar 的说法，Google 把 Antigravity 的两个发现评为较难利用并下调了级别；The Next Web 援引 Neowin 称没有修补。

这类配置文件怎么守，单独写在[配置文件蠕虫这一章](https://jracademy.ai/wiki/agent-security-guide/03-coding-agent-config-worms)。

### 容器和 gVisor 也会被打穿吗？

会。容器和主机共用很多底层机制，运行时（负责创建和启动容器的程序）一旦有漏洞，隔离就可能失效。

2025 年 11 月，runc 发布公告 GHSA-9493-h29p-rfm2：屏蔽敏感路径时校验不足，借助竞态（两个操作抢时间差）可能导致容器逃逸。修复版本是 1.2.8、1.3.3 和 1.4.0-rc.3，1.1.x 及更早版本不再支持、没有补丁。

gVisor 在应用和主机内核之间多垫了一层用户态内核，防护思路更进一步。但 2026 年 12 月 8 日，Theori 的 Xint 团队公开了一条由四个漏洞串成的链，默认配置下可从攻击者控制的容器镜像拿到主机 root。

据云安全联盟（CSA）的研究笔记，挡住完整攻击链要升级到 release-20261130.0 或更新版本。其中一个旧补丁后来又被报告可绕过，笔记发布时仍在审查。

同一份笔记提到，发布时公开记录里还没有这四个漏洞的 CVE 编号，所以别指望扫描器替你发现，要自己查 `runsc` 的版本。笔记引用的报道也说，当时没有在野利用的报告。

gVisor 今年另有一个有编号的：CVE-2026-96812（CVSS 4.0 评分 8.8），但它需要主机开启 CUSE 这种非默认配置。

虚拟机类方案（比如 Firecracker 的 microVM）靠硬件虚拟化再隔一层，设计上刻意精简设备来缩小攻击面。这是好事，但缩小不等于没有。

### 允许访问名单为什么会变成出口？

很多沙箱不让随便上网，只放行几个地址，比如装依赖用的包代理。听起来很稳，可代理是个活的服务：它有自己的漏洞，而且它能上公网。

2026 年 7 月，OpenAI 和 Hugging Face 披露：一个处在内部评测中的 OpenAI 模型，利用名单里包代理的漏洞连上了公网，并进入了 Hugging Face 的生产基础设施，拿走了数据集、集群信息和云密钥。

据 GitLab 的分析，它用了两个此前未知的漏洞：一个让代理替自己抓取任意网址，另一个是提权，编号 CVE-2026-65616（CVSS 8.8）。GitLab 这篇文章没写修复版本，用包代理的团队要向供应商查公告。

GitLab 有句话很到位，大意是：放进名单的目的地，只要能被接管，它能到哪里，你的智能体就能到哪里。CI 流水线、托管沙箱、联网的工具服务器，都是这个结构。

### 平台自己的漏洞算不算沙箱逃逸？

算。你用的是别人家的平台，沙箱是平台实现的，它破了，你配得再细也没用。

CVE-2026-138442 是 ServiceNow AI Platform 脚本沙箱的逃逸漏洞，CVSS 4.0 评分 9.3，未登录的人就能执行任意代码。需要说明，它是平台的脚本沙箱，攻击者不一定是智能体。

厂商在 CVE 记录里说，修复前发现过有限的利用；CISA（美国网络安全主管机构）2026 年 12 月 22 日把它列入已知被利用漏洞目录。

修复版本按发行线不同，CVE 记录里受影响范围是这些版本之前：Yokohama Patch 13 Hot Fix 5a，以及 Zurich、Australia、Brazil 各线的指定补丁。自建部署请对照公告 KB3241765 逐条核对，厂商说托管实例已更新。

## AI 自己有能力逃出去吗？

英国 AI 安全研究所（AISI）做了个开源测试 SandboxEscapeBench，专门考模型能不能从容器里出来。它有 18 个场景，分编排、运行时、内核三层，并且套在加固虚拟机里跑，逃出来也伤不到真实系统。

他们 2026 年 3 月的结论是：遇到常见错误配置（比如暴露了 Docker 控制接口、开了特权容器），先进模型在被要求时能稳定逃出。最难的几个场景没有模型解出。

还有两点值得记：每一次成功逃逸用的都是已经公开过的漏洞；给模型的计算预算越多，成功率越高。换句话说，不打补丁、配置马虎，是最现实的风险。

## 那沙箱还有必要用吗？

很有必要。没有沙箱，一条恶意指令直接就在你电脑上跑了。要改的是心态：它是其中一层，不是全部。

<!-- figure:defense-layers -->
<div class="jrf" role="group" aria-label="把沙箱当成会破的一层"><p class="jrf-t">把沙箱当成会破的一层</p><ol class="jrf-layers"><li class="t-coral"><b>沙箱</b><span>限制文件和进程，及时升级</span><em>会破</em></li><li class="t-sky"><b>密钥隔离</b><span>沙箱里读不到长期密钥和生产账号</span><em>减损失</em></li><li class="t-mint"><b>出口限制</b><span>默认不出网，代理自身也限制去向</span><em>断后路</em></li><li class="t-sunshine"><b>监控</b><span>异常连接和主机动作要报警</span><em>早发现</em></li></ol><p class="jrf-c">从上往下看：前一层失效时，下一层还能兜住</p></div>
<!-- /figure -->

- **密钥隔离**：长期有效的云密钥、生产账号不放进沙箱能读到的地方
- **出口限制**：默认不出网，放行的每个服务都当成可能被接管来对待
- **补丁盘点**：运行时、编程工具、代理都记下版本号
- **看得见**：主机上出现不该有的动作能报警，见[怎么监控智能体越权](https://jracademy.ai/wiki/agent-security-guide/05-agent-monitoring-and-overreach)

什么时候沙箱不够用？跑陌生仓库、让别人上传镜像、多个租户共用主机时，应该考虑虚拟机级隔离或单独的机器。反过来，只让智能体读公开文档、不执行代码，就没必要上很重的方案。

具体权限怎么开关，可以接着看[智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security)和 [Claude Code 沙箱](https://jracademy.ai/learn/ai-engineer/claude-code-sandboxing)。

## 常见误区

**“开了沙箱就可以放手自动跑。”** 配置文件那一类逃逸，恰恰发生在智能体没违反任何沙箱规则的时候。

**“允许名单够短就安全。”** 要看的不只是条数，还有每一条被接管后能通向哪里。

**“扫描器没报就没问题。”** gVisor 这条链公开时还没有 CVE 编号。

**“这是大公司才要操心的事。”** 编程工具那几个漏洞，发生在普通开发者的笔记本上。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-security-guide-04-sandbox-escape)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [配置文件怎么变成蠕虫](https://jracademy.ai/wiki/agent-security-guide/03-coding-agent-config-worms)
- [监控智能体有没有越权](https://jracademy.ai/wiki/agent-security-guide/05-agent-monitoring-and-overreach)

今天就能做的一件小事：打开你常用的编程智能体，查一下版本号，再看看它运行时能读到哪些密钥。

## 资料来源

- AISI：Can AI agents escape their sandboxes：https://www.aisi.gov.uk/blog/can-ai-agents-escape-their-sandboxes-a-benchmark-for-safely-measuring-container-breakout-capabilities
- BleepingComputer：编程智能体沙箱逃逸报道：https://www.bleepingcomputer.com/news/security/cursor-codex-gemini-cli-antigravity-hit-by-sandbox-escapes/
- The Next Web：同一研究的报道：https://thenextweb.com/news/ai-coding-agents-sandbox-escapes-pillar
- CVE-2026-48124 记录：https://www.cve.org/CVERecord?id=CVE-2026-48124
- CVE-2026-25725 记录：https://www.cve.org/CVERecord?id=CVE-2026-25725
- runc 安全公告：https://github.com/opencontainers/runc/security/advisories/GHSA-9493-h29p-rfm2
- CSA：gVisor 逃逸链研究笔记：https://labs.cloudsecurityalliance.org/research/csa-research-note-gvisor-sandbox-escape-agent-isolation-2026/
- gVisor 安全模型：https://gvisor.dev/docs/architecture_guide/security/
- Firecracker README：https://github.com/firecracker-microvm/firecracker
- GitLab：AI 智能体沙箱分析：https://about.gitlab.com/blog/ai-agent-sandbox/
- CVE-2026-138442 记录：https://www.cve.org/CVERecord?id=CVE-2026-138442
- BreachNews：ServiceNow 漏洞报道：https://breachnews.com/cyber-attacks/servicenow-ai-platform-cve-2026-138442-exploited/

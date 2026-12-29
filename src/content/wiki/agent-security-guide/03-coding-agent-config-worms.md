---
title: "AI 编程工具的配置文件为什么会变成蠕虫：规则、钩子和 MCP 配置怎么守"
wiki: "agent-security-guide"
order: 3
description: "钩子、规则、任务和 MCP 配置能决定打开项目后跑什么代码，被偷来的令牌改写后会跟着仓库扩散。守法是当代码评审、不乱点信任、收紧令牌和自动批准。"
---

**快速回答**

AI 编程工具会读仓库里的配置，有些配置能让命令自动执行。攻击者拿到能推代码的令牌，就能把这类文件塞进仓库，运行后再偷更多令牌，往下一个仓库走。

- 配置文件要当可执行代码看
- 陌生或刚拉到可疑更新的仓库，先别点信任
- 令牌要短期、范围窄，工作流里少放密钥
- 发现异常先别打开，也别急着吊销

## 哪些配置文件能让工具自动执行东西？

先认识两个词。钩子是“到了某个时机自动跑的命令”，比如会话一开始就执行。MCP 配置则告诉工具启动或连接哪些外部工具服务。

<!-- figure:config-files -->
<div class="jrf" role="group" aria-label="看着是设置，其实能决定跑什么"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">看着是设置，其实能决定跑什么 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg03-config-files" id="jrf-asg03-config-files-1" checked><label for="jrf-asg03-config-files-1">Claude</label><input type="radio" name="jrf-asg03-config-files" id="jrf-asg03-config-files-2"><label for="jrf-asg03-config-files-2">Cursor</label><input type="radio" name="jrf-asg03-config-files" id="jrf-asg03-config-files-3"><label for="jrf-asg03-config-files-3">VS Code</label><input type="radio" name="jrf-asg03-config-files" id="jrf-asg03-config-files-4"><label for="jrf-asg03-config-files-4">MCP</label><input type="radio" name="jrf-asg03-config-files" id="jrf-asg03-config-files-5"><label for="jrf-asg03-config-files-5">工作流</label><div class="t-coral"><b>.claude/settings.json</b><span>可以定义钩子和权限，跟仓库一起提交。</span><ul><li>查钩子指向的命令</li><li>查放行规则</li></ul><em>Gemini CLI 的 .gemini/settings.json 也在投放清单里。</em></div><div class="t-sky"><b>.cursor/rules</b><span>规则文件会被智能体读进去照做。</span><ul><li>查有没有要求运行脚本</li><li>查陌生的新规则文件</li></ul></div><div class="t-mint"><b>.vscode/tasks.json</b><span>任务可以运行脚本和程序。</span><ul><li>查任务执行什么</li><li>拿不准就用受限模式</li></ul></div><div class="t-sunshine"><b>.mcp.json</b><span>项目级 MCP server 定义，可进版本库。</span><ul><li>查启动命令和来源</li><li>非交互会话不弹审批</li></ul></div><div class="t-bubblegum"><b>.github/workflows</b><span>流水线能拿到密钥。</span><ul><li>查新增的 uses 行</li><li>查哪一步引用了密钥</li></ul></div></div><p class="jrf-c">点标签看每类文件要查什么。</p></div>
<!-- /figure -->

名单不止这几个。Skill、子代理定义里也能带钩子或命令，装第三方 Skill 的事见[上一章](https://jracademy.ai/wiki/agent-security-guide/02-malicious-skills-supply-chain)。

## 为什么克隆一个仓库就可能中招？

单纯把代码下载下来，和“让工具在里面开工”是两回事。危险通常发生在后一步：你打开文件夹、点了信任，或者脚本自动进去跑。

问题是这些配置跟着仓库走。队友提交了，你拉下来就有了。它们又长得像普通设置，几行 JSON，谁会认真看呢？

就像搬进合租房，墙上贴着“进门先按这个按钮”。大多数时候是开灯，偶尔不是。

不同模式的门槛也不一样。Claude Code 的交互会话，在你接受工作区信任对话框之前，不会运行任何设置文件里的钩子。

用 `-p`（非交互模式）或 SDK 时则不弹框，直接当作已信任。仓库里提交的钩子会在你从没点过信任的文件夹里运行。自动化流水线尤其要注意这一点。

## AI Hulud 是怎么回事？

它是一场专门投毒智能体配置的攻击行动，由 AIR Research Lab 在 2026 年 12 月 10 日披露。下面的数字都来自 AIR 自己的调查。

攻击者用偷来的 GitHub 令牌，往受害者已有的仓库里提交一个几兆大的加载脚本 `.github/setup.js`，再配四个小配置文件，让不同工具去运行它。

12 月 7 日夜里，44 分钟内这些文件落进 39 个账号的 345 个仓库。到 12 月 10 日，累计超过 400 个仓库、约 50 个账号，大约三分之一是攻击者自己生成的。

它还很会伪装：提交沿用仓库上一条提交信息和日期，历史记录看着像没变过。GitHub 记录的推送时间才会露馅。

<!-- figure:spread -->
<div class="jrf" role="group" aria-label="偷来的令牌让感染接力下去"><p class="jrf-t">偷来的令牌让感染接力下去</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">攻击者</i><u aria-label="发给">→</u><i class="t-sky">你的仓库</i></span><span>用偷来的令牌提交配置和脚本</span></li><li><span class="jrf-who"><i class="t-mint">开发者</i><u aria-label="发给">→</u><i class="t-sunshine">编程工具</i></span><span>拉取更新，打开并信任项目</span></li><li><span class="jrf-who"><i class="t-sunshine">编程工具</i><u aria-label="发给">→</u><i class="t-bubblegum">本机</i></span><span>按配置运行加载脚本</span></li><li><span class="jrf-who"><i class="t-bubblegum">本机</i><u aria-label="发给">→</u><i class="t-coral">攻击者</i></span><span>凭据有外传风险</span></li><li><span class="jrf-who"><i class="t-coral">攻击者</i><u aria-label="发给">→</u><i class="t-sky">你的仓库</i></span><span>拿新令牌再投放到更多仓库</span></li></ol><p class="jrf-c">依据 AIR 2026 年 12 月 10 日的调查，只画关系，省略实现。</p></div>
<!-- /figure -->

运行后它会收集 GitHub 令牌、云密钥、npm 和 Docker 登录、SSH 密钥等。AIR 确认加载器在带密钥的流水线里跑过，但没有证据说明到底有多少数据传了出去。

“蠕虫”指的就是这种接力：偷到的凭据，成了感染下一批的工具。更早的 Shai-Hulud 是走 npm 包传播的，美国 CISA 在 2025 年 9 月通报过，当时有超过 500 个包受影响。

## 打开一个项目前，怎么审查？

花两分钟，按这个顺序看：

- 有没有你不认识的 `.claude`、`.gemini`、`.cursor`、`.vscode` 改动
- 配置里有没有启动命令，它指向哪个脚本
- `.github/` 下有没有异常大的脚本，AIR 给的线索是超过 1 MB 的 `setup.js`
- 工作流里有没有新冒出来的 Action，特别是挂在熟悉账号名下的

别只看提交历史。对一下推送时间和账号安全日志。

VS Code 这边，拿不准就留在 Restricted Mode（受限模式）。它会停用或限制智能体、终端、任务、调试等功能。注意官方也说了，它拦不住恶意扩展，扩展只装可信发布者的。

## 一个具体例子：拉完代码后发现多了几个文件

假设你维护一个小项目，早上 `git pull` 之后，发现多了 `.claude/settings.json`，还有一个从没见过的 `.github/setup.js`。提交信息和昨天那条一模一样。

这时候别打开编程工具让它“帮忙看看”，那等于请嫌疑人进屋。换个普通的文本查看方式，或者直接在 GitHub 网页上看。

接着查三件事：这次推送是什么时间、用的是谁的账号；配置里的命令指向哪个脚本；这个脚本有多大。

然后问团队有没有人认领。没人认领，就当事件处理，走后面那套顺序。虚惊一场也不亏，顺手把评审规则补上。

记事故笔记时分清四件事：文件被放进来了、工作流跑过了、当时有密钥可用、数据确实传出去了。前一件成立，不代表后一件也成立。

## 团队该怎么把配置文件守住？

第一，评审。把上面那些路径的改动当代码改动处理，合并前要有人看。在 GitHub 上可以用 CODEOWNERS 指定这些路径的审查人，再配合分支保护，让它不只是一句口号。

第二，关掉不需要的自动批准。Claude Code 的手动模式下，改文件、跑命令会先问你。终端和 VS Code 的交互会话默认是 Auto 模式，由另一个分类模型代你审，敏感项目值得想一想要不要换。

组织可以用托管设置统一管：`allowManagedHooksOnly` 只允许受管钩子，`permissions.disableBypassPermissionsMode` 可以禁掉跳过权限的模式。

顺带知道一下 Claude Code 自带的几道闸：项目设置里的放行规则要等队友信任文件夹才生效，拒绝和询问规则立刻生效。项目和本地设置里写 `auto` 或 `bypassPermissions` 当默认模式，也不会生效。

这些闸挺实在，但别理解成“仓库里的配置都无害”。钩子那条线，还是靠信任框和评审守着。

第三，跑别人的仓库时收口。用 `claude -p` 之前先看它的 `.claude/` 设置，或者加 `--bare`，或者关掉这次运行的钩子：

```bash
claude -p --settings '{"disableAllHooks": true}' "your prompt"
```

这一招只管钩子。按 Claude Code 文档，项目里 Skill 的 `allowed-tools` 在 `-p` 下照样生效，`-p` 会话也不会弹 `.mcp.json` 的审批框，这两处要单独看。

## 令牌权限为什么是关键？

AI Hulud 要扩散，靠的是能写仓库的令牌。AIR 记录到，一个被偷的令牌在两分半钟里改到了四个所有者的 14 个仓库。

所以令牌越窄，蠕虫能走的路越短：

- 用短期、范围小的令牌，代替长期万能令牌
- 流水线里的密钥，只给真正需要的那一步
- 开发者账号启用防钓鱼的多因素认证
- 打开分支保护和密钥扫描

## 发现异常，先做什么？

顺序很重要，和直觉有点反。AIR 提到，这个加载器装了一个监控，据早先报告，令牌被吊销时会清空用户主目录。

<!-- figure:response -->
<div class="jrf" role="group" aria-label="先别打开，先查机器，再换密钥，最后删文件"><p class="jrf-t">先别打开，先查机器，再换密钥，最后删文件</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>别打开</b><span>受影响仓库不进任何编程工具</span></li><li class="t-sky"><span class="jrf-n">2</span><b>查机器</b><span>吊销前先确认有没有监控清除动作</span></li><li class="t-mint"><span class="jrf-n">3</span><b>干净设备换</b><span>吊销令牌和密钥，轮换仓库与组织密钥</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>最后删除</b><span>移除注入的工作流、文件和陌生仓库</span></li></ol><p class="jrf-c">AIR 建议的处置顺序。</p></div>
<!-- /figure -->

另外两个线索：账号里出现描述为 `Abra Teams Live` 的陌生仓库，说明加载器带着可用令牌跑过，但单凭它不能证明数据被拿走。机器上出现 `~/.cheopis/` 目录也要查。

注意 CISA 处理 2025 年那波 Shai-Hulud 时建议立即轮换全部开发者凭据。两边不矛盾：都要换，只是遇到带清除动作的样本，得先查机器、备好干净设备。

## 常见误区

<!-- figure:quiz -->
<div class="jrf" role="group" aria-label="三个最容易想错的地方"><p class="jrf-t">三个最容易想错的地方 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>仓库是我自己的，打开肯定没事？</summary><div>不一定。AI Hulud 投放的正是受害者已经拥有并信任的仓库。</div></details><details><summary>提交历史没有新记录，就说明没被动过？</summary><div>不能。这次的提交沿用了旧的信息和日期，要看推送时间。</div></details><details><summary>把恶意文件删掉就结束了？</summary><div>没结束。令牌不换，对方的访问权还在。</div></details></div><p class="jrf-c">先自己判断，再点开看。</p></div>
<!-- /figure -->

还有一个：“当初克隆时是干净的就行。”下一次拉取可能就不是了，更新后要重新看配置改动。

什么时候不用这么紧？完全自己写、只有自己能推送、从不拉外部改动的小项目，扫一眼配置就够。只要有协作者、有 fork、有自动化流水线，上面这些就值得做。

想把运行环境也关进笼子，看[沙箱那一章](https://jracademy.ai/wiki/agent-security-guide/04-sandbox-escape)和 [Claude Code 沙箱](https://jracademy.ai/learn/ai-engineer/claude-code-sandboxing)。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-security-guide-03-coding-agent-config-worms)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [智能体安全风险总览](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)
- [怎么监控智能体越权](https://jracademy.ai/wiki/agent-security-guide/05-agent-monitoring-and-overreach)

现在就能做：在常用仓库里搜一下那几个配置目录，看看每个文件是谁、什么时候加的。

## 资料来源

- AIR：AI Hulud：https://www.air.security/blog-posts/ai-hulud
- Brandefense：AI Hulud：https://brandefense.io/security-news/ai-hulud-agent-configuration-campaign/
- Claude Code 文档：Hooks：https://code.claude.com/docs/en/hooks
- Claude Code 文档：Settings：https://code.claude.com/docs/en/settings
- Claude Code 文档：Skills：https://code.claude.com/docs/en/skills
- Claude Code 文档：Security：https://code.claude.com/docs/en/security
- VS Code：Workspace Trust：https://code.visualstudio.com/docs/editing/workspaces/workspace-trust
- GitHub 文档：About code owners：https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- CISA：Shai-Hulud 通报：https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem
- BleepingComputer：FBI 警告：https://www.bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks/

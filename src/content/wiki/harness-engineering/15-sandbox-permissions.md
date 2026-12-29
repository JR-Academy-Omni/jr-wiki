---
title: "智能体沙箱和权限怎么设？能做什么、什么要问"
wiki: "harness-engineering"
order: 15
description: "智能体沙箱是什么、和审批弹窗怎么分工，为什么文件和网络要一起隔、密钥不能进沙箱，命令白名单为什么不够。附 Claude Code 与 Codex 的配置和三档建议。"
---

让智能体在你电脑上跑命令，心里多少有点发毛吧。每条都弹窗确认，你点到后面手比脑子快；干脆全部放行，又怕它哪天把不该删的删了，把不该发的发出去了。

出路是先给它划个圈。圈里随便干，出圈才来问你。这个圈就是沙箱。

## 智能体沙箱是什么

沙箱是操作系统给正在运行的程序加的一组限制：能改哪些文件，能连哪些网站。智能体发出的命令在里面跑，它启动的子进程也一起受限。越界的操作会直接失败，跟模型怎么想没关系。

它和审批是两回事。[Codex 的沙箱文档](https://learn.chatgpt.com/docs/sandboxing)把分工讲得很清楚：沙箱限定智能体自己能做什么，审批策略决定什么时候要先征得同意。打个比方，沙箱是院墙，审批是门卫。只有门卫没有墙，人可以从旁边绕进去；只有墙没有门卫，想办正事出不去。

<!-- fig:15-sandbox -->
<figure class="hxf"><style>
.hxf{margin:28px 0;padding:16px 12px;border:1px solid var(--jc-hairline,#efe8da);border-radius:20px;background:var(--jc-canvas,#fffef7);color:var(--jc-ink,#1f1b2d)}
.hxf svg{display:block;width:100%;max-width:560px;height:auto;margin:0 auto}
.hxf svg text{font-family:inherit;fill:var(--jc-ink,#1f1b2d)}
.hxf .s{fill:var(--jc-slate,#6b6478)}
.hxf .b{font-weight:650}
.hxf .plain{fill:var(--jc-canvas-pure,#fff);stroke:var(--jc-slate,#6b6478)}
.hxf .coral{fill:var(--jc-wash-coral,#ffefe9);stroke:var(--jc-coral,#ff7a66)}
.hxf .sky{fill:var(--jc-wash-sky,#e8f2ff);stroke:var(--jc-sky,#5daeff)}
.hxf .mint{fill:var(--jc-wash-mint,#dcf6ec);stroke:var(--jc-mint,#3dd9a9)}
.hxf .sun{fill:var(--jc-wash-sunshine,#fff7d6);stroke:var(--jc-sunshine,#ffd43b)}
.hxf .dash{fill:none;stroke:var(--jc-slate,#6b6478);stroke-dasharray:5 5}
.hxf .f-coral{fill:var(--jc-coral,#ff7a66)}.hxf .f-sky{fill:var(--jc-sky,#5daeff)}.hxf .f-mint{fill:var(--jc-mint,#3dd9a9)}.hxf .f-sun{fill:var(--jc-sunshine,#ffd43b)}.hxf .f-line{fill:var(--jc-hairline,#efe8da)}
.hxf .ln{fill:none;stroke:var(--jc-slate,#6b6478);stroke-width:1.8;stroke-linecap:round}
.hxf .hd{fill:var(--jc-slate,#6b6478)}
.hxf figcaption{max-width:560px;margin:0 auto;padding-top:12px;font-size:13px;line-height:1.7;color:var(--jc-slate,#6b6478)}
.hxf-t{position:relative;display:flex;flex-wrap:wrap;gap:8px;margin:0 auto 14px;max-width:560px}
.hxf-t>input{position:absolute;opacity:0;width:1px;height:1px}
.hxf-t>label{padding:9px 14px;border:1px solid var(--jc-slate,#6b6478);border-radius:999px;font-size:14px;line-height:1.4;cursor:pointer;background:var(--jc-canvas-pure,#fff)}
.hxf-t>input:checked+label{background:var(--jc-ink,#1f1b2d);color:var(--jc-canvas-pure,#fff);border-color:var(--jc-ink,#1f1b2d)}
.hxf-t>input:focus-visible+label{outline:3px solid var(--jc-focus,#2563d6);outline-offset:2px}
.hxf-p{display:none;flex-basis:100%;order:9;margin-top:6px}
.hxf-p>.n{margin:10px 0 0;font-size:14px;line-height:1.75}
@media(max-width:600px){.hxf{margin:28px -14px;padding:14px 6px}.hxf figcaption,.hxf-p>.n,.hxf-t{padding-left:8px;padding-right:8px}.hxf-p{margin-left:-8px;margin-right:-8px}}
.hxf-t>input:nth-of-type(1):checked~.hxf-p:nth-of-type(1){display:block}
.hxf-t>input:nth-of-type(2):checked~.hxf-p:nth-of-type(2){display:block}
.hxf-t>input:nth-of-type(3):checked~.hxf-p:nth-of-type(3){display:block}
.hxf-t>input:nth-of-type(4):checked~.hxf-p:nth-of-type(4){display:block}
.hxf-t>input:nth-of-type(5):checked~.hxf-p:nth-of-type(5){display:block}
.hxf-t>input:nth-of-type(6):checked~.hxf-p:nth-of-type(6){display:block}
.hxf-t>input:nth-of-type(7):checked~.hxf-p:nth-of-type(7){display:block}
.hxf-t>input:nth-of-type(8):checked~.hxf-p:nth-of-type(8){display:block}
</style><div class="hxf-t"><input type="radio" name="hxf-sandbox" id="hxf-sandbox-1" checked><label for="hxf-sandbox-1">跑测试</label><input type="radio" name="hxf-sandbox" id="hxf-sandbox-2"><label for="hxf-sandbox-2">装依赖</label><input type="radio" name="hxf-sandbox" id="hxf-sandbox-3"><label for="hxf-sandbox-3">读密钥</label><div class="hxf-p"><svg viewBox="0 0 360 286" role="img" aria-label="在项目目录里跑测试，直接放行"><rect x="8" y="8" width="344" height="206" rx="18" class="plain" stroke-width="1.6"/><text x="180" y="30" font-size="13" text-anchor="middle" class="s">你的电脑：密钥、别的项目、整个网络</text><rect x="28" y="42" width="304" height="158" rx="16" class="sun" stroke-width="1.6"/><text x="180" y="64" font-size="13" text-anchor="middle" class="s">可以申请：额外网站、别的目录</text><rect x="52" y="76" width="256" height="110" rx="14" class="mint" stroke-width="1.6"/><text x="180" y="98" font-size="13" text-anchor="middle" class="s">沙箱里：项目目录、测试命令</text><rect x="110" y="112" width="140" height="40" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="137.04" font-size="14" text-anchor="middle" class="b">智能体的命令</text><rect x="14" y="228" width="332" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="247.79" font-size="14" text-anchor="middle" class="b">直接放行</text><text x="180" y="266.29" font-size="13.5" text-anchor="middle" class="s">文件和网络都没出圈</text><path d="M180 152L180 172" class="ln"/><path d="M180 178L175.0 170.0L185.0 170.0Z" class="hd"/></svg><p class="n">动作完全在圈里，不用问人。日常大部分操作都该落在这里。</p></div><div class="hxf-p"><svg viewBox="0 0 360 286" role="img" aria-label="安装依赖要连外网，先停下来问"><rect x="8" y="8" width="344" height="206" rx="18" class="plain" stroke-width="1.6"/><text x="180" y="30" font-size="13" text-anchor="middle" class="s">你的电脑：密钥、别的项目、整个网络</text><rect x="28" y="42" width="304" height="158" rx="16" class="sun" stroke-width="1.6"/><text x="180" y="64" font-size="13" text-anchor="middle" class="s">可以申请：额外网站、别的目录</text><rect x="52" y="76" width="256" height="110" rx="14" class="mint" stroke-width="1.6"/><text x="180" y="98" font-size="13" text-anchor="middle" class="s">沙箱里：项目目录、测试命令</text><rect x="110" y="112" width="140" height="40" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="137.04" font-size="14" text-anchor="middle" class="b">智能体的命令</text><rect x="14" y="228" width="332" height="48" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="247.79" font-size="14" text-anchor="middle" class="b">停下来问</text><text x="180" y="266.29" font-size="13.5" text-anchor="middle" class="s">要连包管理网站，说明原因</text><path d="M250 132L314 132" class="ln"/><path d="M320 132L312.0 137.0L312.0 127.0Z" class="hd"/></svg><p class="n">要出圈就申请。可以把常用的包管理网站加进允许名单，其他网站照样拦。</p></div><div class="hxf-p"><svg viewBox="0 0 360 286" role="img" aria-label="读取用户目录下的密钥，配好禁止规则后被拦住"><rect x="8" y="8" width="344" height="206" rx="18" class="plain" stroke-width="1.6"/><text x="180" y="30" font-size="13" text-anchor="middle" class="s">你的电脑：密钥、别的项目、整个网络</text><rect x="28" y="42" width="304" height="158" rx="16" class="sun" stroke-width="1.6"/><text x="180" y="64" font-size="13" text-anchor="middle" class="s">可以申请：额外网站、别的目录</text><rect x="52" y="76" width="256" height="110" rx="14" class="mint" stroke-width="1.6"/><text x="180" y="98" font-size="13" text-anchor="middle" class="s">沙箱里：项目目录、测试命令</text><rect x="110" y="112" width="140" height="40" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="137.04" font-size="14" text-anchor="middle" class="b">智能体的命令</text><rect x="14" y="228" width="332" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="247.79" font-size="14" text-anchor="middle" class="b">配了禁止规则才拦得住</text><text x="180" y="266.29" font-size="13.5" text-anchor="middle" class="s">密钥目录问也不给</text><path d="M250 132L324 132" class="ln"/><path d="M330 132L322.0 137.0L322.0 127.0Z" class="hd"/><path d="M332 124L348 140M348 124L332 140" stroke="var(--jc-coral-deep,#c63d29)" stroke-width="4" stroke-linecap="round" fill="none"/></svg><p class="n">默认的读取范围往往很宽，密钥目录要自己加进禁止名单。最稳的是密钥根本不放在这台机器上。</p></div></div><figcaption>由内到外三层。沙箱管能不能，审批管要不要问。</figcaption></figure>

图里是由内到外三层。最里面放日常操作，比如在项目目录里跑测试，直接放行。中间一层是可以申请的，比如安装依赖要连外网，停下来说明原因。最外层是密钥这类东西，问也不给。注意最后这条通常要你自己配出来，下面会讲。

## 为什么文件和网络都要隔

Anthropic 在[介绍 Claude Code 沙箱的文章](https://www.anthropic.com/engineering/claude-code-sandboxing)里解释过：只隔文件不隔网络，被骗的智能体可以把读到的 SSH 密钥传出去；只隔网络不隔文件，它可能改掉系统里的东西，从圈里爬出来再联网。两道要一起上。

同一篇文章提到，他们内部使用时，沙箱让权限弹窗减少了 84%。这是 Anthropic 自己内部的数字，你的项目不一定是这个比例。方向倒是好理解：圈划好了，大部分小事就不用问。

弹窗少了还有个安全上的好处。一天点几十次“同意”的人，第几十次多半没在看。怎么只在要紧处停下来，见[人工确认的设计](/wiki/harness-engineering/16-human-in-the-loop)。

## Claude Code 和 Codex 现在怎么做

下面按截至 2026 年 12 月的官方文档说。两家默认值差别不小，别凭印象。

**Claude Code** 的 [Bash 沙箱](https://code.claude.com/docs/en/sandboxing)默认是关的，敲 `/sandbox` 打开，支持 macOS、Linux 和 WSL2。打开后命令默认能写启动目录和它自己的临时目录，连没放行过的网站时可能会问你。有三点很容易想当然：

- 读权限很宽，很多凭证文件默认读得到，要自己禁
- 它只管 shell 命令。内置的读写文件工具、钩子、本地 MCP 服务都在沙箱外
- 文档明确说它不是安全边界，命令可以申请到沙箱外重跑，要真隔离得用容器或虚拟机

**Codex** 在本地默认用操作系统级沙箱，`workspace-write` 模式下能改工作区里的文件，网络默认关闭。[OpenAI 讲 Codex 沙箱的文章](https://openai.com/index/inside-the-codex-sandbox/)提到，工作区里的 `.git` 和 `.codex` 仍是只读；读取范围同样很宽，机器上别处带密钥的配置文件可能读得到。

日常开发的写法，放在 `config.toml`：

```toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"

[sandbox_workspace_write]
network_access = false
```

Claude Code 这边用权限规则补上，放在 `.claude/settings.json`：

```json
{
  "permissions": {
    "allow": ["Bash(npm test)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Read(~/.ssh/**)"]
  }
}
```

[权限文档](https://code.claude.com/docs/en/permissions)里规则按 deny、ask、allow 的顺序判断，先匹配到的算数。所以一条宽的 deny，没法靠更细的 allow 开口子。另外留意一下：在自动批准的 auto 模式里，范围过宽、等于能执行任意代码的放行规则会被暂时丢掉，像 `Bash(npm test)` 这种窄规则保留。

## 命令白名单为什么不够

很多人第一反应是列个“安全命令清单”。问题在于，清单看的是命令长什么样，管不到命令跑起来干什么。

`npm test` 看着人畜无害吧。可测试文件是智能体能改的，测试里写什么，跑的时候就执行什么。能写代码又能跑测试，就等于能执行任意代码。

换个写法也能绕。同一份权限文档列得很直白：拦了 `Bash(rm *)`，`/bin/rm` 和 `bash -c 'rm -rf build/'` 就不归这条管了。`Read` 的 deny 规则也一样，一个自己打开文件的 Python 脚本可以绕过去。

所以白名单只用来减少打扰。真正的底线交给操作系统的沙箱，或者容器、虚拟机。

## 密钥怎么放

原则一句话：沙箱里不放密钥。模型读得到的东西，被提示词注入（外部内容里夹带指令骗模型）之后就可能泄出去。

Anthropic 在 [Managed Agents 的设计文章](https://www.anthropic.com/engineering/managed-agents)里给了两种做法。一种是把凭证和资源绑好：初始化时用令牌把仓库拉下来，之后推送拉取照常用，智能体从头到尾摸不到令牌。另一种是把令牌存在沙箱外的保险库里，由代理代为调用第三方服务。

自己搭的话，照这个思路：需要凭证的动作做成工具，工具在沙箱外拿着密钥执行，只把结果返回给模型。更系统的防法见[提示词注入防护](/wiki/harness-engineering/26-prompt-injection-agent-security)。

## 三档配置怎么选

| 场景 | 文件和网络 | 审批 |
|---|---|---|
| 看陌生代码 | 只读，不联网 | 改和跑都问 |
| 日常开发 | 只写项目，默认断网 | 出圈才问 |
| 无人值守 | 容器里跑，网络白名单 | 高危动作仍要人 |

第一档在 Codex 里是 `codex --sandbox read-only --ask-for-approval on-request`。陌生仓库尤其要小心，里面的配置和脚本都可能动手脚。

第三档别图省事直接开全权限跑在自己电脑上。给它一台坏了也不心疼的机器，里面不放生产凭证，任务做完就丢。想在工具调用前后再加自己的检查，可以用[钩子](/wiki/harness-engineering/17-agent-hooks)，动手实现见[权限和收工检查教程](/wiki/harness-engineering/30-harness-permissions-hooks-tutorial)。

## 什么时候可以简单点，有哪些坑

智能体只调用几个只读接口、根本不执行代码时，不用搭操作系统沙箱，把接口权限收窄就够了。

常见误区有这么几个。以为装了工具就自带沙箱，其实有的默认没开。以为沙箱开了就万事大吉，可圈里的文件照样能被改坏，版本控制还得有。以为 `node_modules` 这种目录无关紧要，OpenAI 那篇文章就提醒过，里面被塞了恶意代码，`git status` 可能看不出来，而你的编辑器在沙箱外运行它。

## 今天就能做的一件事

在你常用的智能体里，让它跑一句读取用户目录下某个无关紧要文件的命令，比如先建一个 `~/sandbox-check.txt` 再让它 `cat`。要是没拦没问就读出来了，说明项目外的文件它也看得见，赶紧把密钥目录加进禁止清单。

想系统补这块，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F15-sandbox-permissions)，记录学到哪一节，接着学免费的 AI 工程师内容。还没想好从哪开始，看看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Codex：Sandboxing](https://learn.chatgpt.com/docs/sandboxing)：查三种沙箱模式和两种审批策略。
- [Codex：Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security)：配置网络访问和域名规则。
- [Claude Code：Bash sandboxing](https://code.claude.com/docs/en/sandboxing)：看默认能写什么、读什么、哪些在圈外。
- [Claude Code：Permissions](https://code.claude.com/docs/en/permissions)：查规则语法和匹配不到的情况。
- [Making Claude Code safer with sandboxing](https://www.anthropic.com/engineering/claude-code-sandboxing)：理解文件和网络隔离为什么要一起做。
- [Inside the Codex sandbox](https://openai.com/index/inside-the-codex-sandbox/)：看默认边界背后的取舍。

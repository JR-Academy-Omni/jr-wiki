---
title: "Codex 怎么配置？AGENTS.md、沙箱、规则和钩子一步步来"
wiki: "harness-engineering"
order: 38
description: "按 AGENTS.md、沙箱和审批、命令规则、钩子、技能五步给仓库配 Codex，每步给文件位置、可照抄的内容和确认办法，并讲清项目信任。"
---

Codex 装好就能用。麻烦出在后面：它跑测试用错命令，某条 `git push` 你本想先看一眼，你在项目里放了配置它却像没看见。最后这个尤其让人抓狂，原因多半是项目还没被信任。

配置顺序是五步：`AGENTS.md`、沙箱和审批、命令规则、钩子、技能。前两步先做，后面的等真有需要再加。这几样合起来，就是你给 Codex 搭的 harness（模型外面那一整层）。下面照截至 2026 年 12 月的官方文档写，这套文件我们没有实际跑过，每步都附了检查办法。

<!-- fig:38-setup -->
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
</style><svg viewBox="0 0 360 332" role="img" aria-label="Codex 配置五步：项目说明、沙箱和审批、命令规则、钩子、技能，各自的文件位置"><circle cx="28" cy="34" r="17" class="mint" stroke-width="1.6"/><text x="28" y="39" font-size="15" text-anchor="middle" class="b">1</text><rect x="56" y="8" width="296" height="52" rx="12" class="mint" stroke-width="1.6"/><text x="204" y="30.15" font-size="15" text-anchor="middle" class="b">项目说明</text><text x="204" y="48.65" font-size="13.5" text-anchor="middle" class="s">AGENTS.md</text><circle cx="28" cy="98" r="17" class="mint" stroke-width="1.6"/><text x="28" y="103" font-size="15" text-anchor="middle" class="b">2</text><rect x="56" y="72" width="296" height="52" rx="12" class="mint" stroke-width="1.6"/><text x="204" y="94.15" font-size="15" text-anchor="middle" class="b">沙箱和审批</text><text x="204" y="112.65" font-size="13.5" text-anchor="middle" class="s">.codex/config.toml</text><circle cx="28" cy="162" r="17" class="sun" stroke-width="1.6"/><text x="28" y="167" font-size="15" text-anchor="middle" class="b">3</text><rect x="56" y="136" width="296" height="52" rx="12" class="sun" stroke-width="1.6"/><text x="204" y="158.15" font-size="15" text-anchor="middle" class="b">命令规则</text><text x="204" y="176.65" font-size="13.5" text-anchor="middle" class="s">.codex/rules/default.rules</text><circle cx="28" cy="226" r="17" class="sun" stroke-width="1.6"/><text x="28" y="231" font-size="15" text-anchor="middle" class="b">4</text><rect x="56" y="200" width="296" height="52" rx="12" class="sun" stroke-width="1.6"/><text x="204" y="222.15" font-size="15" text-anchor="middle" class="b">钩子</text><text x="204" y="240.65" font-size="13.5" text-anchor="middle" class="s">.codex/hooks.json</text><circle cx="28" cy="290" r="17" class="sun" stroke-width="1.6"/><text x="28" y="295" font-size="15" text-anchor="middle" class="b">5</text><rect x="56" y="264" width="296" height="52" rx="12" class="sun" stroke-width="1.6"/><text x="204" y="286.15" font-size="15" text-anchor="middle" class="b">技能</text><text x="204" y="304.65" font-size="13.5" text-anchor="middle" class="s">.agents/skills/名字/SKILL.md</text></svg><figcaption>绿色两步先做。中间三个 .codex 里的文件，要等项目被信任后才会加载。</figcaption></figure>

图从上到下对应五个位置。放进项目里的话，长这样：

```text
your-repo/
├── AGENTS.md
├── .codex/
│   ├── config.toml
│   ├── rules/default.rules
│   ├── hooks.json
│   └── hooks/tsc.sh
└── .agents/skills/pre-pr-check/SKILL.md
```

注意技能在 `.agents/` 下面，其余在 `.codex/` 下面，很容易放错。

## 这五样各管什么？

`AGENTS.md` 是给模型看的背景，告诉它这个仓库怎么干活。`config.toml` 里的沙箱和审批是硬边界，决定它能碰什么、哪一步要停下来。命令规则是在边界上开的小门或加的锁：某几个命令放行、某几个每次问。钩子是你自己的脚本，到点就跑。技能是打包好的流程，用到才展开。

所以出问题时先判断是哪一类。它用错了命令，改说明；它做了不该做的事，收紧沙箱；它总说做完了其实没过检查，加钩子。别指望往 `AGENTS.md` 里多写一句能当锁用。

## 先解决信任：项目配置为什么没生效？

项目里的 `.codex/` 这一层，包括配置、钩子和规则，只有项目被信任时 Codex 才加载。道理很简单：别人仓库里的钩子是能在你机器上执行的命令。

第一次打开时如果弹出信任提示，看过文件再同意。也可以在你自己的 `~/.codex/config.toml` 里登记：

```toml
[projects."/path/to/your-repo"]
trust_level = "trusted"
```

`AGENTS.md` 放在仓库根目录，不在 `.codex/` 里。用户级的配置、钩子、规则不受项目信任影响。

配置文件有好几层，同一个键写了两处时，看谁更靠近手头的活：受信任项目的 `.codex/config.toml` 盖过你的个人设置，项目里多份时离当前目录最近的那份赢。命令行参数又排在它们前面。觉得某个值没起作用，先想想是不是被另一层改了。

还有些键项目配置改不了，比如换模型服务商、改接口地址、发通知时运行的命令。写进项目文件会被忽略，启动时给一条警告。这类东西放个人配置里。

## 第一步：AGENTS.md 写什么？

放仓库根目录，写它看代码猜不出来的事：

```markdown
# AGENTS.md

## Repository expectations
- Use pnpm, never npm or yarn.
- Run pnpm tsc --noEmit after changing TypeScript files.
- Ask before adding production dependencies.
```

个人通用习惯放 `~/.codex/AGENTS.md`，子目录可以放更具体的一份。CLI 里的 `/init` 能起个草稿，记得删改。

**怎么确认生效**：在仓库根目录运行下面这条，它应该复述出你写的内容。

```bash
codex --ask-for-approval never "Summarize the current instructions."
```

怎么分层、怎么控制长度，见[项目说明怎么写](/wiki/harness-engineering/06-agents-md-claude-md)。

## 第二步：config.toml 里沙箱和审批怎么设？

两个开关分工不同。`sandbox_mode` 决定它技术上能做到什么，`approval_policy` 决定什么时候停下来问你。日常开发放进 `.codex/config.toml`：

```toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"

[sandbox_workspace_write]
network_access = false
```

`workspace-write` 让它在工作区里读写文件、跑命令；要改工作区外的文件或者联网，会来请示。沙箱允许的命令可能直接就跑了，不会逐条问，这点要心里有数。在这个模式下，`.git`、`.agents`、`.codex` 是只读的，它改不了自己的缰绳。

只想让它看看陌生代码，启动时这样：

```bash
codex --sandbox read-only --ask-for-approval on-request
```

老教程里可能出现 `approval_policy = "untrusted"`。这个取值已经停用，留着可能让 Codex 启动不了，删掉。

**怎么确认生效**：用 `/status` 查看哪些目录算在工作区里。然后让它访问一个外网地址，应该先来问你。边界怎么划更稳，见[沙箱和权限](/wiki/harness-engineering/15-sandbox-permissions)。

## 第三步：rules 命令规则怎么写？

规则用来控制哪些命令可以到沙箱外面跑。官方标明这是实验功能，以后可能变。文件放 `.codex/rules/default.rules`：

```python
prefix_rule(
    pattern = ["git", "push"],
    decision = "prompt",
    justification = "Pushing needs a human look",
    match = ["git push origin main"],
    not_match = ["git status"],
)

prefix_rule(
    pattern = ["gh", "repo", "delete"],
    decision = "forbidden",
    justification = "Ask a maintainer to do this in the web UI",
)
```

`pattern` 按参数逐个匹配命令开头。`decision` 有三档：`allow` 放到沙箱外直接跑，`prompt` 每次问，`forbidden` 直接挡。多条命中时取最严的。`decision` 不写就等于 `allow`，别漏。`match` 和 `not_match` 像自带的小测试，规则加载时会核对。

改完重启 Codex。

**怎么确认生效**：有专门的检查命令，不用真的推代码。

```bash
codex execpolicy check --pretty \
  --rules .codex/rules/default.rules \
  -- git push origin main
```

输出是 JSON，能看到最终决定和命中的规则。规则认的是命令开头，换个写法可能就对不上，别把它当防火墙。

## 第四步：hooks.json 怎么配，为什么配了不跑？

钩子是固定时机执行的脚本。挑一个收工检查，`.codex/hooks.json`：

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command":
      "bash \"$(git rev-parse --show-toplevel)/.codex/hooks/tsc.sh\"",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

路径从 Git 根目录算，是官方的建议，因为你可能在子目录启动 Codex。脚本 `.codex/hooks/tsc.sh` 这样写，需要装 `jq`：

```bash
#!/bin/bash
input=$(cat)
if [ "$(echo "$input" | jq -r '.stop_hook_active')" = "true" ]; then
  exit 0
fi
cd "$(git rev-parse --show-toplevel)" || exit 0
pnpm tsc --noEmit 1>&2 || exit 2
```

退出码 2 加 stderr 里的错误，会让 Codex 接着修。`stop_hook_active` 表示这一轮已经被打回过一次，直接放行，免得没完没了。`timeout` 单位是秒，不写的话多数钩子按 600 秒算。

配完它多半不会马上跑。自己加的钩子要先审查并信任，Codex 按内容的哈希记录，改过一个字就要重新信任。

**怎么确认生效**：运行 `/hooks`，查看来源并信任它。再故意留一个类型错误，看它收工时会不会被叫回来。

还有一条：`PreToolUse` 钩子如果出错、超时或输出格式不对，工具可能照样执行。用它做拦截，一定先试一次。更多用法见[智能体钩子](/wiki/harness-engineering/17-agent-hooks)。

## 第五步：技能放哪里？

项目技能放 `.agents/skills/`，个人技能放 `~/.agents/skills/`。`name` 和 `description` 都必填：

```markdown
---
name: pre-pr-check
description: Checks before a pull request. Skip for docs-only edits.
---
1. Run pnpm tsc --noEmit and show the output.
2. Run the tests related to the changed files.
3. List anything you did not verify.
```

有个细节容易踩：Codex CLI 从 0.176.0 起，给模型的初始技能列表默认只有名字和位置，不带描述。所以名字本身要说清它干什么。

**怎么确认生效**：输入 `/skills` 看列表里有没有，或者用 `$pre-pr-check` 直接点名。没出现就重启一次。技能写法见 [Agent Skills 怎么用](/wiki/harness-engineering/09-agent-skills)。

## 团队共用时注意什么？

`AGENTS.md`、`.codex/` 和 `.agents/` 都可以提交进仓库，新同事克隆下来就有同一套做法。但两件事每个人要自己做一次：信任项目，审查并信任钩子。把这两步写进 README，省得别人问“为什么我这里钩子不跑”。

个人偏好别提交。喜欢的模型、回复风格放 `~/.codex/`，不然你的习惯会变成全组的设置。另外，任何配置文件里都别写密钥。

## 什么时候不用配齐？

临时改一个脚本，默认设置加一份短 `AGENTS.md` 足够。规则和钩子都要有人维护，没出过的问题先别防。

常见误区：项目没信任就怀疑语法错了；以为 `rules` 能管住沙箱里的一切操作，官方给它的定位是管出沙箱的命令；同一层里 `hooks.json` 和 `config.toml` 两处都写钩子，结果两份都加载，启动时还会警告。

## 今天就能做的一件事

在仓库根目录写三行 `AGENTS.md`，跑一遍上面那条复述命令。它答得出来，再去动 `config.toml`。

匠人账号可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F38-codex-setup)，登录后能保存学习进度，免费的 AI 工程师内容也在里面接着学。想先知道整条路有多长，看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)：查指令文件的查找和合并顺序。
- [Config basics](https://learn.chatgpt.com/docs/config-file/config-basic)：查配置文件的位置和优先级。
- [Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security)：查沙箱与审批的组合。
- [Rules](https://learn.chatgpt.com/docs/agent-configuration/rules)：查命令规则的字段和检查命令。
- [Hooks](https://learn.chatgpt.com/docs/hooks)：查事件、信任和返回格式。
- [Build skills](https://learn.chatgpt.com/docs/build-skills)：查技能目录和调用方式。

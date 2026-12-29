---
title: "智能体钩子（Hooks）怎么用？自动检查和拦截"
wiki: "harness-engineering"
order: 17
description: "钩子和写在项目说明里的要求有什么不同，动手前、动手后、收工前三个时机各做什么，退出码什么意思。附 Claude Code 的配置和脚本，以及 Codex 的差别。"
---

你在项目说明里写了“不许改 `.env`”，还加了粗。大多数时候它很听话。然后某个赶进度的下午，它改了。

写在说明里的话是请求，模型会考虑，但可能忘。钩子是你写的代码，到了固定时机就一定执行，不用模型记得，也不用它同意。[Claude Code 的钩子指南](https://code.claude.com/docs/en/hooks-guide)把这一点叫做确定性控制：某些动作总会发生。凡是“必须”的事，就别只靠嘱咐。

## 钩子和写在说明里的要求怎么分

| 要求 | 放哪里 | 理由 |
|---|---|---|
| 提交前测试要过 | 钩子 | 能自动判对错 |
| 不许改密钥文件 | 钩子加权限 | 出错代价高 |
| 接口命名跟现有风格一致 | 项目说明 | 要看上下文 |

一个简单的判断法：这条要求能不能写成一段返回“过”或“不过”的脚本？能写，而且漏一次会疼，就做成钩子。

## 钩子适合接管哪些事

钩子是挂在智能体生命周期上的一段命令。事件发生时，harness（模型外面那一整层）把当前信息以 JSON 形式喂给你的脚本，脚本看完决定放行、拦下，或者顺手做点事。

事件有很多种，新手先掌握三个就够用了。

<!-- fig:17-hooks -->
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
</style><svg viewBox="0 0 360 356" role="img" aria-label="一次任务里三个最有用的钩子时机：动手前拦截，动手后检查，收工前验收"><rect x="90" y="8" width="180" height="36" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="31.04" font-size="14" text-anchor="middle" class="b">模型想改文件</text><path d="M180 44L180 56" class="ln"/><path d="M180 62L175.0 54.0L185.0 54.0Z" class="hd"/><rect x="14" y="62" width="332" height="50" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="82.79" font-size="14" text-anchor="middle" class="b">动手前（PreToolUse）</text><text x="180" y="101.29" font-size="13.5" text-anchor="middle" class="s">这个文件能改吗？不能就拦下并说原因</text><path d="M180 112L180 124" class="ln"/><path d="M180 130L175.0 122.0L185.0 122.0Z" class="hd"/><rect x="90" y="130" width="180" height="36" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="153.04" font-size="14" text-anchor="middle" class="b">执行修改</text><path d="M180 166L180 178" class="ln"/><path d="M180 184L175.0 176.0L185.0 176.0Z" class="hd"/><rect x="14" y="184" width="332" height="50" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="204.79" font-size="14" text-anchor="middle" class="b">动手后（PostToolUse）</text><text x="180" y="223.29" font-size="13.5" text-anchor="middle" class="s">自动格式化，查语法，把问题告诉模型</text><path d="M180 234L180 246" class="ln"/><path d="M180 252L175.0 244.0L185.0 244.0Z" class="hd"/><rect x="90" y="252" width="180" height="36" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="275.04" font-size="14" text-anchor="middle" class="b">模型说做完了</text><path d="M180 288L180 296" class="ln"/><path d="M180 302L175.0 294.0L185.0 294.0Z" class="hd"/><rect x="14" y="302" width="332" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="321.79" font-size="14" text-anchor="middle" class="b">收工前（Stop）</text><text x="180" y="340.29" font-size="13.5" text-anchor="middle" class="s">测试没过就打回，打回次数要有上限</text></svg><figcaption>白色是模型在做的事，彩色是你的代码一定会执行的检查。</figcaption></figure>

图里白色是模型在做的事，彩色是你的代码。动手前（`PreToolUse`）问一句这个文件能不能改，不能就拦下并说明原因。动手后（`PostToolUse`）格式化、查语法，把问题告诉模型。收工前（`Stop`）跑测试，没过就打回。

项目背景、代码风格这类需要理解和权衡的内容，仍然写在[项目说明文件](/wiki/harness-engineering/06-agents-md-claude-md)里。

## 钩子拿到的是什么

脚本从标准输入读到一段 JSON。动手前拦 shell 命令时，大致长这样：

```json
{
  "session_id": "abc123",
  "cwd": "/path/to/project",
  "hook_event_name": "PreToolUse",
  "tool_name": "Bash",
  "tool_input": { "command": "npm test" }
}
```

改文件的工具，`tool_input` 里带的是 `file_path`。你的脚本就靠这几个字段做判断。

## 退出码是什么意思

命令型钩子靠退出码和输出跟 Claude Code 说话：

| 退出码 | 含义 | 注意 |
|---|---|---|
| 0 | 没意见 | 不等于批准 |
| 2 | 拦截 | 原因写到 stderr |
| 其他 | 钩子出错 | 多数时候照常执行 |

第三行最容易坑人。你的拦截脚本路径写错了，或者跑崩了，默认情况下动作照样执行，门形同虚设。截至 2026 年 12 月的[钩子参考文档](https://code.claude.com/docs/en/hooks)里，可以给钩子加 `"onFailure": "block"`（需要 v2.1.295 或更新版本），让它失败时也拦住。

拦下的时候，写进 stderr 的那句话会反馈给模型，所以别只写“禁止”。说清拦了什么、为什么、接下来该怎么办，比如“这个文件受保护，需要改配置请先问人”。模型看得懂，就不会换个姿势硬撞。

退出码 2 在不同事件上效果不一样。动手前能真的挡住；动手后工具已经跑完了，只能把问题反馈给模型，撤不回来。

## Claude Code 怎么配

下面这套对应图里的三个时机。脚本是给 Node 项目写的，别的技术栈把格式化和测试命令换掉就行。三个脚本，放在项目的 `.claude/hooks/` 下。先装好 `jq`。

`protect.sh`，不让改敏感文件：

```bash
#!/bin/bash
# 动手前：不让改敏感文件
input=$(cat)
path=$(echo "$input" | jq -er '.tool_input.file_path // ""') ||
  { echo "Blocked: can't read hook input" >&2; exit 2; }

for p in ".env" "package-lock.json" ".git/"; do
  if [[ "$path" == *"$p"* ]]; then
    echo "Blocked: $path is protected ($p). Ask a human." >&2
    exit 2
  fi
done
exit 0
```

`format.sh`，改完就格式化：

```bash
#!/bin/bash
# 动手后：格式化刚改过的文件
path=$(jq -r '.tool_input.file_path')
npx prettier --write --ignore-unknown "$path" >&2 || exit 2
```

`gate.sh`，测试没过就打回：

```bash
#!/bin/bash
# 收工前：测试没过就打回一次
input=$(cat)
if [ "$(echo "$input" | jq -r '.stop_hook_active')" = "true" ]; then
  exit 0
fi

if ! out=$(npm test 2>&1); then
  jq -n --arg log "$(echo "$out" | tail -n 30)" \
    '{decision: "block", reason: ("Tests failed. Fix:\n" + $log)}'
fi
exit 0
```

给它们执行权限：

```bash
chmod +x .claude/hooks/*.sh
```

然后在 `.claude/settings.json` 里登记：

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/protect.sh",
            "args": [],
            "onFailure": "block"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/format.sh",
            "args": []
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/gate.sh",
            "args": [],
            "timeout": 300
          }
        ]
      }
    ]
  }
}
```

`matcher` 决定哪些工具触发，区分大小写。配完敲 `/hooks` 看一眼是否登记上了。脚本可以脱离智能体单独测，用管道喂一段 JSON 给它，再看退出码：

```bash
echo '{"tool_input":{"file_path":".env"}}' |
  .claude/hooks/protect.sh
echo $?
```

应该看到一行被拦的提示和退出码 2。

有个漏洞要知道：这个拦截只管 `Edit` 和 `Write` 两个工具，智能体用 shell 命令照样能改 `.env`。要挡住得靠[沙箱和权限](/wiki/harness-engineering/15-sandbox-permissions)。

## 为什么打回要有上限

测试一直过不了，钩子一直打回，模型一直改，账单一直涨。`gate.sh` 开头读的 `stop_hook_active` 就是刹车：如果这次收工本身是被钩子打回后的继续，它直接放行。代价是只打回一次，第二次就算还红着也会结束，所以 CI 里仍要再跑测试。

Claude Code 自己也有兜底：Stop 钩子连续让它继续八次、中间没有任何工具调用，就强制结束这一轮。

卡死是另一种风险。命令型钩子默认超时是 10 分钟，太长了，按你的测试时长设 `timeout`。

还有个小细节：这里用 JSON 的 `decision: "block"` 打回，没有直接 `exit 2`。文档提到，Stop 钩子在标准输出为空、stderr 里带 `No such file` 时，会被当成脚本丢了而放过。测试日志里出现这句话太常见了。

## Codex 上能照搬吗

[Codex 的钩子](https://learn.chatgpt.com/docs/hooks)事件名很像，也有 `PreToolUse`、`PostToolUse`、`Stop`，配置放在 `.codex/hooks.json` 或 `config.toml` 里。但有几处差别：

- 自己加的钩子要先审查并信任才会运行，用 `/hooks` 操作。内容改了，得重新信任
- 改文件走的是 `apply_patch`，钩子拿到的是 `tool_input.command`，没有 `file_path`。上面的 `protect.sh` 和 `format.sh` 要改了才能用
- 文档提醒，`PreToolUse` 出错、超时或输出格式不对时，工具可能照样运行

所以照搬之前，先故意触发一次，确认它真的拦得住。

## 别人拿钩子做什么

Stripe 在介绍内部编码智能体的[文章](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)里提到，他们用 pre-push 钩子自动修最常见的 lint 问题，让开发者推送时很快拿到修复。这是 git 钩子，思路相通：能用规则确定地解决的事，别花模型的力气。怎么把检查排成快慢几层，见[测试和反馈回路](/wiki/harness-engineering/18-feedback-loops-tests)。

## 安全上别大意

钩子本身就是在你机器上执行命令，用的是你的全部权限。克隆下来一个陌生仓库，里面的 `.claude/settings.json` 可能带着钩子。交互模式下，Claude Code 要你先信任这个目录才跑；但 `-p` 这类非交互模式不弹信任框，仓库里的钩子会直接执行。对别人的仓库跑脚本之前，先读一遍它的配置。

## 什么时候别用钩子

需要判断的事，比如“这个设计是否合理”，硬写成规则只会误伤。一次性的小任务，配钩子比手动检查还费劲。慢的检查也别挂在每次改文件之后，几分钟的端到端测试放到收工前或 CI 里。

常见误区：钩子返回 0 以为等于批准（权限流程照走）；一个钩子里塞十件事，出错了找不到是哪件；写完从来没见它拦过任何东西，也没人确认它还活着。

想动手从头实现权限和收工检查，看[这篇 Python 教程](/wiki/harness-engineering/30-harness-permissions-hooks-tutorial)；更多 Claude Code 的用法见[钩子自动化](/wiki/claude-code-guide/04-hooks-automation)。

## 今天就能做的一件事

从 `protect.sh` 开始。装上之后，故意让智能体改一下 `.env`，亲眼看它被拦住。见过它生效，你才敢依赖它。之后每次发现智能体又犯了同一个能用脚本判断的错，就补一条检查；哪条很久没拦过东西，先手动触发一次，确认它是真的没事做，还是早就坏了。

匠人账号可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F17-agent-hooks)，登录后学习进度会保存下来，也能继续学免费的 AI 工程师内容。顺着 [AI 工程师学习路线](/learn/ai-engineer)往下走也行。

## 参考资料

- [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide)：照着配第一个钩子。
- [Hooks reference](https://code.claude.com/docs/en/hooks)：查每个事件的退出码、超时和安全说明。
- [Codex Hooks](https://learn.chatgpt.com/docs/hooks)：查 Codex 的配置位置和信任机制。
- [Stripe Minions 第二篇](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)：看大团队怎么安排确定性检查。

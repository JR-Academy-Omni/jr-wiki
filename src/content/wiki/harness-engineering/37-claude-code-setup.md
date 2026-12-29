---
title: "Claude Code 怎么配置？从项目说明到钩子的完整搭建"
wiki: "harness-engineering"
order: 37
description: "拿一个小型 TypeScript 仓库从空白配起：项目说明、权限规则、钩子、技能、子智能体五步，每步给文件位置、可照抄的内容和确认生效的办法。"
---

装好 Claude Code，打开仓库，它能干活了。可干着干着你就发现：包管理器老用错，读没读过 `.env` 你心里没底，说“改好了”的时候类型检查还是红的。

配置要解决的就是这些。顺序是先写项目说明，再划权限，再挂钩子，这三步当天做完；技能和子智能体等同一件事反复出现再加。合起来就是你这个仓库的 harness（模型外面那一整层）。

一个常见的冲动是先去网上抄一大套现成配置。先忍住。抄来的规则你不知道为什么存在，出了问题也不知道该删哪条。从三个小文件起步，每一行都是为你自己踩过的坑写的，反而好维护。

拿一个用 `pnpm` 的小型 TypeScript 仓库来说。下面的字段和命令都照截至 2026 年 12 月的官方文档写，整套配置我们没有在真实项目里跑过，所以每一步都带一个验证办法，你自己过一遍。

<!-- fig:37-setup -->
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
</style><svg viewBox="0 0 360 332" role="img" aria-label="Claude Code 配置五步：项目说明、权限、钩子、技能、子智能体，各自的文件位置"><circle cx="28" cy="34" r="17" class="mint" stroke-width="1.6"/><text x="28" y="39" font-size="15" text-anchor="middle" class="b">1</text><rect x="56" y="8" width="296" height="52" rx="12" class="mint" stroke-width="1.6"/><text x="204" y="30.15" font-size="15" text-anchor="middle" class="b">项目说明</text><text x="204" y="48.65" font-size="13.5" text-anchor="middle" class="s">CLAUDE.md</text><circle cx="28" cy="98" r="17" class="mint" stroke-width="1.6"/><text x="28" y="103" font-size="15" text-anchor="middle" class="b">2</text><rect x="56" y="72" width="296" height="52" rx="12" class="mint" stroke-width="1.6"/><text x="204" y="94.15" font-size="15" text-anchor="middle" class="b">权限</text><text x="204" y="112.65" font-size="13.5" text-anchor="middle" class="s">.claude/settings.json</text><circle cx="28" cy="162" r="17" class="mint" stroke-width="1.6"/><text x="28" y="167" font-size="15" text-anchor="middle" class="b">3</text><rect x="56" y="136" width="296" height="52" rx="12" class="mint" stroke-width="1.6"/><text x="204" y="158.15" font-size="15" text-anchor="middle" class="b">钩子</text><text x="204" y="176.65" font-size="13.5" text-anchor="middle" class="s">同一个 settings.json</text><circle cx="28" cy="226" r="17" class="sun" stroke-width="1.6"/><text x="28" y="231" font-size="15" text-anchor="middle" class="b">4</text><rect x="56" y="200" width="296" height="52" rx="12" class="sun" stroke-width="1.6"/><text x="204" y="222.15" font-size="15" text-anchor="middle" class="b">技能</text><text x="204" y="240.65" font-size="13.5" text-anchor="middle" class="s">.claude/skills/名字/SKILL.md</text><circle cx="28" cy="290" r="17" class="sun" stroke-width="1.6"/><text x="28" y="295" font-size="15" text-anchor="middle" class="b">5</text><rect x="56" y="264" width="296" height="52" rx="12" class="sun" stroke-width="1.6"/><text x="204" y="286.15" font-size="15" text-anchor="middle" class="b">子智能体</text><text x="204" y="304.65" font-size="13.5" text-anchor="middle" class="s">.claude/agents/名字.md</text></svg><figcaption>绿色三步先做，当天就能配完。黄色两步等同一件事反复出现再加。</figcaption></figure>

图从上到下是五个文件位置。上面三个决定每次会话的底线，下面两个是按需取用的工具。装完后目录大概长这样：

```text
your-repo/
├── CLAUDE.md
└── .claude/
    ├── settings.json
    ├── skills/pre-pr-check/SKILL.md
    └── agents/code-reviewer.md
```

## 为什么要分成五个地方？

因为它们起作用的方式不一样。`CLAUDE.md` 是说给模型听的话，它通常照办，但没有保证。权限规则和钩子由 Claude Code 这个程序执行，模型记不记得都一样。技能和子智能体解决的是另一件事：有些内容平时用不上，别让它一直占着上下文。

分清这一点，以后遇到问题就知道该改哪里。它不知道某件事，补说明；它知道但偶尔不照做、而你又输不起，挪到权限或钩子里。

## 第一步：项目说明 CLAUDE.md 写什么？

放在仓库根目录。先只写它从代码里猜不到的东西：

```markdown
# Commands
- Install: pnpm install
- Typecheck: pnpm tsc --noEmit
- Run one test file: pnpm vitest run path/to/file.test.ts

# Conventions
- Use pnpm only, never npm or yarn
- src/legacy/ is still live; don't copy its patterns into new code
```

仓库里如果已经有 `AGENTS.md`，留个心眼：默认情况下，你一旦加了 `CLAUDE.md`，Claude Code 就只读后者。要两份都生效，在 `CLAUDE.md` 第一行写 `@AGENTS.md` 导入它。

**怎么确认生效**：开一个新会话，运行 `/context all`，在 Memory files 列表里找到你的文件。

哪些该写、哪些别写，[项目说明怎么写](/wiki/harness-engineering/06-agents-md-claude-md)那篇讲得细，这里不重复。

## 第二步：权限规则放哪个 settings.json？

团队共享的放 `.claude/settings.json`，跟代码一起提交：

```json
{
  "permissions": {
    "defaultMode": "default",
    "allow": ["Bash(pnpm tsc --noEmit)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Read(./secrets/**)"]
  }
}
```

`allow` 是不用问，`ask` 是每次问，`deny` 是直接拒绝。判断顺序是 deny、ask、allow，先匹配上的算数，写得更细的 `allow` 盖不过 `deny`。

`defaultMode` 设成 `default`，终端里的新会话就从手动确认模式起步。刚开始配的时候建议这样，看得清它每一步想干什么。VS Code 扩展开的会话不从项目设置里读这一项。

设置文件不止一个。同一个键在几处都写了，按下面从高到低取值：

| 优先级 | 来源 | 谁用 |
|---|---|---|
| 1 | 组织的托管设置 | 公司强制 |
| 2 | `--settings` 参数 | 本次会话 |
| 3 | `.claude/settings.local.json` | 你，本项目 |
| 4 | `.claude/settings.json` | 项目里所有人 |
| 5 | `~/.claude/settings.json` | 你，所有项目 |

列表类的键是个例外，比如 `permissions.allow`，几个文件里的条目会合并到一起。

**怎么确认生效**：`/status` 里的 `Setting sources` 一行能看到加载了哪些来源；`/permissions` 列出每条规则和它来自哪个文件；再让它用 Read 工具打开 `.env`，应该被拦。

两个提醒。提交进仓库的 `allow` 规则，每个同事要先信任这个目录才会生效，`deny` 和 `ask` 马上就生效。另外 `deny` 管不到自己写脚本去打开文件的情况，想挡住得开[沙箱](/wiki/harness-engineering/15-sandbox-permissions)。

## 第三步：钩子怎么和权限写在一起？

钩子和权限放同一个文件，是并列的两个键。挑一个最值的：收工前跑类型检查。在上一步的基础上，整个文件变成这样：

```json
{
  "permissions": {
    "defaultMode": "default",
    "allow": ["Bash(pnpm tsc --noEmit)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Read(./secrets/**)"]
  },
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "pnpm tsc --noEmit 1>&2 || exit 2"
          }
        ]
      }
    ]
  }
}
```

`Stop` 在 Claude 想结束这一轮时触发。退出码 2 会把它拦回去，写到 stderr 的编译错误就是它看到的理由。官方文档提到，如果连续拦了八次、中间没有任何工具调用，Claude Code 会放它结束，所以 CI 里的检查照样要留。

**怎么确认生效**：运行 `/hooks`，看 `Stop` 下面有没有这一条。然后故意写一个类型错误，随便问它一个问题，它应该停不下来，转头去修。

脚本版的钩子、拦截改敏感文件的写法，见[智能体钩子怎么用](/wiki/harness-engineering/17-agent-hooks)。钩子的命令放多了可以挪到 `.claude/hooks/` 目录里，设置文件只管登记。

## 第四步：什么时候加一个技能？

同一套步骤你在对话里交代过好几回，就把它存成技能。位置是 `.claude/skills/pre-pr-check/SKILL.md`：

```markdown
---
name: pre-pr-check
description: Checks before opening a pull request. Use when the user
  says the change is ready or asks for a PR.
---
1. Run pnpm tsc --noEmit and show the output.
2. Run the test files related to the changed code.
3. List changed files and anything you did not verify.
```

平时进上下文的是名字和描述，正文用到时才读，所以长流程放这里比塞进 `CLAUDE.md` 划算。像发版、部署这种有副作用的流程，在开头加一行 `disable-model-invocation: true`，只有你亲手敲命令时它才会跑。

**怎么确认生效**：输入 `/pre-pr-check`，看它是不是按三步走。再换成自然语言说“可以提 PR 了”，看它会不会自己想起来用。

## 第五步：子智能体要不要配？

子智能体有自己单独的上下文，适合“读一大堆东西，只要一个结论”的活。最常见的第一个是代码审查员，文件放 `.claude/agents/code-reviewer.md`：

```markdown
---
name: code-reviewer
description: Reviews changed files for bugs and missing edge cases.
  Use after code changes are finished.
tools: Read, Grep, Glob
---
You are a code reviewer. Read the files you are given and report only
problems that affect correctness, with file and line. Do not edit.
```

`name` 和 `description` 必填。`tools` 这里只给了读和搜，它想改也改不了。它起步时看不到你们前面聊过什么，派活时要把改了哪些文件说清楚。

**怎么确认生效**：直接说“用 code-reviewer 子智能体看一下刚改的文件”，会话里应该出现这次委派。什么活值得拆出去，见[子智能体什么时候用](/wiki/harness-engineering/11-subagents)。

## 配了没反应，按什么顺序查？

改设置文件一般不用重启，Claude Code 会盯着这些文件，权限和钩子的改动在当前会话就能生效。所以“改完没变化”多半另有原因：

1. 文件读到了吗？跑 `/status` 看来源，项目设置要从仓库根目录启动才读得到根目录那份。
2. 语法对吗？交互会话启动时会报坏掉的 JSON；`claude doctor` 能列出哪些条目被丢掉了。
3. 有没有被更高一层盖掉？先看 `settings.local.json`，再问公司有没有托管设置。
4. 目录信任了吗？没信任时，提交进仓库的 `allow` 规则不会用上。

在脚本里用 `-p` 模式跑要格外当心：坏掉的项目设置不会弹窗，会被跳过然后继续跑，里面的拦截规则也就一起没了。

## 什么时候别配这么多？

周末小脚本，一份十行的 `CLAUDE.md` 就够，连它都可以省。团队还没说好规矩的时候，也别急着把个人习惯写进共享设置，先放 `settings.local.json` 自己试。

几个常见的坑：

- 字段名拼错。技能和子智能体的开头部分，Claude Code 遇到不认识的字段会直接忽略，也不报错。
- 只配不验。文件放错目录，看起来和“配好了”一模一样。
- 把硬性要求写在 `CLAUDE.md` 里，然后靠加粗。那是给模型的背景信息，一次都不能破的事交给权限和钩子。
- 克隆陌生仓库直接开跑。先读它的 `.claude/` 和 `.mcp.json`，里面可能带着会在你机器上执行的命令。

## 今天就能做的一件事

在你手上的仓库建 `.claude/settings.json`，只写一条 `deny` 挡住 `.env`，然后让 Claude 去读它。亲眼看到被拒绝，再往下加第二条。

这篇讲的是装配顺序，想把背后的道理也补上，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F37-claude-code-setup)一个匠人账号，学到哪一节会帮你记着，免费的 AI 工程师内容接着看。方向还没定的话，先翻翻 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [How Claude remembers your project](https://code.claude.com/docs/en/memory)：查 CLAUDE.md 和 AGENTS.md 到底读哪个。
- [Settings files and precedence](https://code.claude.com/docs/en/settings)：查设置文件放哪、谁盖过谁。
- [Configure permissions](https://code.claude.com/docs/en/permissions)：查规则写法和拦不住的情况。
- [Best practices](https://code.claude.com/docs/en/best-practices)：看项目说明、钩子、技能怎么分工。
- [Extend Claude with skills](https://code.claude.com/docs/en/skills)：查技能的目录和字段。
- [Create custom subagents](https://code.claude.com/docs/en/sub-agents)：查子智能体文件的全部字段。

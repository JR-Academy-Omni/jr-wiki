---
title: "Claude Code 和 Codex 的 harness 有什么不同？"
wiki: "harness-engineering"
order: 27
description: "按两家官方文档逐项对照循环、项目说明、权限沙箱、钩子、技能、子智能体、记忆和恢复，并给出两个工具共用一份项目说明的写法。"
---

团队里一半人用 Claude Code，一半人用 Codex。同一个仓库，有人说“它怎么不守规矩”，一查发现规矩写在另一个工具才读的文件里。

两家的骨架很像，都是模型加一个工具循环，外面配项目说明、权限、钩子、技能和子智能体。差别主要在默认值、文件放哪、什么时候触发。这层模型外面的东西就叫 harness。下面只比做法，不排名次。内容对照的是截至 2026 年 12 月的官方文档，版本更新快，以你装的版本为准。

## 干活的循环一样吗？

思路一样。[Claude Code 的说明](https://code.claude.com/docs/en/how-claude-code-works)把它描述成收集上下文、动手、验证三段，来回交织，你随时能打断。OpenAI 拆解 [Codex 循环的文章](https://openai.com/index/unrolling-the-codex-agent-loop/)讲得更底层：模型要么给最终回复，要么请求调用工具；执行结果接到提示词后面再问一次，直到它不再要工具。

两边都会在上下文快满时自动压缩。想先弄懂循环本身，看[智能体循环](/wiki/harness-engineering/04-agent-loop)。

<!-- fig:27-compare -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-compare" id="hxf-compare-1" checked><label for="hxf-compare-1">项目说明</label><input type="radio" name="hxf-compare" id="hxf-compare-2"><label for="hxf-compare-2">放行方式</label><input type="radio" name="hxf-compare" id="hxf-compare-3"><label for="hxf-compare-3">扩展</label><div class="hxf-p"><svg viewBox="0 0 360 212" role="img" aria-label="项目说明文件的差别"><text x="92" y="24" font-size="15" text-anchor="middle" class="b">Claude Code</text><text x="268" y="24" font-size="15" text-anchor="middle" class="b">Codex</text><rect x="8" y="36" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="55.61" font-size="13.5" text-anchor="middle" class="b">CLAUDE.md</text><text x="91" y="74.11" font-size="13.5" text-anchor="middle" class="s">也能读 AGENTS.md</text><rect x="186" y="36" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="55.61" font-size="13.5" text-anchor="middle" class="b">AGENTS.md</text><text x="269" y="74.11" font-size="13.5" text-anchor="middle" class="s">可设备用文件名</text><rect x="8" y="94" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="113.61" font-size="13.5" text-anchor="middle" class="b">按目录逐层加载</text><text x="91" y="132.11" font-size="13.5" text-anchor="middle" class="s">子目录用到再读</text><rect x="186" y="94" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="113.61" font-size="13.5" text-anchor="middle" class="b">从根到当前目录</text><text x="269" y="132.11" font-size="13.5" text-anchor="middle" class="s">一次拼好</text><rect x="8" y="152" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="171.61" font-size="13.5" text-anchor="middle" class="b">可以拆成规则文件</text><text x="91" y="190.11" font-size="13.5" text-anchor="middle" class="s">.claude/rules/</text><rect x="186" y="152" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="171.61" font-size="13.5" text-anchor="middle" class="b">默认上限 32 KiB</text><text x="269" y="190.11" font-size="13.5" text-anchor="middle" class="s">可以调</text></svg><p class="n">两边都是 Markdown，内容可以共用一份。</p></div><div class="hxf-p"><svg viewBox="0 0 360 212" role="img" aria-label="权限与沙箱的差别"><text x="92" y="24" font-size="15" text-anchor="middle" class="b">Claude Code</text><text x="268" y="24" font-size="15" text-anchor="middle" class="b">Codex</text><rect x="8" y="36" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="55.61" font-size="13.5" text-anchor="middle" class="b">权限规则</text><text x="91" y="74.11" font-size="13.5" text-anchor="middle" class="s">允许、询问、拒绝</text><rect x="186" y="36" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="55.61" font-size="13.5" text-anchor="middle" class="b">沙箱模式</text><text x="269" y="74.11" font-size="13.5" text-anchor="middle" class="s">只读、可写工作区</text><rect x="8" y="94" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="113.61" font-size="13.5" text-anchor="middle" class="b">几种权限模式</text><text x="91" y="132.11" font-size="13.5" text-anchor="middle" class="s">可随时切换</text><rect x="186" y="94" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="113.61" font-size="13.5" text-anchor="middle" class="b">审批策略</text><text x="269" y="132.11" font-size="13.5" text-anchor="middle" class="s">什么时候来问你</text><rect x="8" y="152" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="171.61" font-size="13.5" text-anchor="middle" class="b">命令沙箱</text><text x="91" y="190.11" font-size="13.5" text-anchor="middle" class="s">看设置是否打开</text><rect x="186" y="152" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="171.61" font-size="13.5" text-anchor="middle" class="b">默认就有沙箱</text><text x="269" y="190.11" font-size="13.5" text-anchor="middle" class="s">网络默认关</text></svg><p class="n">Claude Code 从规则和模式入手，Codex 从系统沙箱入手。具体默认值以你装的版本为准。</p></div><div class="hxf-p"><svg viewBox="0 0 360 212" role="img" aria-label="扩展方式的差别"><text x="92" y="24" font-size="15" text-anchor="middle" class="b">Claude Code</text><text x="268" y="24" font-size="15" text-anchor="middle" class="b">Codex</text><rect x="8" y="36" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="55.61" font-size="13.5" text-anchor="middle" class="b">钩子</text><text x="91" y="74.11" font-size="13.5" text-anchor="middle" class="s">写在设置文件里</text><rect x="186" y="36" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="55.61" font-size="13.5" text-anchor="middle" class="b">钩子</text><text x="269" y="74.11" font-size="13.5" text-anchor="middle" class="s">要先审查信任</text><rect x="8" y="94" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="113.61" font-size="13.5" text-anchor="middle" class="b">技能</text><text x="91" y="132.11" font-size="13.5" text-anchor="middle" class="s">.claude/skills/</text><rect x="186" y="94" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="113.61" font-size="13.5" text-anchor="middle" class="b">技能</text><text x="269" y="132.11" font-size="13.5" text-anchor="middle" class="s">.agents/skills/</text><rect x="8" y="152" width="166" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="91" y="171.61" font-size="13.5" text-anchor="middle" class="b">子智能体</text><text x="91" y="190.11" font-size="13.5" text-anchor="middle" class="s">.claude/agents/</text><rect x="186" y="152" width="166" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="269" y="171.61" font-size="13.5" text-anchor="middle" class="b">子智能体</text><text x="269" y="190.11" font-size="13.5" text-anchor="middle" class="s">要求了才派居多</text></svg><p class="n">名字几乎一样，放的位置和触发方式不同，搬家时要改路径。</p></div></div><figcaption>骨架很像，差别在文件放哪、默认放行多少、什么时候触发。</figcaption></figure>

图里分三组看：项目说明、放行方式、扩展。点按钮切换。

## 项目说明文件怎么读？

| 项目 | Claude Code | Codex |
| --- | --- | --- |
| 主文件 | `CLAUDE.md` | `AGENTS.md` |
| 启动时读 | 当前目录及上层 | 项目根到当前目录 |
| 更深的子目录 | 读到那里的文件时加载 | 不在启动链里 |

[Claude Code 的记忆文档](https://code.claude.com/docs/en/memory)写明，它也能直接读 `AGENTS.md`（需要 v2.1.277 或更新版本），不过默认只在当前目录及上层没有 `CLAUDE.md` 时才读。

[Codex 的 AGENTS.md 文档](https://learn.chatgpt.com/docs/agent-configuration/agents-md)里，每层目录最多取一个文件，`AGENTS.override.md` 优先，合并后默认上限 32 KiB。

实际会踩的坑：在仓库根启动 Codex，`services/payments/` 里那份说明不会自动进启动链。

## 权限和沙箱默认是什么？

| 项目 | Claude Code | Codex |
| --- | --- | --- |
| 本地默认 | 交互会话是自动模式 | 版本控制目录推荐 Auto |
| 命令沙箱 | 默认关 | 有系统级沙箱 |
| 命令联网 | 沙箱开启后按域名管 | 默认关 |

Claude Code 的[权限模式](https://code.claude.com/docs/en/permission-modes)里，自动模式由另一个分类模型代你审查动作。这个默认从 v2.1.283 起适用于终端和 VS Code 的交互会话；`claude -p` 默认是手动模式。[命令沙箱](https://code.claude.com/docs/en/sandboxing)要用 `/sandbox` 打开。

Codex 把两件事分开配：[沙箱模式决定技术上能做什么，审批策略决定什么时候问你](https://learn.chatgpt.com/docs/agent-approvals-security)。它推荐的 Auto 组合是 `workspace-write` 加 `on-request`，没有版本控制的目录则推荐只读。

两家都要注意读取范围。Claude Code 沙箱里的命令默认能读大部分文件，OpenAI 也说过 Codex 的工作区配置允许大范围读取。密钥要另外配拒绝规则，写法见[提示词注入防护](/wiki/harness-engineering/26-prompt-injection-agent-security)。

## 钩子、技能、子智能体放哪？

| 扩展 | Claude Code | Codex |
| --- | --- | --- |
| 钩子 | `.claude/settings.json` | `.codex/hooks.json` |
| 技能 | `.claude/skills/` | `.agents/skills/` |
| 子智能体 | `.claude/agents/`，Markdown | `.codex/agents/`，TOML |

**钩子。** 事件名很像，都有 `PreToolUse`、`PostToolUse`、`Stop`。[Codex 的钩子](https://learn.chatgpt.com/docs/hooks)也能写在 `config.toml` 里；非托管的钩子要你审查并信任那一份确切定义，改过就得重审。[Claude Code 的钩子](https://code.claude.com/docs/en/hooks)写在各级设置文件里，执行体可以是命令、HTTP、MCP 工具、提示词或子智能体。

**技能。** 两边都用 `SKILL.md`，选中后才读全文。[Claude Code](https://code.claude.com/docs/en/skills) 会把技能名和描述放进上下文。[Codex](https://learn.chatgpt.com/docs/build-skills) 从 0.176.0 起，默认列表只含名字和位置，所以名字要起得一看就懂。

**子智能体。** [Claude Code](https://code.claude.com/docs/en/sub-agents) 会根据任务和子智能体的描述自动派活。本地 [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents) 在你开口要，或项目说明、技能里要求时才派；文档另说最高的 Ultra 档可以主动分派。自定义 Codex 子智能体要写 `name`、`description`、`developer_instructions`。

## 记忆和恢复呢？

Claude Code 的[自动记忆](https://code.claude.com/docs/en/memory)在本地会话默认打开，启动时加载 `MEMORY.md` 的前 200 行或 25KB。[Codex 的本地记忆](https://learn.chatgpt.com/docs/customization/memories)默认关闭，在设置里打开，或在配置里写 `[features]` 下的 `memories = true`。团队必须遵守的规则，两边都该写进项目说明。

恢复方面，Claude Code 可以用 `claude --continue` 或 `claude --resume` 接着聊，还有[检查点](https://code.claude.com/docs/en/checkpointing)用 `/rewind` 撤回文件修改。只被 shell 命令改过的文件不在追踪范围内，它也代替不了 git。

Codex 的钩子文档提到会话有续接和分叉两种启动来源。和 Claude Code 类似的文件检查点，我对照的这几页 Codex 文档里没找到。别把这当成它没有，用 git 打底总是稳的。

## 沙箱管不到什么？

这一点两边很像，也最容易漏。Claude Code 的沙箱只覆盖它用来跑 shell 命令的工具。内置的读写文件工具靠权限规则和权限模式管，命令钩子和本地 MCP 服务器（给智能体接工具的本地程序）跑在沙箱外面，权限和你本人一样。

Codex 这边，[拆解循环的那篇文章](https://openai.com/index/unrolling-the-codex-agent-loop/)写明，沙箱说明只适用于它自带的命令工具，MCP 服务器提供的工具不由 Codex 沙箱限制，得自己把关。

所以装第三方 MCP 服务前，当成装一个新软件来审：谁写的、启动命令是什么、能碰到哪些文件和账号。

## Gemini CLI 要考虑吗？

它是开源的终端智能体。[项目说明页](https://github.com/google-gemini/gemini-cli)写着现在面向 Gemini Code Assist 企业版等用户，个人免费和订阅用户在 2026 年 6 月转到了 Antigravity CLI。个人选型时先看清这一条。

## 两个都用，怎么共用一份说明？

把通用内容放进 `AGENTS.md`，旁边放一个很短的 `CLAUDE.md` 引用它：

```markdown
@AGENTS.md

## Claude Code

改 src/billing/ 之前先用 plan 模式。
```

这样只有一份要维护。注意两点：Claude Code 不读 `AGENTS.override.md`；总量别超过 Codex 的上限。写什么、删什么见[项目说明怎么写](/wiki/harness-engineering/06-agents-md-claude-md)。

技能和钩子不能靠一行引用搬过去，目录不同，钩子还要重新走信任。脚本本体可以放公共目录，两边的配置各写一份去调它。

## 换工具时查哪几项？

从一边搬到另一边，照这张清单过一遍，比出了事再找原因省力：

- [ ] 项目说明确实被加载了，子目录那几份也算上
- [ ] 默认权限和你的安全要求对得上
- [ ] 沙箱开没开、能不能联网、能读到哪里
- [ ] 钩子在新工具里触发过一次，该拦的真的拦住
- [ ] 技能能被选中，名字单看就知道干什么
- [ ] 子智能体会在什么情况下启动
- [ ] 改坏了靠什么退回，git 工作区是否干净

拦截类的检查一定要故意触发一次。配置写错时，钩子常常不吭声，你以为有人把门，其实门开着。

## 怎么选？

先看几件实际的事：团队现有的账号和采购在哪家；你常做的任务在哪个工具上跑得顺；安全要求需要哪种默认值。拿同样五个真实任务各跑一遍，记下完成情况、打断次数和改动量，比看谁的宣传管用，方法见[怎么评测 harness](/wiki/harness-engineering/21-harness-evals)。

两个常见误区：以为文件名相近就能原样搬；以为默认值一直不变。升级后回头看一眼权限设置。

## 今天就能做的一件事

在你的仓库里分别打开两个工具，各问一句“列出你加载了哪些项目说明”。和你以为的对一下，对不上的那份就是下一个要修的地方。

[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F27-claude-code-vs-codex-harness)之后，可以把看到哪篇记下来，顺着学免费的 AI 工程师内容。还没定方向的话，[AI 工程师学习路线](/learn/ai-engineer)能帮你排个先后。

## 参考资料

- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)：循环、工具、会话的总览。
- [Claude Code memory](https://code.claude.com/docs/en/memory)：`CLAUDE.md`、`AGENTS.md` 和自动记忆的加载规则。
- [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)：Codex 查找和合并说明的顺序。
- [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)：Codex 的沙箱模式和审批策略。
- [Codex hooks](https://learn.chatgpt.com/docs/hooks)：钩子位置、事件和信任机制。
- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)：想看循环内部就读它。

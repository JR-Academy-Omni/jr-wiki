---
title: "Agent Skills 怎么用？把重复流程做成技能"
wiki: "harness-engineering"
order: 9
description: "讲清 Agent Skills 的三层加载、SKILL.md 的必填字段，附一份发布前检查技能，以及 Claude Code 和 Codex 各放哪个目录。"
---

每次发版前你都要交代一遍：先跑测试，再查有没有没提交的文件，版本号改了没，更新日志写了没。漏说一句，它就漏做一步。

Skill（技能）就是把这套交代存成一个文件夹，智能体碰到对应的任务时自己翻出来照做。要做的事不复杂：建个目录，写一个 `SKILL.md`，名字和描述起清楚，放到工具认得的位置。

## 技能是什么，和长提示词有什么不同？

[Agent Skills](https://agentskills.io/home) 是一种开放格式，最早由 Anthropic 做出来，后来作为开放标准发布，Claude Code、Codex 等产品都在用。一个技能就是一个目录，里面至少有 `SKILL.md`，还可以带脚本、参考资料和模板。

和长提示词比，差别在什么时候占地方。它分三层加载：

<!-- fig:09-skill -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-skill" id="hxf-skill-1" checked><label for="hxf-skill-1">开工时</label><input type="radio" name="hxf-skill" id="hxf-skill-2"><label for="hxf-skill-2">决定用它</label><input type="radio" name="hxf-skill" id="hxf-skill-3"><label for="hxf-skill-3">做到那一步</label><div class="hxf-p"><svg viewBox="0 0 360 226" role="img" aria-label="只加载名字和描述"><rect x="14" y="8" width="332" height="56" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="31.97" font-size="14.5" text-anchor="middle" class="b">名字和一句描述</text><text x="180" y="50.47" font-size="13.5" text-anchor="middle" class="s">一开始就在，每个技能只占一点</text><path d="M180 64L180 74" class="ln"/><path d="M180 80L175.0 72.0L185.0 72.0Z" class="hd"/><rect x="28" y="80" width="304" height="56" rx="12" class="dash" stroke-width="1.6"/><text x="180" y="103.97" font-size="14.5" text-anchor="middle" class="b">SKILL.md 正文</text><text x="180" y="122.47" font-size="13.5" text-anchor="middle" class="s">决定要用时才读进来</text><path d="M180 136L180 146" class="ln"/><path d="M180 152L175.0 144.0L185.0 144.0Z" class="hd"/><rect x="42" y="152" width="276" height="56" rx="12" class="dash" stroke-width="1.6"/><text x="180" y="175.97" font-size="14.5" text-anchor="middle" class="b">脚本和参考资料</text><text x="180" y="194.47" font-size="13.5" text-anchor="middle" class="s">做到那一步才打开或执行</text></svg><p class="n">模型只知道有这么个技能、什么时候该用。描述没写清，后面两层永远打不开。</p></div><div class="hxf-p"><svg viewBox="0 0 360 226" role="img" aria-label="加载技能正文"><rect x="14" y="8" width="332" height="56" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="31.97" font-size="14.5" text-anchor="middle" class="b">名字和一句描述</text><text x="180" y="50.47" font-size="13.5" text-anchor="middle" class="s">一开始就在，每个技能只占一点</text><path d="M180 64L180 74" class="ln"/><path d="M180 80L175.0 72.0L185.0 72.0Z" class="hd"/><rect x="28" y="80" width="304" height="56" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="103.97" font-size="14.5" text-anchor="middle" class="b">SKILL.md 正文</text><text x="180" y="122.47" font-size="13.5" text-anchor="middle" class="s">决定要用时才读进来</text><path d="M180 136L180 146" class="ln"/><path d="M180 152L175.0 144.0L185.0 144.0Z" class="hd"/><rect x="42" y="152" width="276" height="56" rx="12" class="dash" stroke-width="1.6"/><text x="180" y="175.97" font-size="14.5" text-anchor="middle" class="b">脚本和参考资料</text><text x="180" y="194.47" font-size="13.5" text-anchor="middle" class="s">做到那一步才打开或执行</text></svg><p class="n">任务对上了描述，才把整份步骤读进来。</p></div><div class="hxf-p"><svg viewBox="0 0 360 226" role="img" aria-label="按需打开脚本和资料"><rect x="14" y="8" width="332" height="56" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="31.97" font-size="14.5" text-anchor="middle" class="b">名字和一句描述</text><text x="180" y="50.47" font-size="13.5" text-anchor="middle" class="s">一开始就在，每个技能只占一点</text><path d="M180 64L180 74" class="ln"/><path d="M180 80L175.0 72.0L185.0 72.0Z" class="hd"/><rect x="28" y="80" width="304" height="56" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="103.97" font-size="14.5" text-anchor="middle" class="b">SKILL.md 正文</text><text x="180" y="122.47" font-size="13.5" text-anchor="middle" class="s">决定要用时才读进来</text><path d="M180 136L180 146" class="ln"/><path d="M180 152L175.0 144.0L185.0 144.0Z" class="hd"/><rect x="42" y="152" width="276" height="56" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="175.97" font-size="14.5" text-anchor="middle" class="b">脚本和参考资料</text><text x="180" y="194.47" font-size="13.5" text-anchor="middle" class="s">做到那一步才打开或执行</text></svg><p class="n">需要查表就读参考资料，需要固定操作就跑脚本。没走到的部分不占位置。</p></div></div><figcaption>虚线框表示还没读进上下文。点按钮看三层是怎么一层层打开的。</figcaption></figure>

- **第一层**：启动时只读每个技能的名字和描述。[规范](https://agentskills.io/specification)估计每个大约 100 token。
- **第二层**：任务对上了，才读 `SKILL.md` 全文，建议控制在 5000 token 以内。
- **第三层**：脚本和参考文件，用到哪个读哪个。

像一本手册：先看目录，需要时翻到那一章，附录留到最后。所以装二十个技能，平时的负担只是二十条目录。这是上面说的通用做法，个别工具默认放进目录的内容更少，下面讲 Codex 时会碰到。为什么要这么省，见[上下文管理](/wiki/harness-engineering/05-context-management-compaction)。

## SKILL.md 必须写什么？

文件开头是一段 YAML 信息，后面是正文指令。按规范，必填的只有两个字段：

| 字段 | 限制 |
| :- | :- |
| `name` | 1 到 64 字符，小写字母、数字、连字符 |
| `description` | 1 到 1024 字符，说清做什么、何时用 |

`name` 还有两条容易忽略：不能以连字符开头或结尾、不能连着两个，而且要和所在目录同名。正文没有格式要求，规范建议 `SKILL.md` 不超过 500 行，细节挪到单独文件里，引用路径最好只隔一层。

## 一份能直接用的发布前检查技能

建一个叫 `release-check` 的目录，里面放这个 `SKILL.md`：

```markdown
---
name: release-check
description: >-
  发版前检查。用户说“准备发版”“能不能发布”“release check”
  时使用。只检查和汇报，不执行发布。日常改代码时不要用。
---

# 发版前检查

按顺序做，每一步把实际命令和结果记下来。

1. 运行 `git status`，有未提交或未跟踪的文件就列出来。
2. 从项目说明里找到测试和类型检查命令并运行。
3. 看版本号是否比上一个 git tag 新。
4. 看 CHANGELOG.md 是否有本次版本的条目。
5. 在改动里查找疑似密钥、调试输出和临时开关。

## 汇报格式

| 检查项 | 结果 | 依据 |

结果只写：通过、不通过、没跑。
没跑的要说明原因，不能当作通过。

## 边界

不打 tag、不推送、不部署。有任何一项不通过，停下来问我。
```

里面的命令按你自己项目实际在用的换掉。第 2 步故意让它去项目说明里找命令，这样命令只维护一处。

## 什么时候该往技能里加脚本？

正文里的步骤是让模型读了再照做的，同一步每次可能做得不太一样。有些活交给代码更稳：比对版本号、扫一遍有没有密钥、按固定格式生成清单。把脚本放进 `scripts/`，正文里写清“运行哪个、输出怎么看”。

这样还省上下文。Anthropic 介绍过他们的 PDF 技能：里面带一个提取表单字段的 Python 脚本，Claude 直接运行它，脚本和 PDF 本身都不用读进对话。

写脚本时照顾一下这位“读者”：依赖写明白，出错时打印能看懂的原因。要让模型分得清某个文件是拿来运行的，还是拿来读的。

起步阶段纯文字就够。等你发现某一步它反复做错，再把那一步换成脚本。

## description 怎么写，它才会在该用时用？

模型主要靠名字和描述决定要不要打开技能。写的时候抓三点：

1. 做什么，一句话。
2. 什么时候用，放进用户真会说的词。
3. 什么时候别用。

“帮助处理发版”太虚，该触发时不触发，不该触发时乱入。重要的用法放前面，Claude Code 的技能列表会把过长的描述截掉。

写完要测两类话：该触发的（“这版能发了吗”），和长得像但不该触发的（“帮我看看发版脚本为什么报错”）。开新会话测，写技能时留下的上下文会掩盖说明里的漏洞。

## Claude Code 和 Codex 放哪个目录？

按截至 2026 年 12 月的官方文档：

| 范围 | Claude Code | Codex |
| :- | :- | :- |
| 项目 | `.claude/skills/` | `.agents/skills/` |
| 个人 | `~/.claude/skills/` | `~/.agents/skills/` |

下面各放一层技能名目录，比如 `.claude/skills/release-check/SKILL.md`。项目里的提交进仓库，同事就能用。两家都支持把技能目录做成软链接，团队混用时可以只维护一份。在 Claude Code 里可以直接输入 `/release-check`，Codex 里用 `/skills` 或 `$` 点名。

Codex 有个细节要留意。[官方文档](https://learn.chatgpt.com/docs/build-skills)写明，Codex CLI 从 0.176.0 起，默认给模型的初始技能列表只有名字和位置，不带描述。所以名字本身得说明用途，`release-check` 比 `release` 好。如果想让描述回到列表里，在 `~/.codex/config.toml` 里设：

```toml
[features]
omit_skill_descriptions = false
```

改完重启 Codex。

## 和项目说明、MCP、钩子怎么分工？

| 东西 | 放什么 |
| :- | :- |
| 项目说明 | 每次都要知道的事实和规矩 |
| 技能 | 特定任务才需要的流程 |
| MCP | 连外部系统的工具 |
| 钩子 | 到点必须执行的检查 |

长流程塞在 [AGENTS.md 或 CLAUDE.md](/wiki/harness-engineering/06-agents-md-claude-md) 里，每个任务都要背着它，挪成技能就轻了。技能教它怎么做，连接系统还得靠 [MCP](/wiki/harness-engineering/08-mcp-tool-overload) 或命令行。技能是指令，模型可能跳步；“测试不过就不许收工”这种硬要求，交给[钩子](/wiki/harness-engineering/17-agent-hooks)。

有副作用的流程，比如部署、发消息，别让模型自己决定什么时候跑。Claude Code 里加一行 `disable-model-invocation: true`，就只能你手动调用。这是 Claude Code 自己的字段，别指望其他工具认它；Codex 有单独的开关，写在技能目录的 `agents/openai.yaml` 里。

## 别人的技能能直接装吗？

把它当一个软件包审。技能里有指令，也可能有脚本，恶意的技能可以让智能体把数据传出去或做你没想让它做的事。Anthropic 的[介绍文章](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)建议只装可信来源的。安装前至少看三样：

- 每个脚本和依赖在干什么。
- 正文里有没有让它连陌生网址的指令。
- `allowed-tools` 有没有给自己开很大的权限，这个字段能让某些工具免确认。

仓库里别人提交的技能同样要看。更多防护见[提示词注入与智能体安全](/wiki/harness-engineering/26-prompt-injection-agent-security)。

## 常见误区和不该做技能的时候

**先囤一堆技能。** 更好的顺序是先让智能体做真实任务，看它在哪卡住，缺什么补什么。

**把常识写进去。** “代码要有注释”不值得单开一个技能。

**只看它触发了。** 触发说明它找到了，不代表照着做对了。同一个任务开着和关着各跑一次，比一比结果。

只做一次的事、一句话就能说清的规矩、还没定型天天在改的流程，都先别做成技能。

## 今天就能做的一件事

回想你这周对智能体重复交代过的那段流程，照上面的模板写成一个技能，开个新会话，不提技能名，用你平时的说法让它干一次，看它会不会自己打开。

技能写顺手之后，可以接着补智能体的其他环节。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F09-agent-skills)后能保存学到哪一步，继续看免费的 AI 工程师学习内容；想对着全图挑下一站，打开 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Agent Skills 规范](https://agentskills.io/specification)：字段限制和目录结构以它为准。
- [Equipping agents with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)：三层加载的思路和安全提醒。
- [Claude Code：Skills](https://code.claude.com/docs/en/skills)：目录、调用控制和不触发时的排查。
- [Codex：Build skills](https://learn.chatgpt.com/docs/build-skills)：Codex 的加载位置和初始列表规则。

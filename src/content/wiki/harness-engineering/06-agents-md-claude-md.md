---
title: "AGENTS.md 和 CLAUDE.md 怎么写？给智能体的项目说明"
wiki: "harness-engineering"
order: 6
description: "讲清 AGENTS.md 和 CLAUDE.md 是什么、Codex 与 Claude Code 各自怎么找到并合并它们、哪些内容该写哪些别写，附一份可以照抄的项目说明模板。"
---

你大概遇到过这种事：智能体又用 `npm` 装包了，可你们项目明明用 `pnpm`。你纠正一次，它道歉，下次开新会话照样再来。它倒不是故意气你，新会话里，上次聊过什么它根本不知道。

AGENTS.md 和 CLAUDE.md 就是解决这件事的：把你不想每次重说的话写进仓库里的一个 Markdown 文件，编码智能体开工时读它。写法的要点也就一句：只写它从代码里看不出来、又经常做错的东西，短一点，具体到能检查。

## 这两个文件到底是什么？

README 是给人看的，讲项目是什么、怎么上手。[AGENTS.md](https://agents.md/) 是给智能体看的那一份，装构建命令、测试方式、代码约定这类细节。它就是普通 Markdown，没有必填字段，很多家编码工具都支持，现在由 Linux 基金会下的 Agentic AI Foundation 维护。

CLAUDE.md 是 Claude Code 自己的项目说明文件，作用一样。

它们属于 harness（模型外面那一整层）里最容易上手的一块。Mitchell Hashimoto 在[讲自己怎么用智能体的文章](https://mitchellh.com/writing/my-ai-adoption-journey)里提到，他的 Ghostty 项目里那份 AGENTS.md，每一行都来自智能体做错过的一件事。这个思路很值得抄：它像一本错题本，别当成项目百科来写。想看这个思路在整套做法里的位置，可以回到 [Harness Engineering 是什么](/wiki/harness-engineering/01-what-is-harness-engineering)。

## Codex 和 Claude Code 怎么找到它们？

写了文件，智能体没读到，等于没写。两家的规则不一样。

<!-- fig:06-load -->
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
</style><svg viewBox="0 0 360 300" role="img" aria-label="项目说明从用户级到仓库根目录再到子目录逐层加载，越靠近当前目录越具体"><rect x="14" y="8" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="29.79" font-size="14" text-anchor="middle" class="b">你自己的习惯</text><text x="180" y="48.29" font-size="13.5" text-anchor="middle" class="s">用户目录：所有项目都带上</text><path d="M190 60L190 74" class="ln"/><path d="M190 80L185.0 72.0L195.0 72.0Z" class="hd"/><rect x="36" y="80" width="310" height="52" rx="12" class="sky" stroke-width="1.6"/><text x="191" y="101.79" font-size="14" text-anchor="middle" class="b">仓库根目录</text><text x="191" y="120.29" font-size="13.5" text-anchor="middle" class="s">怎么装、怎么测、哪些不能碰</text><path d="M201 132L201 146" class="ln"/><path d="M201 152L196.0 144.0L206.0 144.0Z" class="hd"/><rect x="58" y="152" width="288" height="52" rx="12" class="mint" stroke-width="1.6"/><text x="202" y="173.79" font-size="14" text-anchor="middle" class="b">子目录</text><text x="202" y="192.29" font-size="13.5" text-anchor="middle" class="s">只对这个模块有效的规则</text><path d="M200 204L200 230" class="ln"/><path d="M200 236L195.0 228.0L205.0 228.0Z" class="hd"/><rect x="14" y="236" width="332" height="54" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="258.79" font-size="14" text-anchor="middle" class="b">拼成一份，开工前就读到</text><text x="180" y="277.29" font-size="13.5" text-anchor="middle" class="s">越靠后越具体，也越贴近手上的活</text></svg><figcaption>说明是一层层叠上去的。通用的放上面，专用的放到对应目录里。</figcaption></figure>

图里要看的是顺序：全局的先进上下文，离你当前目录越近的越靠后。

**Codex**（截至 2026 年 12 月的[官方文档](https://learn.chatgpt.com/docs/agent-configuration/agents-md)）启动时拼一次指令链：

- 先读 Codex 主目录（默认 `~/.codex`）里的 `AGENTS.override.md`，没有才读 `AGENTS.md`。
- 再从项目根目录（一般是 Git 根）一路走到当前目录，每层最多取一个文件。
- 从根往下拼接，靠近当前目录的排在后面，所以能盖过前面的说法。
- 合计大小到上限就不再往里加，默认上限是 32 KiB，配置项叫 `project_doc_max_bytes`。

**Claude Code** 的[记忆文档](https://code.claude.com/docs/en/memory)里有几条容易踩坑：

| 你的仓库里有 | 默认读什么 |
| :- | :- |
| 只有 `AGENTS.md` | `AGENTS.md` |
| 两种都有 | 只读 `CLAUDE.md` |
| `CLAUDE.md` 里导入了 `AGENTS.md` | 两份内容都进 |

这里的“有”指当前目录和它上面各层。`CLAUDE.local.md` 也算数，所以你只是想加点个人备注，可能顺手就让 `AGENTS.md` 失效了。个人全局的 `~/.claude/CLAUDE.md` 不算。直接读 `AGENTS.md` 需要 v2.1.277 或更新版本。子目录里的说明文件不在启动时加载，等它碰到那个目录里的文件才读进来。

团队里有人用 Claude Code、有人用别的工具时，最省事的做法是内容全放 `AGENTS.md`，再建一个两三行的 `CLAUDE.md`：

```markdown
@AGENTS.md

## Claude Code

Use plan mode for changes under `src/billing/`.
```

第一行是导入语法，下面只放 Claude 专用的话。改完开个新会话，跑一下 `/context all`，在 Memory files 里确认它真的加载了。

## 为什么别写成一本大手册？

很容易想：多写点总没坏处吧。OpenAI 的团队试过“一个巨大的 AGENTS.md”，他们在[那篇 harness engineering 文章](https://openai.com/index/harness-engineering/)里讲了四个失败原因：

1. 上下文是稀缺资源，大文件会把任务、代码和相关文档挤到边上。
2. 什么都标成重要，就等于什么都不重要。
3. 过期得飞快，智能体分不出哪条还算数。
4. 一整坨文字很难做机械检查，跑偏是迟早的事。

他们后来把 AGENTS.md 改成大约 100 行的目录，细节放进结构化的 `docs/` 文件夹，再用 lint（代码检查工具）和 CI 任务检查文档有没有过期、链接对不对。给新同事指路，你会递一张地图，不会递一千页的说明书。

Claude Code 文档给的建议是每个 CLAUDE.md 尽量控制在 200 行以内，越长越占上下文，也越不容易被照做。注意一个细节：用 `@` 导入拆成多个文件，看着清爽了，上下文一点没省，因为导入的内容会一起加载。想真正省，要用按路径生效的规则或者技能，见 [Agent Skills 怎么用](/wiki/harness-engineering/09-agent-skills)。背后的道理在[上下文压缩和清理](/wiki/harness-engineering/05-context-management-compaction)那篇。

## 什么该写，什么别写？

该写的：

- 怎么验证干完了：测试、类型检查、lint 的完整命令，单个测试文件怎么跑。
- 代码会误导人的地方：到处都是但新代码不该照抄的老写法。
- 仓库里看不出来的决定：错误处理用哪个封装、什么改动要单独审。
- 你已经纠正过两次的事。

别写的：

- 它读一下代码就知道的东西，比如用的什么框架。
- 多步骤的长流程，比如发版手册，放进技能。
- “写出高质量代码”这种没法检查的愿望。写“两个空格缩进”“提交前跑 `npm test`”这样的话。
- 密钥和密码。这类文件通常跟着代码进版本库。

还要记住它的边界：这些文字是给模型的背景信息，没有强制力。“不许改迁移目录”如果一次都不能破例，就用钩子或权限规则拦住，别靠加粗和大写喊话。做法见[智能体钩子怎么用](/wiki/harness-engineering/17-agent-hooks)。

## 一份能照抄的模板

拿一个前后端小项目来说，把命令和路径换成你自己的：

```markdown
# AGENTS.md

## 项目
订单管理后台。前端在 web/，接口在 api/。

## 常用命令
- 安装依赖：pnpm install
- 启动本地环境：pnpm dev
- 跑单个测试：pnpm vitest run path/to/file.test.ts
- 类型检查：pnpm tsc --noEmit
- 代码检查：pnpm lint

## 改代码时
- 只用 pnpm，不用 npm 或 yarn。
- 抛错用 api/src/lib/errors.ts 里的封装，不直接 throw 字符串。
- api/src/legacy/ 还在用，新代码不要照它的写法。
- 加生产依赖之前先问我。

## 干完的标准
- 类型检查和相关测试都通过，把命令输出贴给我看。
- 改了接口字段，同步改 docs/api.md。
- 没跑过的检查，直接说没跑。

## 不要碰
- api/migrations/ 里已经提交的文件。
- .env 开头的任何文件。

## 更多资料（用到再读）
- 架构说明：docs/architecture.md
- 发版流程：docs/release.md
```

最后一节就是“地图”：只给路径和用途，让智能体需要时自己去读。

## 写了它还是不照做，怎么查？

别急着加三个感叹号，按顺序排查：

1. 它读到了吗？用 `/context all` 看文件在不在列表里。子目录的说明要等它读到那个目录的文件才会出现。
2. 这句话够具体吗？“保持代码整洁”没法照做，“接口处理函数放在 `src/api/handlers/`”可以。
3. 有没有别处说了相反的话？全局、项目、子目录几份一起看。
4. 文件是不是太长了？一条重要规矩埋在一堆常识里，很容易被漏掉。

四项都没问题还是漏，那它大概就不该只靠文字来管。

## 常见误区

**跑一次自动生成就完事。** Claude Code 的 `/init` 能根据代码库起个草稿，之后的活主要是删行。

**只加不删。** 命令改了、目录搬了，旧说法还留着。两条指令打架时，模型可能随便挑一条。每个月翻一遍，删掉过期的。

**根目录塞下所有子项目。** 大仓库可以在子目录里各放一份，支付模块的规矩就待在支付目录。想了解 CLAUDE.md 更多的分层写法，站内有一篇 [CLAUDE.md 最佳实践](/wiki/claude-code-guide/07-claude-md-best-practices)。

什么时候不用写？一次性的小脚本、丢掉也不心疼的原型，直接在提示里说清楚就够了。

## 今天就能做的一件事

翻一下最近几次和智能体的对话，找出你纠正过两次以上的那句话，把它写成一行可检查的指令，放进项目根目录的 `AGENTS.md` 或 `CLAUDE.md`。然后开个新会话，让它做同类任务，看它还犯不犯。

想接着往下学，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F06-agents-md-claude-md)一个匠人账号，保存看到哪一篇，再继续学免费的 AI 工程师学习内容。想先看全貌的话，[AI 工程师学习路线](/learn/ai-engineer)里列得很清楚。

## 参考资料

- [AGENTS.md](https://agents.md/)：格式说明和常见问题，看看哪些工具支持。
- [Codex：Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)：查 Codex 的查找顺序、覆盖文件和大小上限。
- [Claude Code：How Claude remembers your project](https://code.claude.com/docs/en/memory)：查 CLAUDE.md 和 AGENTS.md 的加载规则。
- [Claude Code：Best practices](https://code.claude.com/docs/en/best-practices)：判断一行内容该不该留在 CLAUDE.md。
- [OpenAI：Harness engineering](https://openai.com/index/harness-engineering/)：看大团队怎么把说明文件改成目录。
- [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)：错一次补一道机制的思路来源。

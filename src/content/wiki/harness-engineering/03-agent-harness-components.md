---
title: "Agent Harness 由哪些部分组成？七个子系统逐个讲"
wiki: "harness-engineering"
order: 3
description: "按循环、模型接入、工具、记忆与上下文、安全权限、编排、扩展七个子系统，讲每块管什么、最小怎么做、做大是什么样，附自查清单。"
---

你打开某个编码智能体的源码，几百个文件扑面而来，看了半小时还在找入口。或者你自己写了个能调工具的小脚本，想“做得正经一点”，却不知道接下来该补什么。

其实 harness（模型外面那一整层）可以拆成一张零件表。这里用一篇[读了 11 个编码智能体源码的论文](https://arxiv.org/html/2609.00006)的拆法，分成七块：循环、模型接入、工具、记忆与上下文、安全与权限、编排、扩展。论文认为每个系统都得对这七块表态，哪怕表态是“这块我故意不做”。

<!-- fig:03-parts -->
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
</style><svg viewBox="0 0 360 452" role="img" aria-label="七个子系统：循环、模型接入、工具、记忆与上下文、安全与权限、编排、扩展，左边是最小做法，右边是做大之后"><text x="66" y="22" font-size="13" text-anchor="middle" class="s">子系统</text><text x="186" y="22" font-size="13" text-anchor="middle" class="s">最小做法</text><text x="296" y="22" font-size="13" text-anchor="middle" class="s">做大之后</text><rect x="8" y="34" width="112" height="46" rx="12" class="coral" stroke-width="1.6"/><text x="64" y="62.22" font-size="14.5" text-anchor="middle" class="b">循环</text><rect x="132" y="34" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="184" y="61.86" font-size="13.5" text-anchor="middle" class="b">一个 while</text><path d="M236 57L242 57" class="ln"/><path d="M248 57L240.0 62.0L240.0 52.0Z" class="hd"/><rect x="248" y="34" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="300" y="61.68" font-size="13" text-anchor="middle" class="b">事件日志驱动</text><rect x="8" y="93" width="112" height="46" rx="12" class="coral" stroke-width="1.6"/><text x="64" y="121.22" font-size="14.5" text-anchor="middle" class="b">模型接入</text><rect x="132" y="93" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="184" y="120.86" font-size="13.5" text-anchor="middle" class="b">一个接口</text><path d="M236 116L242 116" class="ln"/><path d="M248 116L240.0 121.0L240.0 111.0Z" class="hd"/><rect x="248" y="93" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="300" y="120.68" font-size="13" text-anchor="middle" class="b">多家适配加缓存</text><rect x="8" y="152" width="112" height="46" rx="12" class="sky" stroke-width="1.6"/><text x="64" y="180.22" font-size="14.5" text-anchor="middle" class="b">工具</text><rect x="132" y="152" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="184" y="179.86" font-size="13.5" text-anchor="middle" class="b">只有命令行</text><path d="M236 175L242 175" class="ln"/><path d="M248 175L240.0 180.0L240.0 170.0Z" class="hd"/><rect x="248" y="152" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="300" y="179.68" font-size="13" text-anchor="middle" class="b">几十个按需加载</text><rect x="8" y="211" width="112" height="46" rx="12" class="sky" stroke-width="1.6"/><text x="64" y="239.22" font-size="14.5" text-anchor="middle" class="b">记忆上下文</text><rect x="132" y="211" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="184" y="238.86" font-size="13.5" text-anchor="middle" class="b">消息列表</text><path d="M236 234L242 234" class="ln"/><path d="M248 234L240.0 239.0L240.0 229.0Z" class="hd"/><rect x="248" y="211" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="300" y="238.68" font-size="13" text-anchor="middle" class="b">压缩加跨会话</text><rect x="8" y="270" width="112" height="46" rx="12" class="mint" stroke-width="1.6"/><text x="64" y="298.22" font-size="14.5" text-anchor="middle" class="b">安全权限</text><rect x="132" y="270" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="184" y="297.86" font-size="13.5" text-anchor="middle" class="b">步数上限</text><path d="M236 293L242 293" class="ln"/><path d="M248 293L240.0 298.0L240.0 288.0Z" class="hd"/><rect x="248" y="270" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="300" y="297.68" font-size="13" text-anchor="middle" class="b">规则加沙箱</text><rect x="8" y="329" width="112" height="46" rx="12" class="sun" stroke-width="1.6"/><text x="64" y="357.22" font-size="14.5" text-anchor="middle" class="b">编排</text><rect x="132" y="329" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="184" y="356.86" font-size="13.5" text-anchor="middle" class="b">没有</text><path d="M236 352L242 352" class="ln"/><path d="M248 352L240.0 357.0L240.0 347.0Z" class="hd"/><rect x="248" y="329" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="300" y="356.68" font-size="13" text-anchor="middle" class="b">子智能体</text><rect x="8" y="388" width="112" height="46" rx="12" class="sun" stroke-width="1.6"/><text x="64" y="416.22" font-size="14.5" text-anchor="middle" class="b">扩展</text><rect x="132" y="388" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="184" y="415.86" font-size="13.5" text-anchor="middle" class="b">改源码</text><path d="M236 411L242 411" class="ln"/><path d="M248 411L240.0 416.0L240.0 406.0Z" class="hd"/><rect x="248" y="388" width="104" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="300" y="415.68" font-size="13" text-anchor="middle" class="b">钩子技能插件</text></svg><figcaption>每个 harness 都要对这七件事表态，哪怕态度是“先不做”。从中间那一列开始，够用就停。</figcaption></figure>

图里左边一列是七块，中间是最小做法，右边是做大之后。下面拿一个任务串起来看：让智能体修好一个失败的单元测试。

## 一张表先看全

| 子系统 | 最小做法 | 做大了的样子 |
|---|---|---|
| 循环 | 一个 while | 事件日志、并行动作 |
| 模型接入 | 调一次接口 | 多家模型、缓存、路由 |
| 工具 | 只给 bash | 几十个带类型的工具 |
| 记忆与上下文 | 历史全留着 | 压缩、跨会话记忆 |
| 安全与权限 | 限步数和花费 | 规则、审批、沙箱 |
| 编排 | 不做 | 主智能体派子智能体 |
| 扩展 | 改代码 | 钩子、技能、插件、MCP |

## 1. 循环：谁决定下一步

循环负责让模型想一步、执行一步、把结果拿回来，再决定要不要继续。什么时候停、工具报错怎么办，也归它管。

最小做法就是一个 `while`。论文里做得最省的是 Mini-SWE-Agent，大约 100 行就把七块都照顾到了（有几块极简到几乎看不见）。修测试时，它跑测试、读报错、改代码、再跑，直到通过或者碰到上限。

做大了会出现事件日志、动作并行这类东西。论文给新手的建议是先写直线循环，等独立的“每轮规则”（步数上限、花费上限、自动压缩之类）攒到三个以上再改结构。细节看[智能体循环怎么工作](/wiki/harness-engineering/04-agent-loop)。

## 2. 模型接入：和模型怎么说话

这块负责对接厂商接口、拼提示词、管缓存和思考强度、决定用哪个模型。

最小做法是一个函数：把消息列表发出去，把回复解析回来。做大了要同时支持多家接口，每个模型的脾气单独配置，还要照顾提示词缓存，不然账单会教你做人。可以接着读[成本和延迟怎么优化](/wiki/harness-engineering/23-agent-cost-latency)。

## 3. 工具：智能体的手

工具决定它能做什么，改文件是重头戏。论文建议从一个 bash 工具起步，看到具体的失败再加，比如输出老被截断了，再加专门的读写文件工具。论文统计时，做得重的 Claude Code 有 43 个带类型的工具，部分延迟加载（这一项来自流传的源码快照，和现在的正式版可能不同）。

工具不是越多越好。名字含糊、功能重叠，模型就会选错。写法看[智能体工具怎么设计](/wiki/harness-engineering/07-agent-tool-design)。

## 4. 记忆与上下文：桌面就那么大

上下文窗口像一张办公桌，摊得越满越难找东西。这块负责决定桌上放什么、什么收进抽屉、下次开工怎么找回来。

最小做法是把对话历史原样留着。短任务没问题，任务一长就得压缩或清理旧的工具输出，再往后是跨会话记忆。项目约定放哪里，看 [AGENTS.md 和 CLAUDE.md 怎么写](/wiki/harness-engineering/06-agents-md-claude-md)。

## 5. 安全与权限：什么能跑，什么要问

修个测试而已，它要是顺手删了目录呢？这块决定哪些操作直接放行、哪些要你点头、哪些一律禁止，还负责把执行环境隔离开。

最小做法只有步数和花费上限。要注意，这只能防它跑个没完，防不了它干坏事。做大了是规则文件、人工审批，加上操作系统级的沙箱（把程序关在限定的文件和网络范围里）。详见[沙箱和权限怎么设](/wiki/harness-engineering/15-sandbox-permissions)。

## 6. 编排：要不要分身

编排负责派出子智能体、协调它们、收结果。这一块可以理直气壮地空着，论文里的 Aider 按设计就是单智能体。

论文的建议是先保持单个，直到你能指出一个具体场景，比如同时查好几个方向、彼此的上下文最好隔开。见[子智能体什么时候用](/wiki/harness-engineering/11-subagents)。

## 7. 扩展：让别人往里加东西

配置、钩子（固定时机自动执行的脚本）、技能、插件、MCP（把外部服务接给模型的协议）都在这里。自己用的小脚本，改代码就是扩展。要给团队用，才值得做成配置和插件。

## 为什么别人画的图不一样？

拆法本来就没有统一标准。

- Meng 等人的[综述仓库](https://github.com/Gloriaameng/Awesome-Agent-Harness)分成六块：执行循环、工具注册表、上下文管理、状态存储、生命周期钩子、评测接口。它把“评测接口”单列，也就是把运行轨迹导出来供检查的那个口子。
- LangChain 的[清单](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)按实物列：系统提示词，工具、技能和 MCP，文件系统、沙箱、浏览器这类基础设施，编排逻辑，钩子和中间件。
- Anthropic 做托管服务时按“能不能单独换掉”来切，在[那篇工程文章](https://www.anthropic.com/engineering/managed-agents)里分成会话（只追加的事件日志）、harness（调模型和转发工具调用的循环）、沙箱（跑代码改文件的地方）。

这几种拆法和七块重叠很多，换了名字而已的地方不少。Anthropic 那种切法很值得记：日志放在 harness 外面，harness 挂了换一个，读日志接着干；沙箱挂了，当成一次工具报错处理。

论文还提到两样横跨各块的东西：人和程序操作它的界面层，以及保存对话记录、支持恢复的会话底座。画架构时别漏了。

## 我该从哪几块开始？

从循环、模型接入、一两个工具开始，外加步数上限。跑起来之后，看它在哪里摔跤，摔哪补哪。

什么时候不该自己搭这套？你只是想让工具帮你写代码，现成的编码智能体已经带了内置的那层，先把项目说明和测试配好。流程固定、步骤可预期的任务，用普通脚本加一两次模型调用就行。

常见误区有三个。一是照着大产品抄全套，结果大部分代码在伺候用不上的功能。二是以为装个框架零件就齐了，可论文里那 11 个系统的运行时都没有用通用智能体框架。三是以为限了步数就安全了。

## 自查清单

复制到项目里，逐条填“有 / 没有 / 故意不做”：

```markdown
## Harness 自查
- [ ] 循环：停止条件写在代码里（步数、花费、时间）
- [ ] 循环：工具报错会回传给模型
- [ ] 模型：模型名和参数集中在一处配置
- [ ] 工具：每个工具一句话能说清什么时候用
- [ ] 上下文：超长的工具输出会截断或落盘
- [ ] 记忆：项目约定有固定的文件
- [ ] 安全：高危命令要人确认
- [ ] 安全：代码在隔离环境里执行
- [ ] 编排：单智能体；要加子智能体先写出理由
- [ ] 扩展：加检查不用改循环主体
- [ ] 记录：每一步的工具名、参数、结果可回看
```

## 今天就能做的一件事

拿上面的清单，对着你手头的智能体（或者你常用的那个编码工具）过一遍，只挑一个“没有”的项补上。没想法的话，先补“超长输出截断”，通常几行代码的事。

想接着往下学，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F03-agent-harness-components)一个账号，学到哪一节会帮你记着，免费的 AI 工程师学习内容也能接着看。还没定方向的话，[AI 工程师学习路线](/learn/ai-engineer)可以当地图用。

## 参考资料

- [编码智能体 harness 解剖论文](https://arxiv.org/html/2609.00006)：七个子系统的定义和 11 个系统的实现对比。
- [Awesome Agent Harness](https://github.com/Gloriaameng/Awesome-Agent-Harness)：另一种六块拆法和相关论文索引。
- [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)：讲清每个零件是为补模型的哪个短板。
- [Scaling Managed Agents](https://www.anthropic.com/engineering/managed-agents)：会话、harness、沙箱分开的理由。

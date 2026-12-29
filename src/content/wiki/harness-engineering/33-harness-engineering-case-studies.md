---
title: "Harness Engineering 真实案例：OpenAI、Stripe、Anthropic 怎么做"
wiki: "harness-engineering"
order: 33
description: "看 OpenAI、Stripe、Anthropic、LangChain、Cursor 各改了 harness 的哪一处、自报了什么结果和条件，哪些做法能学，哪些不能照搬。"
---

你想说服团队花时间打磨智能体的工作环境，对方问：“有谁真的这么干过？效果呢？”

有，而且几家公司把做法写得很细。共同点是模型之外的那一层（harness）被当成正经工程在改。下面六个案例，数字全是公司或团队自己报的，条件各不相同，拿来找思路可以，别拿来互相比高低。

<!-- fig:33-cases -->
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
</style><svg viewBox="0 0 360 368" role="img" aria-label="六个团队各自动了 harness 的哪一处"><rect x="8" y="8" width="130" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="73" y="36.86" font-size="13.5" text-anchor="middle" class="b">OpenAI</text><path d="M138 32L146 32" class="ln"/><path d="M152 32L144.0 37.0L144.0 27.0Z" class="hd"/><rect x="152" y="8" width="200" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="252" y="36.86" font-size="13.5" text-anchor="middle" class="b">把仓库改成智能体看得懂</text><rect x="8" y="68" width="130" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="73" y="96.86" font-size="13.5" text-anchor="middle" class="b">Stripe</text><path d="M138 92L146 92" class="ln"/><path d="M152 92L144.0 97.0L144.0 87.0Z" class="hd"/><rect x="152" y="68" width="200" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="252" y="96.86" font-size="13.5" text-anchor="middle" class="b">把检查提前到推送之前</text><rect x="8" y="128" width="130" height="48" rx="12" class="sun" stroke-width="1.6"/><text x="73" y="156.86" font-size="13.5" text-anchor="middle" class="b">Anthropic 应用</text><path d="M138 152L146 152" class="ln"/><path d="M152 152L144.0 157.0L144.0 147.0Z" class="hd"/><rect x="152" y="128" width="200" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="252" y="156.86" font-size="13.5" text-anchor="middle" class="b">计划、生成、评审分开</text><rect x="8" y="188" width="130" height="48" rx="12" class="sun" stroke-width="1.6"/><text x="73" y="216.86" font-size="13.5" text-anchor="middle" class="b">Anthropic 编译器</text><path d="M138 212L146 212" class="ln"/><path d="M152 212L144.0 217.0L144.0 207.0Z" class="hd"/><rect x="152" y="188" width="200" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="252" y="216.86" font-size="13.5" text-anchor="middle" class="b">用任务锁让多个智能体分工</text><rect x="8" y="248" width="130" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="73" y="276.86" font-size="13.5" text-anchor="middle" class="b">LangChain</text><path d="M138 272L146 272" class="ln"/><path d="M152 272L144.0 277.0L144.0 267.0Z" class="hd"/><rect x="152" y="248" width="200" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="252" y="276.86" font-size="13.5" text-anchor="middle" class="b">收工清单和防打转提醒</text><rect x="8" y="308" width="130" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="73" y="336.86" font-size="13.5" text-anchor="middle" class="b">Cursor</text><path d="M138 332L146 332" class="ln"/><path d="M152 332L144.0 337.0L144.0 327.0Z" class="hd"/><rect x="152" y="308" width="200" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="252" y="336.86" font-size="13.5" text-anchor="middle" class="b">线上对比，按模型配工具</text></svg><figcaption>改的地方各不相同，起点都一样：先看智能体在哪里失败，再补那一处。</figcaption></figure>

图里左边是团队，右边是它主要动的那一处。

## OpenAI：让仓库对智能体可读

**背景。** [OpenAI 一个团队做了场实验](https://openai.com/index/harness-engineering/)：做一个内部测试版产品，不手写任何代码。文章 2026 年 2 月发表时已进行了五个月。

**改了哪里。** 仓库本身。大而全的 `AGENTS.md` 试过，失败了，改成约 100 行的目录，细节放进 `docs/`。分层依赖用自定义 lint 强制，报错里直接写修法。应用界面、日志、指标也接给了智能体自己查。

**自报结果。** 代码量约百万行，约 1,500 个合并的 PR，起步时三名工程师，后来增到七人；他们估计用时约为手写的十分之一。

**能学。** 智能体卡住时，先问缺了什么能力、文档或护栏，再想提示词。

**别照搬。** 那是空仓库起步。他们自己写明，这种端到端能力依赖这个仓库的特定结构和工具投入，不该假定能推广；架构几年后会不会走样，他们也还不知道。

老项目想往这个方向改，从[代码库体检](/wiki/harness-engineering/20-agent-friendly-codebase)开始。

## Stripe：固定步骤交给代码

**背景。** Stripe 的 [Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) 是无人值守的编码智能体，代码库有数亿行，不少内部库模型没见过。

**改了哪里。** 把确定的步骤和让模型发挥的步骤编排在一起，他们叫 blueprint。跑 lint、推分支这类节点只执行代码。能在本地发现的问题就别等 CI，完整 CI 最多两轮，还不过就交回给人。每次运行在隔离的开发机里，碰不到生产资源和外网。

**自报结果。** [第二篇](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)写每周合并超过 1,300 个完全由 Minions 产出的 PR，有人审查，不含手写代码。

**能学。** “每次都要做”的事写成代码，别靠提示词叮嘱。给重试设上限。

**别照搬。** 他们的底子是多年投入的开发环境和超过三百万个测试。测试稀薄的项目照样放权，会很难看。反馈怎么搭见[让智能体自己发现错误](/wiki/harness-engineering/18-feedback-loops-tests)。

## Anthropic 应用开发：做的和评的分开

**背景。** [一位 Anthropic 工程师](https://www.anthropic.com/engineering/harness-design-long-running-apps)想让 Claude 在没人干预下做出完整应用。他观察到，智能体给自己打分时偏乐观。

**改了哪里。** 分成规划、生成、评审三个角色。评审用浏览器自动化真的去点页面，每项标准有硬门槛。

**自报结果。** 用 Opus 4.5 做一个复古游戏制作器：单智能体 20 分钟、9 美元，核心的试玩功能是坏的；完整 harness 跑了 6 小时、200 美元，能玩了。这是单个任务的对比。

**能学。** 换了 Opus 4.6 后，他逐个拿掉组件看影响，去掉了分段冲刺。评审值不值得，要看任务有没有超出模型单干能稳住的范围。

**别照搬。** 贵了二十多倍。评审刚开始也会发现问题又说服自己放行，调了好几轮才堪用。细节见[自查和评审](/wiki/harness-engineering/19-self-verification-evaluator)。

## Anthropic 编译器：多个智能体抢活怎么办

**背景。** [另一位研究员让 16 个智能体](https://www.anthropic.com/engineering/building-c-compiler)从零用 Rust 写一个能编译 Linux 内核的 C 编译器。

**改了哪里。** 每个智能体一个容器，领任务时在 `current_tasks/` 写一个锁文件，靠 git 同步避免撞车。大部分力气花在测试和反馈上，日志写得便于查找。

**自报结果。** 用 Opus 4.6，两周近 2,000 个会话，API 花费约 2 万美元，产出 10 万行，能在三种架构上构建 Linux 6.9。作者也列了短板：生成的代码效率不高，新改动常弄坏旧功能。

**能学。** 验收器要非常准，否则它会认真地解错题。任务拆不开时，并行没有用：大家会撞上同一个 bug。

**别照搬。** 这是压力测试。编译器有现成的测试集和 GCC 当对照，多数业务项目没有这种好条件。

## LangChain：只改 harness 刷基准

**背景。** [LangChain 固定模型为 gpt-5.2-codex](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)，只改自己的编码智能体，测 Terminal Bench 2.0。

**改了哪里。** 读轨迹找失败。最常见的是写完自己看一遍就收工，于是加了收工前的验证清单；对同一文件反复小改，加了打转提醒。

**自报结果。** 从 52.8 提到 66.5。

**能学。** 先看失败轨迹再动手；改 harness 时固定模型，否则分不清功劳是谁的。

**别照搬。** 时间预算提醒这类做法是冲着基准的限时来的。他们也指出，这些补丁会随模型变强而过时。

## Cursor：用线上数据判断改得好不好

**背景。** [Cursor 写了自己怎么持续改 harness](https://cursor.com/blog/continually-improving-agent-harness)。

**改了哪里。** 离线评测之外做线上 A/B，看代码保留率（改动过一段时间还留在仓库里的比例）和用户下一句话的反应。按模型配编辑工具格式和提示词。工具错误按原因分类并报警。

**自报结果。** 一轮集中整治里，意外的工具调用错误降了一个数量级。这说的是错误量，不代表任务质量提高了同样幅度。

**能学。** 把工具报错当 bug 管。

**别照搬。** 线上实验要有足够流量。小团队先用固定任务集对比。

## 你的团队更像哪一个？

| 你的处境 | 先参考 | 第一步 |
| --- | --- | --- |
| 新仓库 | OpenAI | 写短目录，边界上 lint |
| 老仓库、测试多 | Stripe | 固定步骤写成代码 |
| 任务长、常做一半 | Anthropic | 加清单和独立评审 |
| 改了不知好坏 | LangChain、Cursor | 固定任务集，前后对比 |

这张表是按案例归纳的建议，不是这些公司给出的处方。两种处境都沾也正常，挑眼下最疼的那个。

## 这些案例有什么共同点？

先看清在哪失败，再补那一处。能用代码保证的不靠模型自觉。还有一条常被忽略：补丁要能拆。Anthropic 在另一篇讲 [Managed Agents](https://www.anthropic.com/engineering/managed-agents) 的文章里举过例子，为 Sonnet 4.5 加的上下文重置，到 Opus 4.5 上成了累赘。

常见误区是直接抄最复杂的那套。一个人维护的小项目，一份短说明、一条能跑的测试命令，够走很远。

套用案例前填一张卡：

```text
我们反复出现的失败：
对应哪个案例改的那一处：
他们具备、我们没有的条件：
最小的一版改动：
用哪几个真实任务前后对比：
多久后考虑拆掉：
```

动手顺序见[给现有项目搭 harness](/wiki/harness-engineering/36-harness-checklist)。

## 今天就能做的一件事

翻出智能体最近搞砸的一次任务，填上面那张卡。只填第一行和第四行也行，先把一处改动做出来。

想把这些做法慢慢练熟，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F33-harness-engineering-case-studies)，记录自己看过哪些，接着学免费的 AI 工程师内容。要准备转行，再对照一下 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [OpenAI：Harness engineering](https://openai.com/index/harness-engineering/)：仓库知识和边界怎么组织。
- [Stripe Minions 第二篇](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)：确定性节点和反馈左移。
- [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)：评审智能体怎么调、组件怎么拆。
- [Building a C compiler](https://www.anthropic.com/engineering/building-c-compiler)：多智能体并行的测试与分工。
- [Improving Deep Agents](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)：从轨迹到改动的完整过程。
- [Cursor 的 harness 改进](https://cursor.com/blog/continually-improving-agent-harness)：线上指标和按模型适配。

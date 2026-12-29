---
title: "多模型路由怎么做？什么活给什么模型"
wiki: "harness-engineering"
order: 24
description: "按步骤、按子任务、按失败升级三种路由怎么做，中途换模型要付什么代价，Claude Code 和 Codex 里怎么配子智能体的模型，以及什么时候别做。附路由表模板。"
---

改个错别字用最强的模型，心疼。查一个诡异的并发 bug 用最便宜的模型，它自信地瞎改一通，更心疼。于是你想：能不能让简单的活走便宜的，难的走强的？

能，这就叫多模型路由。做法上记住一条：按任务的边界分，别在一段对话中间换来换去。先从“这类活做错了能不能被自动发现”开始分，能发现的才放心交给便宜模型。

## 三种路由，从哪种开始

**按步骤分。** 计划用强模型，照着计划写代码用快一点的。Claude Code 里有现成的 `opusplan`：截至 2026 年 12 月的[模型配置文档](https://code.claude.com/docs/en/model-config)写明，规划模式用 `opus`，进入执行自动换成 `sonnet`。用 `/model opusplan` 就能切。怎么写一份能交给执行阶段的计划，见[计划和任务清单](/wiki/harness-engineering/10-agent-planning-todo)。

**按子任务分。** 主智能体用强模型统筹，把搜代码、翻日志、整理资料这类活派给[子智能体](/wiki/harness-engineering/11-subagents)，子智能体挂便宜模型。

**按失败升级。** 先让便宜模型做，跑检查；没过，换强模型再做一次；还不行，交给人。

<!-- fig:24-route -->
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
</style><svg viewBox="0 0 360 318" role="img" aria-label="先看任务类型，简单的走小模型，困难的走强模型；小模型没通过检查就升级一次，再不行交给人"><rect x="90" y="8" width="180" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="25.79" font-size="14" text-anchor="middle" class="b">来了一个任务</text><text x="180" y="44.29" font-size="13.5" text-anchor="middle" class="s">先看是哪一类</text><path d="M130 52L96.7093 78.2821" class="ln"/><path d="M92 82L95.2 73.1L101.4 81.0Z" class="hd"/><path d="M230 52L263.291 78.2821" class="ln"/><path d="M268 82L258.6 81.0L264.8 73.1Z" class="hd"/><rect x="8" y="82" width="168" height="58" rx="12" class="mint" stroke-width="1.6"/><text x="92" y="106.79" font-size="14" text-anchor="middle" class="b">有现成检查的</text><text x="92" y="125.29" font-size="13.5" text-anchor="middle" class="s">改格式、提取、分类</text><rect x="184" y="82" width="168" height="58" rx="12" class="sky" stroke-width="1.6"/><text x="268" y="106.79" font-size="14" text-anchor="middle" class="b">要拿主意的</text><text x="268" y="125.29" font-size="13.5" text-anchor="middle" class="s">定方案、查疑难 bug</text><path d="M92 140L92 160" class="ln"/><path d="M92 166L87.0 158.0L97.0 158.0Z" class="hd"/><path d="M268 140L268 160" class="ln"/><path d="M268 166L263.0 158.0L273.0 158.0Z" class="hd"/><rect x="8" y="166" width="168" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="92" y="193.04" font-size="14" text-anchor="middle" class="b">便宜快的模型</text><rect x="184" y="166" width="168" height="44" rx="12" class="sky" stroke-width="1.6"/><text x="268" y="193.04" font-size="14" text-anchor="middle" class="b">更强的模型</text><path d="M92 210L92 234" class="ln"/><path d="M92 240L87.0 232.0L97.0 232.0Z" class="hd"/><rect x="8" y="240" width="168" height="64" rx="12" class="plain" stroke-width="1.6"/><text x="92" y="267.79" font-size="14" text-anchor="middle" class="b">过检查了吗？</text><text x="92" y="286.29" font-size="13.5" text-anchor="middle" class="s">过了就结束</text><path d="M176 256L230 256L230 216" class="ln"/><path d="M230 210L235.0 218.0L225.0 218.0Z" class="hd"/><text x="204" y="274" font-size="13" text-anchor="start" class="s">没过，升级一次</text><path d="M320 210L320 284L302 284" class="ln"/><path d="M296 284L304.0 279.0L304.0 289.0Z" class="hd"/><text x="290" y="300" font-size="13" text-anchor="end" class="s">还不行，交给人</text></svg><figcaption>升级只有一次，再不行就找人。没有检查的地方别路由，因为你不知道便宜的做错没有。</figcaption></figure>

图里画的是后两个想法合起来的样子。入口先问这是哪类活：有现成检查的（改格式、提取、分类）走左边，要拿主意的走右边。左边做完要过检查，没过就升级一次，交给右边那个强模型；还不行就找人。直接走右边的活也一样，做完有人或有检查把关。连升三级、反复重试的链条，花的钱很容易比一开始就用强模型还多。

## 为什么中途换模型很亏

同一个对话里换模型，有两笔隐藏账。

第一笔是缓存。提示词缓存按供应商和模型分开，换了模型，之前攒下的缓存用不上，下一轮整段历史重新算。缓存的道理见[成本和延迟优化](/wiki/harness-engineering/23-agent-cost-latency)。

第二笔是“接手别人的活”。不同模型习惯的工具格式和提示写法不一样。[Cursor 的经验](https://cursor.com/blog/continually-improving-agent-harness)是：OpenAI 的模型训练时习惯用补丁格式改文件，Anthropic 的模型习惯字符串替换，给它不熟的那种，会多花推理 token、多犯错。中途切换时，新模型还得面对另一个模型留下的历史，里面可能有它根本没有的工具。

Cursor 支持中途换模型，为此在切换时补了专门的说明。即便如此，他们一般仍建议一段对话用一个模型，除非你有理由换。

所以换模型最干净的位置是子智能体：它从空白上下文开始，不带旧历史，不打乱主对话的缓存。

## 在 Claude Code 和 Codex 里怎么配

Claude Code 的子智能体是一个带头部字段的 Markdown 文件，`model` 可以写别名、完整型号，或 `inherit`（跟主对话一样）。比如放在 `.claude/agents/log-reader.md`：

```markdown
---
name: log-reader
description: 读测试日志和构建输出，找出第一个报错。只读。
tools: Read, Grep, Glob
model: haiku
---

只汇报：第一个报错的文件和行号、原始错误信息、
你认为的原因（不确定就写不确定）。不要修改任何文件。
```

按[子智能体文档](https://code.claude.com/docs/en/sub-agents)，不写 `model` 时，它按一套固定顺序决定，没有别的设置就跟主对话用同一个。所以你以为的“省钱小助手”，可能一直在用最贵的模型。

Codex 的自定义智能体是单独的 TOML 文件，项目级放 `.codex/agents/`。`name`、`description`、`developer_instructions` 三项必填，模型相关的是 `model` 和 `model_reasoning_effort`：

```toml
name = "log_reader"
description = "Read test and build logs, find the first error."
developer_instructions = """
Report the file, line and raw message of the first error.
Do not edit any file.
"""
model = "<填一个轻量模型的标识>"
model_reasoning_effort = "low"
```

[Codex 文档](https://learn.chatgpt.com/docs/agent-configuration/subagents)写明，没配置时子智能体继承父级的模型和推理强度。两段配置照文档字段写的，放进自己项目后先派一个小任务，确认实际用的模型对不对。

## 路由表怎么写

按角色写，别把型号散落在各处，换模型时只改一个地方。

```yaml
routes:
  - task: 提取、分类、改格式、读日志
    tier: fast
    check: 格式校验或脚本比对
    on_fail: strong
  - task: 按已批准的计划写代码
    tier: standard
    check: 测试 + 类型检查
    on_fail: strong
  - task: 定方案、查疑难 bug、审权限改动
    tier: strong
    check: 人工复核
    on_fail: human
limits:
  max_upgrades: 1
models:
  fast: "<型号>"
  standard: "<型号>"
  strong: "<型号>"
```

这是给你自己的 harness 读的格式，字段名随你定。关键是每一行都有 `check`。写不出检查方式的活，别交给便宜模型，因为它做错了你不知道。

## 升级时给强模型交什么

别把便宜模型那一整段挣扎原样塞过去。里面多半是错的猜测，强模型读了容易被带着走。开一个新的子智能体，给它四样东西就够：

- 原始任务和验收条件，一字不改
- 检查命令和它的实际报错
- 上一轮改了哪些文件
- 已经试过、确认没用的做法

还要决定上一轮的改动留不留。拿不准就撤掉，让它从干净的代码开始。比如便宜模型为了让测试通过，顺手放宽了一条断言，这种改动留着，强模型只会在歪的地基上接着盖。

每次升级记一笔：哪类任务、为什么没过。某一类老是要升级，就直接把它挪到强的那一档，省掉注定失败的第一次。

## 要不要用训练出来的路由器

有开源项目用模型来判断该走哪边。[RouteLLM](https://github.com/lm-sys/RouteLLM) 在强弱两个模型之间分流，作者自报在 MT Bench 这类常用评测上，最多降低 85% 成本，同时保持 GPT-4 95% 的表现。

读这个数要带上条件：评的是一问一答的查询，用的是当时那一对模型，阈值要按你自己的请求校准。一段几十步、带工具的智能体任务，难度在中途才暴露，不能直接套。

Anthropic 在[讲智能体模式的文章](https://www.anthropic.com/engineering/building-effective-agents)里说，路由适合类别分明、而且能分得准的任务。分不准，就是随机换模型。

## 什么时候别做，常见的坑

小项目别做。一天几十次调用，维护路由规则花的时间比省下的值钱。用一个够强的模型，先把事做对。

几个常见的坑：

- 没有评测就上路由，质量掉了也发现不了。先按[评测方法](/wiki/harness-engineering/21-harness-evals)攒一批题
- 只比单次价格。便宜模型多走十步、多返工两次，总账可能更高
- 把审查和验收也降级。把关的那一环最不该省
- 以为换模型只要改个名字。提示词和工具描述多半要跟着调

## 今天就能做的一件事

翻一下最近十次智能体任务，在每一条后面标两个字：“能查”或“难查”。能自动检查又反复出现的那一类，就是第一个可以交给轻量子智能体的活。

模型换得快，分活的思路耐用得多。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F24-model-routing)可以保存你的学习进度，免费的 AI 工程师内容里能接着往下学。想看这项技能放在哪个阶段，参考 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Claude Code model configuration](https://code.claude.com/docs/en/model-config)：模型别名和 opusplan。
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)：子智能体的模型字段和决定顺序。
- [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)：自定义智能体的 TOML 写法。
- [Continually improving our agent harness](https://cursor.com/blog/continually-improving-agent-harness)：换模型在工具格式和缓存上的代价。
- [RouteLLM](https://github.com/lm-sys/RouteLLM)：训练型路由器的实现和评测说明。
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)：路由模式适用的条件。

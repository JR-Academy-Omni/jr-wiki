---
title: "子智能体什么时候用？分工、上下文隔离和成本"
wiki: "harness-engineering"
order: 11
description: "子智能体主要用来隔离上下文和并行干活。讲清它适合哪些任务、为什么费 token、派活时要写哪几项，附 Claude Code 子智能体文件和派活模板。"
---

你让智能体查一个线上 bug。它翻了几十个文件，跑了测试，读了一大坨日志。等它终于找到原因，对话里塞满了这些过程，你一开始叮嘱的“别动支付模块”早被埋到底下了。

子智能体（subagent）就是干这个的：主智能体派一个帮手出去，帮手在**自己的上下文窗口**里翻资料、跑命令，回来只交一段结论。好比你让同事去档案室查东西，你要的是那一页答案，没让人把整个柜子搬到你桌上。

该不该用，先问两件事：这活会不会产出一大堆你以后不再看的东西？它能不能和别的活分开、互不干扰地做？有一个答“是”，就值得考虑。

## 它到底帮你省了什么

第一是主对话的清爽。Claude Code 的[子智能体文档](https://code.claude.com/docs/en/sub-agents)说得很直接：当一个支线任务会用搜索结果、日志、文件内容淹掉主对话，而这些东西你之后不会再引用时，就交给子智能体。Codex 的[对应文档](https://learn.chatgpt.com/docs/agent-configuration/subagents)讲的是同一个问题，管它叫上下文污染：有用的信息被中间输出埋住，会话越往后越不可靠。

第二是并行。三个模块要摸底，三个子智能体同时看，看完主智能体汇总。

<!-- fig:11-sub -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-sub" id="hxf-sub-1" checked><label for="hxf-sub-1">一个人干</label><input type="radio" name="hxf-sub" id="hxf-sub-2"><label for="hxf-sub-2">分出去查</label><div class="hxf-p"><svg viewBox="0 0 360 250" role="img" aria-label="一个智能体读完所有资料，全都留在同一个窗口"><rect x="80" y="8" width="200" height="54" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="31.15" font-size="15" text-anchor="middle" class="b">主智能体</text><text x="180" y="49.65" font-size="13.5" text-anchor="middle" class="s">记住目标，做决定</text><path d="M180 62L180 86" class="ln"/><path d="M180 92L175.0 84.0L185.0 84.0Z" class="hd"/><rect x="50" y="92" width="260" height="34" rx="8" class="sun" stroke-width="1.6"/><text x="180" y="113.86" font-size="13.5" text-anchor="middle" class="b">接口文件的全文</text><rect x="50" y="134" width="260" height="34" rx="8" class="sun" stroke-width="1.6"/><text x="180" y="155.86" font-size="13.5" text-anchor="middle" class="b">数据表定义的全文</text><rect x="50" y="176" width="260" height="34" rx="8" class="sun" stroke-width="1.6"/><text x="180" y="197.86" font-size="13.5" text-anchor="middle" class="b">旧代码的全文</text><text x="180" y="238" font-size="13" text-anchor="middle" class="s">全挤在一个窗口里</text></svg><p class="n">简单，好查错。资料一多，目标和决定就被淹没了。</p></div><div class="hxf-p"><svg viewBox="0 0 360 250" role="img" aria-label="三个子智能体各查一块，只交回结论"><rect x="80" y="8" width="200" height="54" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="31.15" font-size="15" text-anchor="middle" class="b">主智能体</text><text x="180" y="49.65" font-size="13.5" text-anchor="middle" class="s">记住目标，做决定</text><path d="M180 62L67.815 90.5216" class="ln"/><path d="M62 92L68.5 85.2L71.0 94.9Z" class="hd"/><rect x="8" y="92" width="108" height="60" rx="12" class="sky" stroke-width="1.6"/><text x="62" y="117.79" font-size="14" text-anchor="middle" class="b">查接口</text><text x="62" y="136.29" font-size="13.5" text-anchor="middle" class="s">读几十个文件</text><path d="M62 152L62 176" class="ln"/><path d="M62 182L57.0 174.0L67.0 174.0Z" class="hd"/><rect x="8" y="182" width="108" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="62" y="206.86" font-size="13.5" text-anchor="middle" class="b">一小段结论</text><path d="M180 62L180 86" class="ln"/><path d="M180 92L175.0 84.0L185.0 84.0Z" class="hd"/><rect x="126" y="92" width="108" height="60" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="117.79" font-size="14" text-anchor="middle" class="b">查数据表</text><text x="180" y="136.29" font-size="13.5" text-anchor="middle" class="s">读几十个文件</text><path d="M180 152L180 176" class="ln"/><path d="M180 182L175.0 174.0L185.0 174.0Z" class="hd"/><rect x="126" y="182" width="108" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="206.86" font-size="13.5" text-anchor="middle" class="b">一小段结论</text><path d="M180 62L292.185 90.5216" class="ln"/><path d="M298 92L289.0 94.9L291.5 85.2Z" class="hd"/><rect x="244" y="92" width="108" height="60" rx="12" class="sky" stroke-width="1.6"/><text x="298" y="117.79" font-size="14" text-anchor="middle" class="b">查旧代码</text><text x="298" y="136.29" font-size="13.5" text-anchor="middle" class="s">读几十个文件</text><path d="M298 152L298 176" class="ln"/><path d="M298 182L293.0 174.0L303.0 174.0Z" class="hd"/><rect x="244" y="182" width="108" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="298" y="206.86" font-size="13.5" text-anchor="middle" class="b">一小段结论</text><text x="180" y="244" font-size="13" text-anchor="middle" class="s">读过的原文留在各自窗口里</text></svg><p class="n">三个子智能体各读各的，只把结论交回来。主智能体的窗口保持干净，总花费通常会变多。</p></div></div><figcaption>子智能体最大的好处是把脏活的过程隔离出去。</figcaption></figure>

图里一来一回，派下去的是任务说明，拿回来的是摘要。那些翻错的文件、试错时刷屏的报错，都留在子智能体那边，你的主对话看不见，也就不会被它们带偏。还有哪些省上下文的办法，见[压缩、清理和卸载](/wiki/harness-engineering/05-context-management-compaction)。

## 要花多少 token

帮手不是免费的。每个子智能体都要自己调模型、自己读文件，Codex 文档明说它比同类的单智能体跑法更费 token。

Anthropic 在介绍自家[多智能体研究系统](https://www.anthropic.com/engineering/multi-agent-research-system)时给过两组数。按他们的数据，智能体通常消耗普通聊天大约 4 倍的 token，多智能体系统大约 15 倍。效果方面，在他们内部的研究类评测上，Claude Opus 4 带几个 Claude Sonnet 4 子智能体，比单个 Claude Opus 4 高出 90.2%。

读这两组数要留个心眼。15 倍是和聊天比，不是和单智能体比。90.2% 是研究检索任务、特定模型组合、他们自己的评测。同一篇文章也说了，多数编码任务里真正能并行的部分比研究任务少。想算你自己这笔账，可以看[成本和延迟怎么优化](/wiki/harness-engineering/23-agent-cost-latency)。

## 哪些活适合派出去

一个好记的分法：**读的活大胆派，写的活小心派**。

| 任务 | 派不派 | 原因 |
|---|---|---|
| 摸清某模块怎么工作 | 派 | 读得多，结论短 |
| 跑测试，只报失败项 | 派 | 输出又长又吵 |
| 从安全、测试等角度审代码 | 派 | 视角互不干扰 |
| 两人同改一个文件 | 别派 | 容易互相覆盖 |
| 改一行配置 | 别派 | 交代背景比改还久 |
| 需要你来回确认的设计 | 别派 | 它只能交一次结论 |

Codex 文档的建议也是从探索、测试、排查、总结这类读多写少的活开始，多个智能体同时写代码要格外当心。

还有个容易忽略的代价：普通子智能体是从零开始的，不带着你们之前聊过的内容，得花时间重新摸情况。任务各阶段要共享大量背景时，留在主对话里做更快。

## 派活要写清四件事

Anthropic 那套系统早期的主智能体，派活只给一句“研究一下半导体短缺”。结果一个子智能体跑去查 2021 年的车用芯片危机，另外两个重复查 2025 年的供应链。他们后来要求每份任务都写明：目标、输出格式、用什么工具和来源、任务边界。

照抄这个派活模板：

```text
目标：找出订单金额偶尔多算一次折扣的原因。
范围：只看 src/pricing/ 和 src/checkout/。
不要做：不改任何文件，不碰支付回调。
可用手段：读代码、跑现有测试、查 git log。
返回格式：
1. 结论（一两句）
2. 证据：文件路径加行号
3. 没查清的地方
长度：300 字以内。
```

最后两行别省。不限格式和长度，几个子智能体各交一篇长报告，主对话照样被撑爆。Claude Code 文档也专门警告过这一点。“没查清的地方”则是给它一个台阶，省得它把猜测说成结论。

子智能体说“查清了”，也别直接照单全收。怎么复核见[智能体的自查和评审](/wiki/harness-engineering/19-self-verification-evaluator)。

## Claude Code 里怎么定义一个

同一种帮手你反复在叫，就值得写成文件。项目级的放在 `.claude/agents/`，个人级的放在 `~/.claude/agents/`。文件是带 frontmatter 的 Markdown：

```markdown
---
name: log-investigator
description: 排查测试失败和错误日志时使用，只读不改
tools: Read, Grep, Glob, Bash
model: inherit
---

你负责定位失败原因。不要修改任何文件。
返回：结论、证据（路径和行号）、没查清的地方。
```

按截至 2026 年 12 月的官方文档，只有 `name` 和 `description` 是必填。`description` 决定 Claude 什么时候派给它，要写触发场景。`tools` 省略的话，它会继承子智能体能用的全部工具。注意 `Bash` 本身能改文件，上面那句“不要修改”只是请求，要硬拦得靠权限规则或钩子。

正文就是它的系统提示词，它拿不到 Claude Code 默认那套系统提示词，所以该交代的要交代。更细的设计思路可以看[子智能体怎么设计](/wiki/claude-code-guide/09-subagent-design)。

## 很多个一起干，怎么不撞车

Anthropic 有个实验让 16 个智能体[合写一个 C 编译器](https://www.anthropic.com/engineering/building-c-compiler)。它们用的办法很土：谁要做某件事，就在 `current_tasks/` 目录里写一个文本文件占坑；两个人抢同一项时，git 的同步机制会让后来的那个换一项。每个智能体在自己的容器里干活，做完合并推送。

失败的测试有很多个时，这样分工很顺，一人领一个。到了编译 Linux 内核这一步就卡住了：内核是一整个大任务，大家撞上同一个 bug，修完互相覆盖。解法是拿 GCC 当对照，随机把大部分文件交给 GCC 编，只留一小部分给新编译器，这样每个智能体面对的就是不同文件里的不同问题。

经验很朴素：**先把活切成互不相干的块，再谈并行**。切不开，人多只会添乱。Claude Code 的[智能体团队文档](https://code.claude.com/docs/en/agent-teams)同样提醒，两个队友改同一个文件会互相覆盖，要让各自负责不同的文件。需要隔离代码副本时，子智能体可以设 `isolation: worktree`，在单独的 git worktree 里干活。

## 常见误区

**给每个角色都配一个智能体。** 产品经理、架构师、测试工程师排成一排，看着热闹。每多一次交接就多丢一点信息。

**以为子智能体知道你知道的事。** 它看到的主要是那份任务说明。项目说明文件一般会加载，你们刚才口头约定的东西不会。

**任务很小也要派。** 查一个函数在哪定义，自己搜一下就完了。

**跑起来没上限。** Anthropic 早期版本出现过为简单问题开 50 个子智能体的情况。在提示词里写清“最多派几个”。

## 今天就能做的一件事

下次要跑全量测试或翻长日志时，在提示里加一句“用子智能体做，只返回失败项和原因”。然后看看主对话短了多少。

想把这些练成手上功夫，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F11-subagents)，学习进度会帮你存着，免费的 AI 工程师内容接着看。想先看全局，有一张 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)：子智能体文件的字段和适用场景。
- [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)：读多写少的起步建议和 token 代价。
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)：派活怎么写，成本有多高。
- [Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler)：大规模并行时怎么避免撞车。
- [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams)：多会话协作的限制和文件冲突。

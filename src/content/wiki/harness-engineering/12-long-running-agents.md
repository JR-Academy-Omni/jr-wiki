---
title: "让智能体跑几个小时不跑偏：长任务和断点恢复"
wiki: "harness-engineering"
order: 12
description: "长任务常见的失败方式，一次只做一小步的跑法，会话日志放在哪，崩溃后哪些动作能重做，检查点和版本控制的区别，以及怎么设预算和停止线。"
---

睡前丢给智能体一个大任务，醒来想收成果。结果它在第二个小时就偏了题，或者进程早挂了，你连它做到哪都说不清。更吓人的是：重跑一遍，那封通知邮件会不会再发一次？

让智能体稳稳跑几个小时，靠的是 harness（模型外面那一整层）做好四件事：把活切小、把进度记在不会丢的地方、恢复时分清哪些动作能重做、到线就停。指望提示词里写一句“请认真完成”是撑不住的。

## 长任务一般怎么翻车

长任务要跨很多个上下文窗口，每个新会话开场时对之前发生的事一无所知。Anthropic 打了个比方：像轮班的工程师，接班的人完全不记得上一班干了啥。

他们在[长任务实验](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)里让模型只凭一句高层指令做一个网页应用，看到了这几种翻车：

- 想一口气做完，上下文用光时功能写了一半，也没留记录
- 后来的会话看到已经做了不少，直接宣布完工
- 改了代码、跑了单元测试，就标记完成，实际端到端根本走不通

文章还提到，光靠上下文压缩（把旧对话总结一下接着用）不够。

## 跑法：开头搭一次场子，之后每次走一小步

他们的做法分两种开场提示。

**第一个会话只搭场子**：写一个能启动开发服务器的 `init.sh`，建进度文件 `claude-progress.txt`，列功能清单，做第一次 git 提交。

**后面每个会话走同一套流程**：读进度和 git 日志，启动应用做一次基本的端到端检查，挑一个没完成的功能做，测过了提交，更新进度。

先检查再开工很关键。如果应用已经是坏的还往上加功能，问题只会越滚越大。功能清单怎么写见[计划文件和任务清单](/wiki/harness-engineering/10-agent-planning-todo)，进度文件里写什么见[交接模板](/wiki/harness-engineering/13-agent-handoff)。

<!-- fig:12-long -->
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
</style><svg viewBox="0 0 360 300" role="img" aria-label="长任务分成多个会话，每次读进度、做一小步、验证、存档；中途崩溃就从最近的存档继续"><rect x="8" y="8" width="344" height="46" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="26.79" font-size="14" text-anchor="middle" class="b">第一次：搭好环境</text><text x="180" y="45.29" font-size="13.5" text-anchor="middle" class="s">任务清单、启动脚本、第一次提交</text><path d="M180 54L180 68" class="ln"/><path d="M180 74L175.0 66.0L185.0 66.0Z" class="hd"/><rect x="8" y="74" width="80" height="118" rx="12" class="mint" stroke-width="1.6"/><text x="48" y="101.04" font-size="14" text-anchor="middle" class="b">第 1 班</text><text x="48" y="119.54" font-size="13.5" text-anchor="middle" class="s">读进度</text><text x="48" y="138.04" font-size="13.5" text-anchor="middle" class="s">做一项</text><text x="48" y="156.54" font-size="13.5" text-anchor="middle" class="s">验证</text><text x="48" y="175.04" font-size="13.5" text-anchor="middle" class="s">存档</text><path d="M88 133L90 133" class="ln"/><path d="M96 133L88.0 138.0L88.0 128.0Z" class="hd"/><rect x="96" y="74" width="80" height="118" rx="12" class="mint" stroke-width="1.6"/><text x="136" y="101.04" font-size="14" text-anchor="middle" class="b">第 2 班</text><text x="136" y="119.54" font-size="13.5" text-anchor="middle" class="s">读进度</text><text x="136" y="138.04" font-size="13.5" text-anchor="middle" class="s">做一项</text><text x="136" y="156.54" font-size="13.5" text-anchor="middle" class="s">验证</text><text x="136" y="175.04" font-size="13.5" text-anchor="middle" class="s">存档</text><path d="M176 133L178 133" class="ln"/><path d="M184 133L176.0 138.0L176.0 128.0Z" class="hd"/><rect x="184" y="74" width="80" height="118" rx="12" class="coral" stroke-width="1.6"/><text x="224" y="101.04" font-size="14" text-anchor="middle" class="b">第 3 班</text><text x="224" y="119.54" font-size="13.5" text-anchor="middle" class="s">读进度</text><text x="224" y="138.04" font-size="13.5" text-anchor="middle" class="s">做一项</text><text x="224" y="156.54" font-size="13.5" text-anchor="middle" class="s">崩了</text><text x="224" y="175.04" font-size="13.5" text-anchor="middle" class="s">没存上</text><path d="M264 133L266 133" class="ln"/><path d="M272 133L264.0 138.0L264.0 128.0Z" class="hd"/><rect x="272" y="74" width="80" height="118" rx="12" class="mint" stroke-width="1.6"/><text x="312" y="101.04" font-size="14" text-anchor="middle" class="b">接着干</text><text x="312" y="119.54" font-size="13.5" text-anchor="middle" class="s">读进度</text><text x="312" y="138.04" font-size="13.5" text-anchor="middle" class="s">做一项</text><text x="312" y="156.54" font-size="13.5" text-anchor="middle" class="s">验证</text><text x="312" y="175.04" font-size="13.5" text-anchor="middle" class="s">存档</text><path d="M48 192L48 220" class="ln"/><path d="M48 226L43.0 218.0L53.0 218.0Z" class="hd"/><path d="M136 192L136 220" class="ln"/><path d="M136 226L131.0 218.0L141.0 218.0Z" class="hd"/><path d="M312 226L312 198" class="ln"/><path d="M312 192L317.0 200.0L307.0 200.0Z" class="hd"/><rect x="8" y="226" width="344" height="64" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="253.97" font-size="14.5" text-anchor="middle" class="b">放在智能体外面的存档</text><text x="180" y="272.47" font-size="13.5" text-anchor="middle" class="s">事件日志、任务清单、代码提交、进度说明</text></svg><figcaption>第 3 班崩了也不要紧，下一班从存档接着做，最多丢掉一小步。</figcaption></figure>

看图时盯住一件事：每一轮收尾时，进度都写到了对话外面。哪一轮半路断电也没关系，下一轮照着文件和提交记录接着干，丢掉的只是还没记下的那一小截。

## 会话日志放在哪

如果进度只存在运行中的进程里，进程一死就全没了。

Anthropic 介绍他们托管的 [Managed Agents](https://www.anthropic.com/engineering/managed-agents) 时，把系统拆成三块：会话（只追加不修改的事件日志）、harness（调模型、转发工具调用的循环）、沙箱（跑代码的地方）。日志放在 harness 外面，所以 harness 崩了，换一个新的实例，读回事件，从最后一条接着干。容器挂了，也只是一次工具调用报错，可以重新起一个。

自己做也是这个思路：每一步追加写一行到文件或数据库。用现成框架的话，LangGraph 的[检查点功能](https://docs.langchain.com/oss/python/langgraph/persistence)能按线程保存状态快照。注意一个坑：内存版的 `InMemorySaver` 一重启就清空，生产环境要换成数据库的实现。

## 恢复时，哪些动作可以重做

这块平时没人想，出事的时候最疼。

先认识一个词：幂等。同一个操作做一次和做五次，结果一样。读文件、把某个文件写成指定内容，是幂等的。发邮件、扣款、往表里插一条新记录，不是。

崩溃可能正好发生在“动作做完了，但还没记下来”的那一瞬间。所以对不能重做的动作，按这个顺序来：

```text
1. 先记意图：准备给订单 A123 发确认邮件，编号 send-A123-1
2. 执行动作，带上这个编号作为幂等键（对方支持的话）
3. 记结果：已发送
恢复时：看到有意图、没结果
  -> 先向对方系统查这个编号做没做过
  -> 查不到结论就停下来问人，不要猜
```

框架帮不了你全部。LangGraph 的[中断机制](https://docs.langchain.com/oss/python/langgraph/interrupts)（停下来等人确认）在恢复时，会把那个节点从头再跑一遍，中断前的代码会再执行。官方文档因此要求中断前的副作用应当幂等，或者把副作用挪到中断后面。它还提醒，停得久了，动手前要重新读一次外部状态，价格和库存可能早变了。

哪些动作该停下来问人，见[人工确认放在哪一步](/wiki/harness-engineering/16-human-in-the-loop)。

## 检查点能代替 git 吗

不能。拿 Claude Code 来说，它的[检查点](https://code.claude.com/docs/en/checkpointing)会在你每次发出提示时建一个还原点，用 `/rewind` 回退。但截至 2026 年 12 月的官方文档写得清楚，它跟踪的是用文件编辑工具改过的文件。只被 shell 命令改过的文件不在里面，比如脚本直接生成或覆盖的文件。子智能体改的文件，多数情况下也还原不全。数据库写入、发出去的请求就更不用说了。

| | 检查点 | git 提交 |
|---|---|---|
| 用来干嘛 | 会话内快速撤回 | 长期版本历史 |
| 覆盖范围 | 有限，见上文 | 提交进去的文件 |
| 换人换机器 | 不适合 | 适合 |

所以长任务里照样要让它每完成一项就提交一次。Anthropic 的实验里，这让模型能用 git 撤掉改坏的代码，回到能跑的状态。

## Ralph 循环是什么

一句话：用一个 `while` 死循环反复把同一份提示词喂给编码智能体，每轮只做一件事，状态全靠仓库里的文件传下去。

提出者 Geoffrey Huntley 在[原文](https://ghuntley.com/ralph/)里也交代了代价：你可能一觉醒来面对一个编译不过的代码库，得自己判断是回滚重跑还是想办法救。他认为它适合从零起步的新项目。放进有真实用户的老仓库、又不设任何限制，风险很大。

## 预算和停止线

没有停止线的长任务，等于把信用卡交给一个不会累的实习生。开跑前把这几条写死在代码里：

```text
最多轮数：        到了就停，写交接
最长运行时间：    到了就停
最多花费/token：  到了就停
连续同样的报错：  3 次，停下来报告
不可逆动作：      一律停下等人确认
正常结束：        清单全部通过，且验收命令退出码为 0
```

这些数字按你的任务定。[一篇分析多套 harness 源码的论文](https://arxiv.org/html/2609.00006)记录到，Hermes 默认给每条用户请求 90 次迭代的预算，用完时还留一次机会让模型做总结。这个“收尾机会”值得抄：被硬切断的任务连做到哪都没交代。

## 什么时候不用这么重

十分钟能做完、失败了重跑一遍也无所谓的任务，一个会话就够。初始化、日志、恢复逻辑都有维护成本。

另外，有些补丁会过期。Anthropic 的[后续文章](https://www.anthropic.com/engineering/harness-design-long-running-apps)提到，早先需要靠整段重置上下文来撑长任务，换到 Opus 4.5 后那个毛病基本消失，重置就拿掉了。隔一阵子回头看看哪些机制还在起作用。

## 今天就能做的一件事

翻一下你的智能体能调用的工具，给每个标上“可重做”或“不可重做”。不可重做的那几个，先加上执行前记一笔。想亲手写一遍恢复逻辑，跟着[崩溃恢复动手教程](/wiki/harness-engineering/31-resumable-agent-tutorial)走。

教程跟到一半要去忙别的也没关系，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F12-long-running-agents)一个账号能把学习进度存下来，之后接着学免费的 AI 工程师内容。想知道这块在整条路上的位置，看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：初始化加增量推进的完整做法。
- [Scaling Managed Agents](https://www.anthropic.com/engineering/managed-agents)：会话、harness、沙箱为什么要分开。
- [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)：恢复时重跑代码和幂等的要求。
- [Claude Code checkpointing](https://code.claude.com/docs/en/checkpointing)：检查点覆盖和不覆盖什么。
- [Ralph](https://ghuntley.com/ralph/)：循环跑智能体的原始做法和代价。

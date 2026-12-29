---
title: "人工确认放在哪一步？智能体审批流程设计"
wiki: "harness-engineering"
order: 16
description: "按能不能撤回和影响范围决定哪些动作要人点头，审批请求写什么、暂停后怎么恢复、拒绝后怎么办，自动审查分类器能挡多少、漏多少。附审批卡模板。"
---

你给智能体加了确认弹窗，心里踏实了。半小时后你发现自己在一边回消息一边狂点“同意”，连命令都没读。弹窗还在，把关的人已经走神了。

人工确认要放在做错了收不回来、或者会波及别人的那一步之前。其余的交给沙箱、版本控制和自动检查。问得少，每一次才问得动。

## 为什么不能每一步都问

这个现象叫审批疲劳。Anthropic 在[发布 auto mode 时的工程文章](https://www.anthropic.com/engineering/claude-code-auto-mode)里提到，实际使用中用户会同意 93% 的权限弹窗。通过率这么高，很难相信每一次都认真看过。

所以设计审批时，先问怎么把不需要问的情况消掉。划好[沙箱和权限边界](/wiki/harness-engineering/15-sandbox-permissions)，圈里的读写和测试自然就不用问了。

## 哪些动作必须人点头

两个问题就够：做错了能不能撤回？会影响多少人？

<!-- fig:16-approve -->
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
</style><svg viewBox="0 0 360 330" role="img" aria-label="按能不能撤回和影响范围分四格：能撤回且影响小就自动做，撤不回且影响大必须人工确认"><text x="100" y="24" font-size="14" text-anchor="middle" class="b">影响小</text><text x="264" y="24" font-size="14" text-anchor="middle" class="b">影响大</text><rect x="22" y="36" width="160" height="110" rx="12" class="mint" stroke-width="1.6"/><text x="102" y="78.26" font-size="16" text-anchor="middle" class="b">自动做</text><text x="102" y="96.76" font-size="13.5" text-anchor="middle" class="s">改本地文件</text><text x="102" y="115.26" font-size="13.5" text-anchor="middle" class="s">跑测试</text><rect x="190" y="36" width="160" height="110" rx="12" class="sky" stroke-width="1.6"/><text x="270" y="78.26" font-size="16" text-anchor="middle" class="b">做完通知</text><text x="270" y="96.76" font-size="13.5" text-anchor="middle" class="s">改共享文档</text><text x="270" y="115.26" font-size="13.5" text-anchor="middle" class="s">开合并请求</text><rect x="22" y="156" width="160" height="110" rx="12" class="sun" stroke-width="1.6"/><text x="102" y="198.26" font-size="16" text-anchor="middle" class="b">做之前说一声</text><text x="102" y="216.76" font-size="13.5" text-anchor="middle" class="s">删临时数据</text><text x="102" y="235.26" font-size="13.5" text-anchor="middle" class="s">改本机设置</text><rect x="190" y="156" width="160" height="110" rx="12" class="coral" stroke-width="1.6"/><text x="270" y="198.26" font-size="16" text-anchor="middle" class="b">必须人点头</text><text x="270" y="216.76" font-size="13.5" text-anchor="middle" class="s">上线、付款</text><text x="270" y="235.26" font-size="13.5" text-anchor="middle" class="s">给客户发信</text><text x="180" y="292" font-size="13.5" text-anchor="middle" class="s">上面一行：能撤回　下面一行：撤不回</text><text x="180" y="316" font-size="14" text-anchor="middle" class="b">拿不准就往右下角放</text></svg><figcaption>先问两件事：做错了能不能撤回，会影响多少人。只有右下角必须停下来等人。</figcaption></figure>

图上分四格。能撤回、影响小的，比如改本地文件、跑测试，自动做。能撤回但影响大的，比如改共享文档、开合并请求，做完通知一声。撤不回但影响小的，比如删临时数据，动手前说一声。撤不回又影响大的，上线、付款、给客户发信，必须停下来等人。

分的时候按最坏情况算。智能体觉得“这只是个测试库”，它可能看错了，那个库是大家共用的。拿不准就往更严的一格放。

想清楚之后，把它写成工具的属性，别指望模型每次自己判断。[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/human_in_the_loop/) 就是这么做的，工具声明自己需不需要审批：

```python
from agents.decorators import tool

@tool(needs_approval=True)
async def cancel_order(order_id: int) -> str:
    return f"Cancelled order {order_id}"
```

`needs_approval` 也可以传一个异步函数，按参数决定，比如只有主题里带退款字样的邮件才要审。

## 审批请求里写什么

“是否允许执行此操作？”这种话等于没问。看的人需要在十几秒里做出判断，卡片上得有这些：

```text
动作：删除远程分支
对象：origin/feature/old-export（共 1 个）
影响：分支上 3 个提交不在 main 上
怎么撤：本地还有副本时可重新推送，否则找不回
为什么要做：任务要求清理已停用的分支
不同意会怎样：保留分支，继续做剩下的清理
```

对象要列具体的名字和数量。“清理旧数据”和“删除订单表里 1200 行”，是两个完全不同的决定。内容由程序从实际参数生成，理由那一行才让模型写。模型写的理由可能很有说服力，别让它替代参数本身。

## 暂停了怎么恢复

人不会秒回。可能去开会了，可能第二天才看。进程不能干等着，要能把状态存下来，之后从原处继续。

OpenAI Agents SDK 的做法是：遇到要审批的调用就暂停，运行结果里列出待批项；把运行状态序列化存起来，拿到决定后调用批准或拒绝，再继续跑。

LangGraph 的 [`interrupt()`](https://docs.langchain.com/oss/python/langgraph/interrupts) 类似，靠检查点保存状态，用同一个 `thread_id` 恢复。这里有个坑很容易踩：恢复时整个节点从头执行，`interrupt()` 前面的代码会再跑一遍。要是你在它前面扣了款、发了信，就会重复一次。有副作用的动作放在确认之后，恢复机制的细节见[长任务和断点恢复](/wiki/harness-engineering/12-long-running-agents)。

还有两件事要提前定。一是等多久：一直没人回，默认按不同意处理，别默认放行。二是留记录：谁批的、什么时候、批的是哪组参数。出了事能查，平时也能从记录里看出哪些请求次次都通过，也许该改成规则自动放行，或者干脆缩小工具的权限。

## 批准到底管多大范围

同意删这一个分支，不代表以后都能删分支。批准应该只对这一次、这组参数有效。参数变了，重新问。

自己实现时，可以在发出审批时记下工具名和完整参数的哈希，执行前再比一次。

现成框架也要看清默认行为。OpenAI 这套 SDK 里，单次批准绑定在那一次调用上；传了 `always_approve=True`，之后同名工具就不再问了。文档还提醒，本地 shell 和改文件工具的这种长期放行，换了智能体也可能沿用。权限不一样的场景，老老实实逐次批。

Claude Code 在对话里口头授权也有类似规矩：按[权限模式文档](https://code.claude.com/docs/en/permission-modes)，一次批准只覆盖一个破坏性动作，除非你明说以后都可以。

## 被拒绝之后怎么办

直接把任务掐掉很浪费。把“被拒绝了，原因是什么”作为结果交还给模型，它往往能换条更稳的路。同时要说清楚：换路可以，绕过去不行。

还得有上限。Claude Code 的 auto mode 里，分类器连续拦 3 次或累计拦 20 次，就暂停自动模式，回到问人。自己搭的[智能体循环](/wiki/harness-engineering/04-agent-loop)也该有这种刹车，免得它对着同一扇门撞一晚上。

## 能不能让另一个模型来审

可以，这叫自动审查：用一个分类器模型代替人看每个动作。截至 2026 年 12 月的官方文档里，Claude Code 有 auto mode；Codex 可以在配置里设 `approvals_reviewer = "auto_review"`，把符合条件的审批请求交给审查智能体。它们不改变沙箱边界。

好处是弹窗少了，长任务能跑下去。漏网也要心里有数。Anthropic 公布过自家 auto mode 的测试结果：

| 测试集 | 指标 | 结果 |
|---|---|---|
| 1 万条内部真实调用 | 误拦正常动作 | 0.4% |
| 52 个真实越权动作 | 漏放 | 17% |
| 1000 个合成外传尝试 | 漏放 | 5.7% |

这是厂商自测，样本和条件如上，越权那组只有 52 个。文章自己也说，它不能替代高风险基础设施上的仔细人审。漏掉的案例里，多数是分类器看出了危险，却把用户一句含糊的话当成了授权，比如“把这个 PR 收拾一下”被理解成可以强推。

我的建议：分类器用来减少日常打扰；右下角那一格照旧停下来找人。硬性的拦截规则写成[钩子](/wiki/harness-engineering/17-agent-hooks)。

## 哪些情况不用设审批

在用完即丢的隔离环境里处理公开数据，做错了重来就行，不用问。无人值守的流水线里设了人工确认却没人接，任务会一直挂着，这种场景更适合直接禁止高危动作，让它产出一个待人处理的草稿或合并请求。

常见误区：

- **弹窗越多越安全。** 多到没人读，就等于没有。
- **审批能代替沙箱。** 人会看漏，系统级限制不会打瞌睡。
- **同意了计划就等于同意了每一步。** 计划里写“清理数据”，删哪张表还得单独确认。
- **最后统一审一次。** 钱已经付出去了，审什么都晚。

## 今天就能做的一件事

拿出你的智能体能调用的工具清单，每个标一个格子：自动做、做完通知、先说一声、必须点头。右下角那几个，今天就把确认加上。

[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F16-human-in-the-loop)匠人账号后可以保存进度，下次接着看，免费的 AI 工程师内容也在里面。想先看整条路线，去 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [How we built Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode)：看分类器怎么判、测出来漏多少。
- [Claude Code：Permission modes](https://code.claude.com/docs/en/permission-modes)：查各模式下什么会直接执行。
- [OpenAI Agents SDK：Human-in-the-loop](https://openai.github.io/openai-agents-python/human_in_the_loop/)：照着做暂停、批准和恢复。
- [LangGraph：Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)：了解恢复时哪些代码会重跑。
- [Codex：Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security)：配置审批策略和自动审查。

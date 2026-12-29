---
title: "工作流还是智能体？什么时候用固定流程"
wiki: "harness-engineering"
order: 43
description: "用同一张退款工单对比一次调用、固定流程、分流和智能体四种做法，讲清各自适合什么、怎么混着用，附一份可照抄的判断清单。"
---

需求一来，很多人第一反应是“上智能体吧”。听着带劲，做着做着就发现：同样的输入，今天走三步，明天走十一步，账单和排查时间一起往上涨。

先给答案：步骤你事先写得出来，就用固定流程；要走几步、下一步干什么得看现场情况，才考虑智能体。Anthropic 的建议是[先找最简单的方案](https://www.anthropic.com/engineering/building-effective-agents)，确实需要时再加复杂度，有时候这意味着根本不用做智能体。

## 工作流和智能体差在哪？

差在“下一步由谁决定”。

按 Anthropic 的分法，工作流（workflow）是用写好的代码路径来编排模型和工具；智能体（agent）是模型自己决定过程和工具怎么用。LangChain 的 LangGraph 文档说法很接近：工作流有[预先确定的代码路径](https://docs.langchain.com/oss/python/langgraph/workflows-agents)，智能体则是动态的。

打个比方，工作流像地铁，站点和顺序早定好了；智能体像打车，你只说目的地，路怎么走司机看着办。地铁准时、票价清楚，但到不了小巷子。

智能体的骨架其实很朴素，就是模型在循环里调工具、看结果、再决定。循环本身的细节看[智能体循环怎么工作](/wiki/harness-engineering/04-agent-loop)。

## 一张退款工单，四种做法

拿一条“客户要退款”的工单来说。点图上的按钮，看同一件事怎么做。

<!-- fig:43-flow -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-flow" id="hxf-flow-1" checked><label for="hxf-flow-1">一次调用</label><input type="radio" name="hxf-flow" id="hxf-flow-2"><label for="hxf-flow-2">固定流程</label><input type="radio" name="hxf-flow" id="hxf-flow-3"><label for="hxf-flow-3">分流</label><input type="radio" name="hxf-flow" id="hxf-flow-4"><label for="hxf-flow-4">智能体</label><div class="hxf-p"><svg viewBox="0 0 360 284" role="img" aria-label="一次调用：工单和政策一起给模型，写出回复草稿"><rect x="50" y="80" width="260" height="40" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="105.04" font-size="14" text-anchor="middle" class="b">工单加退款政策，写一封草稿</text><text x="90" y="231" font-size="13.5" text-anchor="end">灵活</text><rect x="106" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="160" y="216" width="48.0" height="20" rx="4" class="f-line"/><rect x="214" y="216" width="48.0" height="20" rx="4" class="f-line"/><rect x="268" y="216" width="48.0" height="20" rx="4" class="f-line"/><text x="90" y="263" font-size="13.5" text-anchor="end">好预测</text><rect x="106" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="160" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="214" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="268" y="248" width="48.0" height="20" rx="4" class="f-sky"/></svg><p class="n">不查订单，不动钱，人看过再发。</p></div><div class="hxf-p"><svg viewBox="0 0 360 284" role="img" aria-label="固定流程：查订单、套规则、写回复"><rect x="50" y="8" width="260" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="33.04" font-size="14" text-anchor="middle" class="b">代码：查订单</text><path d="M180 48L180 74" class="ln"/><path d="M180 80L175.0 72.0L185.0 72.0Z" class="hd"/><rect x="50" y="80" width="260" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="105.04" font-size="14" text-anchor="middle" class="b">代码：套退款规则</text><path d="M180 120L180 146" class="ln"/><path d="M180 152L175.0 144.0L185.0 144.0Z" class="hd"/><rect x="50" y="152" width="260" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="177.04" font-size="14" text-anchor="middle" class="b">模型：写回复</text><text x="90" y="231" font-size="13.5" text-anchor="end">灵活</text><rect x="106" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="160" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="214" y="216" width="48.0" height="20" rx="4" class="f-line"/><rect x="268" y="216" width="48.0" height="20" rx="4" class="f-line"/><text x="90" y="263" font-size="13.5" text-anchor="end">好预测</text><rect x="106" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="160" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="214" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="268" y="248" width="48.0" height="20" rx="4" class="f-line"/></svg><p class="n">顺序永远一样，模型只写最后那封回复。</p></div><div class="hxf-p"><svg viewBox="0 0 360 284" role="img" aria-label="分流：先判断类型，再走各自的流程"><rect x="80" y="8" width="200" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="35.04" font-size="14" text-anchor="middle" class="b">先判断是哪一类</text><path d="M130 52L67.1716 88.9579" class="ln"/><path d="M62 92L66.4 83.6L71.4 92.3Z" class="hd"/><rect x="8" y="92" width="108" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="62" y="119.04" font-size="14" text-anchor="middle" class="b">退款</text><path d="M62 136L62 144" class="ln"/><path d="M62 150L57.0 142.0L67.0 142.0Z" class="hd"/><rect x="8" y="150" width="108" height="42" rx="12" class="sky" stroke-width="1.6"/><text x="62" y="175.86" font-size="13.5" text-anchor="middle" class="b">专门的流程</text><path d="M180 52L180 86" class="ln"/><path d="M180 92L175.0 84.0L185.0 84.0Z" class="hd"/><rect x="126" y="92" width="108" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="119.04" font-size="14" text-anchor="middle" class="b">故障</text><path d="M180 136L180 144" class="ln"/><path d="M180 150L175.0 142.0L185.0 142.0Z" class="hd"/><rect x="126" y="150" width="108" height="42" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="175.86" font-size="13.5" text-anchor="middle" class="b">专门的流程</text><path d="M230 52L292.828 88.9579" class="ln"/><path d="M298 92L288.6 92.3L293.6 83.6Z" class="hd"/><rect x="244" y="92" width="108" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="298" y="119.04" font-size="14" text-anchor="middle" class="b">咨询</text><path d="M298 136L298 144" class="ln"/><path d="M298 150L293.0 142.0L303.0 142.0Z" class="hd"/><rect x="244" y="150" width="108" height="42" rx="12" class="sky" stroke-width="1.6"/><text x="298" y="175.86" font-size="13.5" text-anchor="middle" class="b">专门的流程</text><text x="90" y="231" font-size="13.5" text-anchor="end">灵活</text><rect x="106" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="160" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="214" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="268" y="216" width="48.0" height="20" rx="4" class="f-line"/><text x="90" y="263" font-size="13.5" text-anchor="end">好预测</text><rect x="106" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="160" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="214" y="248" width="48.0" height="20" rx="4" class="f-line"/><rect x="268" y="248" width="48.0" height="20" rx="4" class="f-line"/></svg><p class="n">工单种类多，又分得清时用它。</p></div><div class="hxf-p"><svg viewBox="0 0 360 284" role="img" aria-label="智能体：模型自己决定下一步，查到能下结论为止"><rect x="50" y="8" width="260" height="40" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="33.04" font-size="14" text-anchor="middle" class="b">模型决定下一步</text><path d="M180 48L180 74" class="ln"/><path d="M180 80L175.0 72.0L185.0 72.0Z" class="hd"/><rect x="50" y="80" width="260" height="40" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="105.04" font-size="14" text-anchor="middle" class="b">查订单、查物流或问客户</text><path d="M180 120L180 146" class="ln"/><path d="M180 152L175.0 144.0L185.0 144.0Z" class="hd"/><rect x="50" y="152" width="260" height="40" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="177.04" font-size="14" text-anchor="middle" class="b">看结果，够了就停</text><text x="90" y="231" font-size="13.5" text-anchor="end">灵活</text><rect x="106" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="160" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="214" y="216" width="48.0" height="20" rx="4" class="f-sky"/><rect x="268" y="216" width="48.0" height="20" rx="4" class="f-sky"/><text x="90" y="263" font-size="13.5" text-anchor="end">好预测</text><rect x="106" y="248" width="48.0" height="20" rx="4" class="f-sky"/><rect x="160" y="248" width="48.0" height="20" rx="4" class="f-line"/><rect x="214" y="248" width="48.0" height="20" rx="4" class="f-line"/><rect x="268" y="248" width="48.0" height="20" rx="4" class="f-line"/><path d="M310 172L344 172L344 28L316 28" class="ln" stroke-dasharray="5 5"/><path d="M310 28L318.0 23.0L318.0 33.0Z" class="hd"/></svg><p class="n">走几步事先不知道。退钱之前仍然要停下来问人。</p></div></div><figcaption>同一张退款工单的四种做法。格子只表示相对高低，不是测出来的分数。</figcaption></figure>

**一次调用。** 把工单和退款政策一起给模型，让它写一封回复草稿，人看过再发。它不查订单、不动钱。很多时候这就够了，Anthropic 也说，把单次调用配上检索和几个好例子，对不少应用已经足够。

**固定流程。** 代码写死三步：查订单、套退款规则、让模型写回复。顺序永远不变，规则判断交给代码，模型只负责需要组织语言的那段。中间还能加检查点，比如订单没查到就直接停。这就是常说的提示链（prompt chaining）。

**分流。** 工单五花八门时，先让模型或分类器判断类型：退款、技术故障、一般咨询，再各走各的流程。这叫路由（routing）。好处是每条路的提示词可以写得很专，改退款话术不会把故障排查带歪。前提是类型分得清，分类本身也要能分得准。

**智能体。** 客户写的是“上个月那单好像扣了两次，东西还少一件”。要查几笔订单？要不要看物流？要不要反问客户？事先说不准。这时给模型查订单、查物流、追问客户几个工具，让它查到能给结论为止。退钱这种动作，仍然建议停下来等人点头，做法见[人工确认放在哪一步](/wiki/harness-engineering/16-human-in-the-loop)。

从左到右，灵活度越来越高，可预测性越来越低，token 通常也越花越多。

## 另外两种常见编排

图里是四种，实际还有别的积木。并行（parallelization）是把互不依赖的子任务同时跑，或让同一个问题跑几遍再投票，比如用几个不同的提示词审同一段代码。编排者加工人（orchestrator-workers）是由一个模型临时拆任务、派出去、再汇总，适合事先不知道要改几个文件这类活。还有评审加改进（evaluator-optimizer）：一个写，一个挑毛病，改到过关。它在评判标准清楚、多改一轮确实更好时才划算。

这些可以自由组合。先分流，某一路里再并行，完全没问题。只是每多一层，出错时要翻的记录就多一层。

## 灵活要花多少钱？

Anthropic 在讲自家多智能体研究系统的文章里给过一个参照：[按他们的数据](https://www.anthropic.com/engineering/multi-agent-research-system)，智能体用的 token 大约是普通聊天的 4 倍，多智能体系统大约是 15 倍。这是他们自己产品上的统计，你的场景倍数可能完全不同，但方向值得记住。

除了钱，还有错误会累积。第二步查错了订单，后面五步可能都建立在错的东西上。所以 Anthropic 提醒，上智能体要在沙箱里充分测试，并配好护栏。

停止条件也得你来定。比如 OpenAI Agents SDK 有[最大轮数限制](https://openai.github.io/openai-agents-python/running_agents/) `max_turns`，截至 2026 年 12 月的文档里默认是 10，超了默认抛异常。自己写循环时，照样要设上限。

## 能不能两个都要？

能，而且这往往是实用的做法。

Stripe 介绍过他们的[编码智能体 Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)，编排方式叫 blueprint（蓝图）：一张流程图里，有些节点跑智能体循环，比如实现任务、修 CI 报错；有些节点纯跑代码，一次模型都不调，比如跑代码检查、推送改动。按他们的经验，能预料到的小决定写成代码，省 token，也让智能体少一些出错的机会。

放回退款工单：身份核对、金额上限、记日志这些写成固定步骤；只有“弄清到底哪里出了问题”那一段交给智能体，并且只给它只读工具。

用伪代码画出来大概是这样，没有实际运行过，只看结构：

```python
def handle_ticket(ticket):
    customer = verify_identity(ticket)      # 固定：代码
    kind = classify(ticket)                 # 一次模型调用
    if kind == "simple_refund":
        order = find_order(customer, ticket)
        result = apply_refund_rules(order)  # 固定：代码
    else:
        result = run_agent(                 # 只有这段自由发挥
            ticket, tools=READ_ONLY, max_turns=10)
    draft = write_reply(ticket, result)
    return wait_for_approval(draft, result)
```

## 怎么判断该用哪种？

照着这张清单从上往下问，哪一条先答“是”就停在哪。

```text
1. 一次调用加上资料和例子，质量够了吗？        够 → 一次调用
2. 步骤和顺序能在动手前写出来吗？              能 → 固定流程
3. 有几类明显不同的输入，且分得准吗？          是 → 分流
4. 步数猜不出来，路径没法写死吗？              是 → 往下问
5. 每一步能从环境拿到真实反馈吗？
   （查询结果、测试通过与否、接口返回）
6. 做错了能撤回，或者动手前有人把关吗？
7. 这件事的价值盖得住多花的 token 吗？
   5 到 7 全是“是” → 智能体
   有一个“否”     → 缩小范围，退回固定流程
```

清单里第 5 条最容易被跳过。智能体靠每一步拿到的真实结果判断自己走得对不对。写代码能跑测试，查订单能看到返回值，这类任务它有东西可以对照着纠偏。如果是“帮我把方案写得更打动人”，环境不会告诉它对错，多转几圈往往只是多花钱。

## 什么时候别用智能体？

- 要求每次处理方式一模一样，比如对账、按规则算费用。规则能写成代码，就让代码算。
- 用户在等着，几秒内必须回话。多轮循环通常拖得很久。
- 出错代价高又没法撤回，也没人审。
- 你还说不清什么算做完。模型也猜不出来。

## 几个常见误区

**“智能体更高级，所以效果更好。”** 复杂度只有在测出来确实变好时才值得加。先拿二十来个真实工单跑简单版本，记下哪里失败，再决定加什么。测法参考[怎么评测 harness](/wiki/harness-engineering/21-harness-evals)。

**“用了框架就不用懂底下。”** 框架能省样板代码，但也可能把实际发出去的提示词藏起来，排查时很头疼。用之前看一眼它到底发了什么。

**“固定流程里没有智能。”** 流程固定的是顺序，每个节点里照样可以让模型理解语言、做分类、写回复。

**“选定了就不能换。”** 可以一段一段换。固定流程里哪个节点老是兜不住意外情况，就只把那个节点改成带上限的智能体循环。想动手写一个循环，可以看[从零写智能体](/wiki/ai-agent-guide)。

## 今天就能做的一件事

挑一个你正打算做成智能体的需求，在纸上写出它的步骤。写得出来的部分圈起来，那些用代码做；圈不住的部分，才是智能体的活。很多时候圈完你会发现，剩下的地方比想象中小得多。

想接着学，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F43-workflow-vs-agent)一个账号，保存学习进度，继续看免费的 AI 工程师学习内容。还没想好从哪开始的话，先翻翻[AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)：分清工作流和智能体，几种常见编排模式各适合什么。
- [LangGraph：Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：同样这几种模式的代码写法。
- [Stripe Minions 第二篇](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)：看固定节点和智能体节点怎么混编。
- [Anthropic 多智能体研究系统](https://www.anthropic.com/engineering/multi-agent-research-system)：了解智能体在 token 上的代价。
- [OpenAI Agents SDK：Running agents](https://openai.github.io/openai-agents-python/running_agents/)：看一个现成的循环怎么停下来。

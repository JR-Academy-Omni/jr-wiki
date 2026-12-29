---
title: "智能体工具怎么设计？名字、参数、返回值和报错"
wiki: "harness-engineering"
order: 7
description: "用查订单这个功能对比坏工具和好工具的定义，讲清名字、参数、返回值、报错和输出长度怎么设计，以及怎么用评测任务去改工具描述。"
---

接口写好了，接给智能体，结果它要么不调用，要么调错，要么拿回一大坨 JSON 然后开始胡说。你盯着日志纳闷：文档明明写得清清楚楚啊。

问题多半出在这份接口是给程序员设计的。给模型用的工具要换个思路：名字让它一眼知道干什么，参数不容易填错，返回的东西刚好够它做下一步，出错了告诉它怎么改。

## 给模型的工具和普通 API 差在哪？

工具（tool）就是你告诉模型“有这么个函数可以叫”：一个名字、一段描述、一份参数结构。模型决定调不调、填什么，你的代码负责真正执行。整个来回在[智能体循环](/wiki/harness-engineering/04-agent-loop)里发生。

普通 API 的调用方是代码，每次行为一样，参数错了程序员看文档改一次就好。模型不一样，它每次靠读描述来猜。Anthropic 在[写给智能体的工具](https://www.anthropic.com/engineering/writing-tools-for-agents)一文里观察到一个常见错误：把现有接口原样包一层就丢给智能体。

SWE-agent 的作者们把这件事说得更直接。[他们的论文](https://arxiv.org/abs/2405.15793)认为，语言模型智能体是一类新的“终端用户”，有自己的能力和短板，值得为它专门做一套界面，他们叫它 ACI（agent-computer interface，智能体与计算机的接口）。论文发现界面怎么设计，会影响智能体的表现。你可以把它当成给一位新用户做产品：这位用户读得快，但记性有限，也不会跑过来问你。

## 一个查订单的坏设计，长什么样？

拿客服场景来说，用户问“我的包裹到哪了”。照着后端接口包出来的工具大概是这样：

```json
[
  {
    "name": "get",
    "description": "Get data by id.",
    "input_schema": {
      "type": "object",
      "properties": {
        "id": { "type": "string" },
        "type": { "type": "string" }
      }
    }
  }
]
```

毛病一眼能数出好几个。`get` 到底拿什么？`id` 是订单号还是客户号？`type` 能填哪些值？用户手上只有邮箱和“上周买的耳机”，这个工具根本用不上。就算查到了，返回的往往是整行数据库记录，一堆内部编号和时间戳。

<!-- fig:07-tool -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-tool" id="hxf-tool-1" checked><label for="hxf-tool-1">照搬接口</label><input type="radio" name="hxf-tool" id="hxf-tool-2"><label for="hxf-tool-2">给模型设计</label><div class="hxf-p"><svg viewBox="0 0 360 262" role="img" aria-label="把后端接口原样给模型，要调三次还容易串错编号"><rect x="14" y="8" width="332" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="28.79" font-size="14" text-anchor="middle" class="b">get_user(id)</text><text x="180" y="47.29" font-size="13.5" text-anchor="middle" class="s">返回一大串内部字段</text><path d="M180 58L180 66" class="ln"/><path d="M180 72L175.0 64.0L185.0 64.0Z" class="hd"/><rect x="14" y="72" width="332" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="92.79" font-size="14" text-anchor="middle" class="b">list_orders(user_id)</text><text x="180" y="111.29" font-size="13.5" text-anchor="middle" class="s">返回全部订单，几千行</text><path d="M180 122L180 130" class="ln"/><path d="M180 136L175.0 128.0L185.0 128.0Z" class="hd"/><rect x="14" y="136" width="332" height="50" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="156.79" font-size="14" text-anchor="middle" class="b">get_status(code)</text><text x="180" y="175.29" font-size="13.5" text-anchor="middle" class="s">返回数字 3</text><path d="M180 186L180 194" class="ln"/><path d="M180 200L175.0 192.0L185.0 192.0Z" class="hd"/><rect x="14" y="200" width="332" height="50" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="220.79" font-size="14" text-anchor="middle" class="b">模型自己猜 3 是什么意思</text><text x="180" y="239.29" font-size="13.5" text-anchor="middle" class="s">中间错一步，后面全错</text></svg><p class="n">接口是给程序用的，字段全、步骤碎。模型每多传一次编号，就多一次传错的机会。</p></div><div class="hxf-p"><svg viewBox="0 0 360 262" role="img" aria-label="一个工具完成一件事，返回人话和下一步"><rect x="14" y="8" width="332" height="50" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="28.79" font-size="14" text-anchor="middle" class="b">find_order(email, keyword)</text><text x="180" y="47.29" font-size="13.5" text-anchor="middle" class="s">一次说清要找什么</text><path d="M180 58L180 66" class="ln"/><path d="M180 72L175.0 64.0L185.0 64.0Z" class="hd"/><rect x="14" y="72" width="332" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="92.79" font-size="14" text-anchor="middle" class="b">工具内部查三张表</text><text x="180" y="111.29" font-size="13.5" text-anchor="middle" class="s">编号不经过模型的手</text><path d="M180 122L180 130" class="ln"/><path d="M180 136L175.0 128.0L185.0 128.0Z" class="hd"/><rect x="14" y="136" width="332" height="50" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="156.79" font-size="14" text-anchor="middle" class="b">返回最近 5 条</text><text x="180" y="175.29" font-size="13.5" text-anchor="middle" class="s">“已发货，周四送达”</text><path d="M180 186L180 194" class="ln"/><path d="M180 200L175.0 192.0L185.0 192.0Z" class="hd"/><rect x="14" y="200" width="332" height="50" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="220.79" font-size="14" text-anchor="middle" class="b">没找到就说怎么办</text><text x="180" y="239.29" font-size="13.5" text-anchor="middle" class="s">“换个关键词，或只填邮箱”</text></svg><p class="n">一个工具对应一件完整的事。返回的是模型能直接用的话，查不到也告诉它下一步。</p></div></div><figcaption>同样是查订单，两种工具给模型的难度完全不同。</figcaption></figure>

点图上的按钮对比两种做法：左边照搬接口，模型要自己串起三次调用；右边一次说清要找什么，拿回来的就是能用的话。下面从名字、参数、返回值、报错四处动手改。

## 改好之后是什么样？

```json
[
  {
    "name": "orders_search",
    "description": "查订单状态和物流。只读。问包裹到哪时先用。",
    "input_schema": {
      "type": "object",
      "properties": {
        "customer_email": {
          "type": "string",
          "description": "下单时填的邮箱"
        },
        "order_number": {
          "type": "string",
          "description": "格式是 ORD- 加 8 位数字"
        },
        "detail": {
          "type": "string",
          "enum": ["concise", "detailed"],
          "description": "detailed 会额外返回内部编号"
        }
      }
    }
  },
  {
    "name": "orders_cancel",
    "description": "取消未发货订单，不可撤销。用户确认后才用。",
    "input_schema": {
      "type": "object",
      "properties": {
        "order_number": { "type": "string" },
        "reason": { "type": "string" }
      },
      "required": ["order_number", "reason"]
    }
  }
]
```

这里做了几件事。描述里交代了干什么、会不会改数据、什么时候用。

**名字带前缀。** `orders_search` 和 `orders_cancel` 一看就是一家的。工具一多，`search` 满天飞的时候，前缀能帮模型分清。前缀和后缀哪种好，Anthropic 说他们的评测里确实有差别，而且不同模型不一样，得自己测。

**合并步骤。** 原来可能要先查客户、再查订单、再查物流，现在一次调用在内部做完。中间结果不用进上下文，模型也少了两次走错的机会。

**参数名说人话。** 写 `customer_email`，别写 `id` 或 `user`。格式有要求就写进描述。想象你在给新同事交代：你脑子里默认知道、对方不知道的那些事，全写出来。

**读和写分开。** 查询工具可以放心让它随便用，取消订单这种要单独成一个工具，这样你才能只对它加确认。人工确认放哪里，看[审批流程设计](/wiki/harness-engineering/16-human-in-the-loop)。

## 返回值该给多少？

原则是只给对下一步有用的。名称、状态、预计送达时间有用；UUID、缩略图地址、内部类型码多半没用。Anthropic 提到，把难记的 UUID 换成有含义的名称或简单编号，检索任务里的准确率明显提高，编造也少了。

有时模型后面还要拿内部编号去调别的工具，那就像上面那样加一个 `detail` 参数。他们举的一个 Slack 工具的例子里，详细版返回 206 个 token，精简版 72 个。

长度也要设上限。分页、过滤、截断挑着用，默认值要合理。他们在那篇文章里写到，Claude Code 默认把单次工具返回限制在 25,000 token。截断时别悄悄砍掉，要告诉模型还有多少、怎么缩小范围：

```text
Showing 20 of 340 orders, newest first.
Narrow the search with order_number or a date range.
```

为什么这么抠？返回值会一直留在对话里占地方，后面每一轮都要带着。想系统处理这件事，见[上下文管理](/wiki/harness-engineering/05-context-management-compaction)。

## 报错怎么写，它才能自己改对？

`Error 400` 对模型几乎没有信息。好的报错说三件事：哪里错了、当前的事实是什么、下一步怎么办。

```json
{
  "type": "tool_result",
  "tool_use_id": "toolu_01A09q90qw90lq917835lq9",
  "content": "没有订单 ORD-1234，应为 8 位数字。可改用邮箱查。",
  "is_error": true
}
```

这是 Claude API 里回传错误的格式。[官方文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)建议写清出了什么问题、接下来该试什么，别只回一个 `failed`。如果你用 MCP（模型上下文协议，一种给智能体接工具的通用标准），对应的字段叫 `isError`，[规范](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)建议客户端把这类执行错误交给模型，让它自我纠正。

规范里还有个 `readOnlyHint` 标注，用来声明工具只读。它只是提示，来自不可信服务器的标注不能当真，权限还得在你自己这边卡。

## 怎么知道改得好不好？

靠感觉改描述，很容易改好一个场景、弄坏另一个。做法是攒一批任务当评测：

1. 任务从真实问题里来，有些需要连调好几次工具。“查一下订单 ORD-20260001”太简单；“我被扣了两次款，帮我看看怎么回事”才考得出东西。
2. 每个任务配一个能核对的结果。
3. 每个任务开一个独立的智能体循环去跑，记下调用次数、token 用量、报错次数。
4. 读完整记录，找它卡在哪。参数老填错，改参数描述；反复翻页，调默认条数。
5. 留一部分任务平时不看，最后用来验收，免得只对着练习题优化。

你也可以把记录整段贴给编码智能体，让它提修改建议。整套评测方法在[怎么评测 Agent Harness](/wiki/harness-engineering/21-harness-evals)。

## 常见误区和不该做工具的时候

**工具越多越能干。** 功能重叠、用途模糊的工具会让它选错。先做几个针对高频流程的。定义本身也占上下文，多了以后见 [MCP 接多了怎么办](/wiki/harness-engineering/08-mcp-tool-overload)。

**描述写一行就够了。** 描述是模型了解这个工具的主要依据，值得当提示词认真写。

**什么都封装成专用工具。** 做编码类智能体时，能跑命令行往往就够起步了。一篇分析编码智能体架构的[论文](https://arxiv.org/html/2609.00006)建议从单个 bash 工具开始，观察到具体的失败再加。已经有好用的命令行程序，就别再包一层。

想亲手走一遍定义工具到执行的全过程，可以看[从零写一个会调工具的智能体](/wiki/ai-agent-guide)。

## 今天就能做的一件事

挑你手上被调错最多的那个工具，只改两处：把描述重写成“什么时候用、返回什么、会不会改数据”，把报错改成带下一步建议的句子。然后用同样的五个问题前后各跑一遍，对比调用次数和出错次数。

做完想继续补智能体的其他部分，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F07-agent-tool-design)后可以把学习进度记下来，接着学免费的 AI 工程师内容，下回打开不用从头找。还不确定学习顺序的话，翻一下 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents)：工具设计原则和评测做法，最值得通读。
- [Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)：Claude API 回传结果和错误的格式。
- [MCP 规范：Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)：MCP 里工具命名、标注和错误处理的约定。
- [SWE-agent 论文](https://arxiv.org/abs/2405.15793)：为什么要专门给智能体设计界面。
- [编码智能体架构论文](https://arxiv.org/html/2609.00006)：看现有产品各自给了哪些工具。

---
title: "智能体输出格式老出错？结构化输出和参数校验"
wiki: "harness-engineering"
order: 45
description: "讲清结构化输出能保证什么、不能保证什么，schema 怎么写，拒答和截断怎么处理，并附一段格式与业务两道校验的 Python 代码。"
---

你让模型返回 JSON，它大部分时候很乖。偶尔多一句“好的，以下是结果”，偶尔把数字写成字符串，偶尔少个字段。下游代码啪地一声挂了，多半还挑半夜。

解决办法分两层。格式问题交给结构化输出（structured outputs），让接口按你给的 JSON Schema（描述字段和类型的说明书）约束结果。内容对不对，得你自己写代码查。两层缺一不可。

## 结构化输出到底保证什么？

普通做法是在提示词里求它“只返回 JSON”。结构化输出是把 schema 随请求一起发过去。按 Claude 的[文档](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)，接口会先把 schema 编译成一套语法规则，让生成结果照着走，这类做法常叫约束解码。你可以理解成填表：格子画好了，模型只能往格子里填。

截至 2026 年 12 月的官方文档里，Claude 提供两个功能：约束回答本身的 `output_config.format`，和约束工具参数的 `strict: true`。OpenAI 也有[同名功能](https://developers.openai.com/api/docs/guides/structured-outputs)，并把它和老的 JSON mode 分开：JSON mode 只保证是合法 JSON，结构化输出才保证符合 schema。

注意它管的是形状。`order_id` 一定是字符串，但这个订单存不存在，它不知道。金额一定是数字，但可能比客户付的还多。

## 两道检查怎么排？

<!-- fig:45-schema -->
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
</style><svg viewBox="0 0 360 352" role="img" aria-label="模型结果先查格式再查内容，通过才执行；没通过带原因退回，最多两次，再不行交给人"><rect x="14" y="8" width="220" height="50" rx="12" class="sky" stroke-width="1.6"/><text x="124" y="28.79" font-size="14" text-anchor="middle" class="b">模型给出结果</text><text x="124" y="47.29" font-size="13.5" text-anchor="middle" class="s">比如一条退款指令</text><path d="M124 58L124 80" class="ln"/><path d="M124 86L119.0 78.0L129.0 78.0Z" class="hd"/><rect x="14" y="86" width="220" height="54" rx="12" class="sun" stroke-width="1.6"/><text x="124" y="108.79" font-size="14" text-anchor="middle" class="b">第一道：查格式</text><text x="124" y="127.29" font-size="13.5" text-anchor="middle" class="s">字段齐不齐，类型对不对</text><path d="M124 140L124 162" class="ln"/><path d="M124 168L119.0 160.0L129.0 160.0Z" class="hd"/><rect x="14" y="168" width="220" height="54" rx="12" class="sun" stroke-width="1.6"/><text x="124" y="190.79" font-size="14" text-anchor="middle" class="b">第二道：查内容</text><text x="124" y="209.29" font-size="13.5" text-anchor="middle" class="s">订单在不在，金额超没超</text><path d="M124 222L124 244" class="ln"/><path d="M124 250L119.0 242.0L129.0 242.0Z" class="hd"/><rect x="14" y="250" width="220" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="124" y="277.04" font-size="14" text-anchor="middle" class="b">执行</text><path d="M234 113L296 113" class="ln" stroke-dasharray="5 5"/><path d="M234 195L296 195" class="ln" stroke-dasharray="5 5"/><path d="M296 195L296 113" class="ln" stroke-dasharray="5 5"/><path d="M296 113L296 33L240 33" class="ln" stroke-dasharray="5 5"/><path d="M234 33L242.0 28.0L242.0 38.0Z" class="hd"/><text x="301" y="78" font-size="13" text-anchor="start" class="s">带原因</text><text x="301" y="96" font-size="13" text-anchor="start" class="s">退回</text><path d="M296 195L296 300" class="ln" stroke-dasharray="5 5"/><path d="M296 306L291.0 298.0L301.0 298.0Z" class="hd"/><rect x="188" y="306" width="164" height="40" rx="12" class="coral" stroke-width="1.6"/><text x="270" y="330.86" font-size="13.5" text-anchor="middle" class="b">退两次还不行：交给人</text></svg><figcaption>格式对了，内容照样可能是错的。第二道检查永远省不掉。</figcaption></figure>

顺着图看：模型给出结果，第一道查格式，第二道查内容，都过了才执行。任何一道没过，带着具体原因退回模型，最多两次，再不行交给人。两次是个实用的起点，不是硬标准。

为什么要有第一道？有了结构化输出，它很少拦到东西，但换模型、换供应商、走了不支持的接口时，它就是保险。第二道永远省不掉。

## schema 怎么写？

下面是 Claude 接口里这个字段的写法，放进请求体即可。我们没有实际发请求跑过。

```json
{
  "output_config": {
    "format": {
      "type": "json_schema",
      "schema": {
        "type": "object",
        "properties": {
          "order_id": {"type": "string"},
          "action": {"type": "string", "enum": ["refund", "reject"]},
          "amount": {"type": "number"}
        },
        "required": ["order_id", "action", "amount"],
        "additionalProperties": false
      }
    }
  }
}
```

几条写法上的经验：

- 能枚举就用 `enum`，别让它自由发挥“退款”“退钱”“refund”三种写法。
- 字段名说人话，`user_id` 比 `user` 清楚。Anthropic 讲[工具设计](https://www.anthropic.com/engineering/writing-tools-for-agents)时也举了这个例子。
- 对象里的键要一个个列出来。键名事先不知道的“字典”，这套机制没法直接填。
- OpenAI 要求所有字段都列进 `required`。
- 别指望 schema 管一切。Claude 文档写明字符串长度这类限制接口不强制，要在代码里查。

## 两种例外：拒答和截断

有两种情况，拿到的东西会不符合 schema，解析之前先看停止原因。

**拒答。** 模型出于安全原因不做这件事，回来的是拒绝，不是你的 JSON。OpenAI 的接口能让程序识别出来。遇到这个别重试硬刚，记录下来交给人。

**截断。** 输出撞到长度上限，JSON 写到一半就没了。处理办法是调大上限或缩小任务，比如一次处理十条改成两条。原样重试大概率还是断在老地方。

偶尔还会有别的不匹配。Claude 文档也说了，少数情况下回答可能对不上 schema。所以解析那一步照样要接异常。

## 业务校验查什么？

拿退款来说，可以分三类问自己。引用的东西在不在：订单号、用户、商品编码，去数据库查一次。数值合不合理：金额不超过可退余额，日期不早于下单日。这个动作现在能不能做：订单是不是已经退过，当前用户有没有权限。

这些规则本来就该在你的后端里，模型只是又一个会填错表单的调用方。你不会因为前端做了下拉框就让后端不校验吧，对模型也一样。还有一点，权限判断用你系统里的登录身份，别用模型输出里写的“我是管理员”。

## 业务校验和重试怎么写？

下面这段只用标准库，`ask_model` 是你自己接模型的函数。它跑的时候收到消息列表，返回一段文本。

```python
import json

ORDERS = {"A1001": {"paid": 200.0, "refunded": 0.0}}
FIELDS = {"order_id": str, "action": str, "amount": (int, float)}


def check_format(text):
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        return None, f"不是合法 JSON：{e.msg}"
    if not isinstance(data, dict) or set(data) != set(FIELDS):
        return None, f"字段必须正好是 {sorted(FIELDS)}"
    for key, kind in FIELDS.items():
        if isinstance(data[key], bool) or not isinstance(data[key], kind):
            return None, f"字段 {key} 类型不对"
    if data["action"] not in ("refund", "reject"):
        return None, "action 只能是 refund 或 reject"
    return data, None


def check_content(data):
    order = ORDERS.get(data["order_id"])
    if order is None:
        return f"订单 {data['order_id']} 不存在，请先查订单号"
    left = order["paid"] - order["refunded"]
    if data["action"] == "refund" and not 0 < data["amount"] <= left:
        return f"退款金额要大于 0 且不超过可退的 {left}"
    return None


def decide(ask_model, task, max_retries=2):
    messages = [task]
    for _ in range(max_retries + 1):
        text = ask_model(messages)
        data, error = check_format(text)
        if data:
            error = check_content(data)
        if not error:
            return "execute", data
        messages += [text, f"没通过：{error}。请改正后重发。"]
    return "human", error
```

我们用一个按顺序吐固定回答的假函数跑过：第一次金额写成字符串被第一道拦下，第二次金额超额被第二道拦下，第三次通过；一直填不存在的订单号，两次重试后转给人。这只能说明控制逻辑对，和真实模型的表现无关。

接真实接口时注意消息格式。如果结果来自工具调用，要按对方的协议回传错误。Claude 是返回带 `is_error: true` 的 `tool_result`，并建议[报错里写清下一步](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)，同时给重试次数设限。报错怎么写得让模型改得动，[工具设计那篇](/wiki/harness-engineering/07-agent-tool-design)有对比。

还有个小细节：退回给模型的原因要具体到字段和允许范围。“参数错误”四个字它只能瞎猜；“金额要大于 0 且不超过可退的 200”它一次就能改对方向。原因里也别塞用户不该看到的内部信息，这段文字会进对话历史。

真正执行前还有两件事。重试不能导致重复退款，执行动作要能防重；金额大或撤不回的，走[人工确认](/wiki/harness-engineering/16-human-in-the-loop)。

## 接口不支持结构化输出怎么办？

按顺序退：

1. 看有没有严格模式的工具调用，把“返回结果”做成一个工具。
2. 有 JSON mode 就开，能省掉语法错误，字段仍要自己查。
3. 都没有，在提示词里给出 schema 和一个例子，解析失败就带原因重试。

不管走哪条，上面那段校验代码都用得上。顺手把每次失败的原因记进日志，攒一阵子就知道该改 schema 还是改提示词，记法见[可观测性](/wiki/harness-engineering/22-agent-observability-traces)。

## 什么时候不该用？

给人读的长回答、写文章、聊天，硬套 schema 只会让内容发僵。Claude 的结构化输出还和引用功能（citations）不能同时开，开了会返回 400 错误。另外改 `output_config.format` 会让这段对话的提示词缓存失效，别每轮换着花样改。

## 常见误区

**“通过 schema 就是对的。”** 格式正确的错答案最危险，因为它一路畅通。

**“让模型自己检查一遍就行。”** 订单在不在、余额多少，代码查一次就知道，不用问模型。更大范围的验收思路见[怎么让智能体自己发现错误](/wiki/harness-engineering/18-feedback-loops-tests)。

**“失败了多试几次总会好。”** 不给原因的重试等于再抽一次签。给了原因还连错，多半是任务或 schema 本身有问题。

**“用正则从一段话里抠 JSON 就够了。”** 能撑一阵，直到某天内容里也出现花括号。

## 今天就能做的一件事

找一处你直接 `json.loads` 模型输出然后马上执行的代码，在中间插一道业务检查：引用的东西存在吗，数值在合理范围吗。十几行就够，能挡掉一类很难查的事故。

想从头搭一个带校验的小智能体，可以看[120 行最小 harness](/wiki/harness-engineering/29-build-minimal-harness)。也可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F45-structured-output)存下学习进度，接着学免费的 AI 工程师内容；不确定下一步学什么，看看[AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Claude Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)：用法、限制和不兼容的功能。
- [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)：和 JSON mode 的区别，拒答与不完整回答的处理。
- [Claude：Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)：工具调用出错时怎么回传。
- [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)：参数命名和报错怎么写得清楚。

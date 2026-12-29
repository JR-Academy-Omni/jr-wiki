---
title: "智能体调接口失败怎么办？超时、重试和幂等动手教程"
wiki: "harness-engineering"
order: 52
description: "用一个退款接口的本地替身，动手写出错误分类、指数退避加抖动和幂等键，看清没回音时为什么不能盲目重试，附完整 Python 代码和运行输出。"
---

你让智能体去退一笔款，接口转了十秒，什么都没回。钱到底退了没有？它多半会很热心地再调一次。客户收到两笔退款，你收到一个头疼的下午。

先给答案：分清是哪种失败，能重试的才重试，每次等久一点；凡是会改数据的调用都带上幂等键（同一个键的请求只生效一次）；实在说不准，就老实告诉模型“不知道”。下面用一个退款接口的本地替身把这几件事写出来。模型和接口都是假的，不联网、不花钱，代码只用标准库，我们跑过。

<!-- fig:52-retry -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-retry" id="hxf-retry-1" checked><label for="hxf-retry-1">没有幂等键</label><input type="radio" name="hxf-retry" id="hxf-retry-2"><label for="hxf-retry-2">带幂等键</label><div class="hxf-p"><svg viewBox="0 0 360 290" role="img" aria-label="没有幂等键：第一次退款成功但回音丢失，重试又退了一次"><text x="80" y="22" font-size="14.5" text-anchor="middle" class="b">你的程序</text><text x="280" y="22" font-size="14.5" text-anchor="middle" class="b">退款接口</text><path d="M80 32L80 222" class="ln" stroke-dasharray="5 5"/><path d="M280 32L280 222" class="ln" stroke-dasharray="5 5"/><path d="M80 66L274 66" class="ln"/><path d="M280 66L272.0 71.0L272.0 61.0Z" class="hd"/><text x="180" y="58" font-size="13.5" text-anchor="middle">退 80 元</text><rect x="226" y="78" width="108" height="34" rx="12" class="sun" stroke-width="1.6"/><text x="280" y="99.86" font-size="13.5" text-anchor="middle" class="b">钱退出去了</text><path d="M280 136L200 136" class="ln" stroke-dasharray="5 5"/><path d="M179 127L197 145M197 127L179 145" stroke="var(--jc-coral-deep,#c63d29)" stroke-width="4" stroke-linecap="round" fill="none"/><text x="118" y="128" font-size="13.5" text-anchor="middle">没有回音</text><path d="M80 172L274 172" class="ln"/><path d="M280 172L272.0 177.0L272.0 167.0Z" class="hd"/><text x="180" y="164" font-size="13.5" text-anchor="middle">再试一次</text><rect x="206" y="184" width="148" height="34" rx="12" class="coral" stroke-width="1.6"/><text x="280" y="205.86" font-size="13.5" text-anchor="middle" class="b">又退了一次</text><rect x="14" y="238" width="332" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="265.76" font-size="16" text-anchor="middle" class="b">一共退了 2 笔</text></svg><p class="n">对方不知道这是同一件事，只能当成新的退款。</p></div><div class="hxf-p"><svg viewBox="0 0 360 290" role="img" aria-label="带幂等键：重试时对方认出同一个键，不再退款，只把上次结果发回来"><text x="80" y="22" font-size="14.5" text-anchor="middle" class="b">你的程序</text><text x="280" y="22" font-size="14.5" text-anchor="middle" class="b">退款接口</text><path d="M80 32L80 222" class="ln" stroke-dasharray="5 5"/><path d="M280 32L280 222" class="ln" stroke-dasharray="5 5"/><path d="M80 66L274 66" class="ln"/><path d="M280 66L272.0 71.0L272.0 61.0Z" class="hd"/><text x="180" y="58" font-size="13.5" text-anchor="middle">退 80 元</text><rect x="226" y="78" width="108" height="34" rx="12" class="sun" stroke-width="1.6"/><text x="280" y="99.86" font-size="13.5" text-anchor="middle" class="b">钱退出去了</text><path d="M280 136L200 136" class="ln" stroke-dasharray="5 5"/><path d="M179 127L197 145M197 127L179 145" stroke="var(--jc-coral-deep,#c63d29)" stroke-width="4" stroke-linecap="round" fill="none"/><text x="118" y="128" font-size="13.5" text-anchor="middle">没有回音</text><path d="M80 172L274 172" class="ln"/><path d="M280 172L272.0 177.0L272.0 167.0Z" class="hd"/><text x="180" y="164" font-size="13.5" text-anchor="middle">再试一次</text><rect x="206" y="184" width="148" height="34" rx="12" class="mint" stroke-width="1.6"/><text x="280" y="205.86" font-size="13.5" text-anchor="middle" class="b">认出来了，不再退</text><rect x="14" y="238" width="332" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="265.76" font-size="16" text-anchor="middle" class="b">一共退了 1 笔</text></svg><p class="n">两次请求带着同一个键，对方就把上次的结果再发一遍。</p></div></div><figcaption>笔数来自程序的真实输出。图里省掉了最开头那次“服务忙”。</figcaption></figure>

图里是同一个场景的两种结局：没有幂等键，钱退了两次；有键，只退一次。下面的代码块按顺序拼成 `retry_harness.py`，完整文件在 [examples/harness-engineering](https://github.com/JR-Academy-Omni/jr-wiki/tree/main/examples/harness-engineering)。

## 接口失败分几种，哪种能重试？

放进 harness（模型外面那一整层）里处理时，可以先分成四类：

| 失败类型 | 比如 | 怎么办 |
|---|---|---|
| 确定没做成 | 参数错、没权限 | 改了再调 |
| 可重试 | 服务忙 | 等一会儿再试 |
| 限流 | 请求太频繁 | 按对方说的时间等 |
| 没回音 | 超时、连接断了 | 当作说不准 |

HTTP 状态码能帮上大忙。AWS 有一篇讲[超时、重试和退避](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter)的文章提到：客户端错误拿同一个请求再发，一般不会成功；服务端错误下次可能就好了。文章也提醒，现实里这条线有时是模糊的。

最危险的是最后一类。超时只说明你没等到答复，对方可能早就做完了。读数据重来一遍没事，扣款、退款、发邮件重来一遍就是第二次。

代码开头先把值得重试的状态码列出来：

```python
"""调外部接口的三道保险：分清错误、退避重试、幂等键。对方接口是本地替身，不联网。"""
import random

RETRYABLE = {408, 429, 500, 502, 503, 504}  # 过一会儿可能就好的错误，其他错误重试也没用
```

接着定义两种异常。`ApiError` 是对方明确回了错，`NoReply` 是没等到回音。把它们分成两个类，后面才不会混着处理。

```python
class ApiError(Exception):
    def __init__(self, status, message, retry_after=None):
        super().__init__(message)
        self.status, self.retry_after = status, retry_after


class NoReply(Exception):
    """请求发出去了，没等到回音。对方可能做了，也可能没做。"""
```

## 本地替身怎么模拟“钱退了，回音丢了”？

替身按一个剧本出错：`busy` 是服务忙，`limit` 是限流，`lost` 最坑，先把钱退掉，再假装超时。

```python
class FakeRefunds:
    """退款接口的本地替身，按剧本出错。最坑的是 lost：钱退了，回音丢了。"""

    def __init__(self, script):
        self.script, self.done, self.seen = list(script), [], {}

    def refund(self, order, amount, key=None):
        event = self.script.pop(0) if self.script else "ok"
        if event == "busy":
            raise ApiError(503, "服务忙")
        if event == "limit":
            raise ApiError(429, "请求太频繁", retry_after=2)
        if amount <= 0:
            raise ApiError(400, "金额必须大于 0")
        if key is None or key not in self.seen:  # 没见过这个键，才真的退钱
            self.done.append((order, amount))
            self.seen[key] = f"退款单 {len(self.done)}"
        if event == "lost":
            raise NoReply("等了 10 秒没有回音")
        return self.seen[key]
```

留意 `lost` 抛异常的位置：它排在记账之后。幂等键的逻辑也在这里，没见过的键才真的退钱，见过的键直接返回上次那张退款单。

## 重试要等多久？

失败了马上重发，等于在对方正忙的时候继续敲门。常见做法是指数退避：第一次等一小会儿，之后上限成倍放大，再封个顶。然后加抖动（jitter），也就是在等待时间里掺随机数，免得一群客户端同一秒一起回来。

```python
def with_retry(action, sleep, rng, attempts=4, base=0.5, cap=8):
    """只重试值得重试的错误，每次等得更久，并且加随机抖动。"""
    unsure = False  # 有没有哪一次是“可能已经做了”的
    for attempt in range(1, attempts + 1):
        try:
            return action()
        except (ApiError, NoReply) as error:
            status = getattr(error, "status", None)
            unsure = unsure or status is None or status >= 500  # 没回音或对方内部出错，都说不准
            if attempt == attempts or (status is not None and status not in RETRYABLE):
                if unsure:
                    raise NoReply("可能已经生效") from error
                raise  # 参数错、没权限、一直被限流：确定没做成
            wait = rng.uniform(0, min(cap, base * 2 ** attempt))
            wait = max(wait, getattr(error, "retry_after", None) or 0)  # 对方说等多久，至少等多久
            print(f"  第 {attempt} 次没成：{error}，等 {wait:.1f} 秒再试")
            sleep(wait)
```

几个细节值得看。`wait` 在零和当前上限之间随机取，上限依次是 1、2、4 秒。对方给了 `retry_after`，就至少等那么久。次数也有限制，默认一共四次。

`unsure` 这个标记是整段的关键。只要有一次没回音，或者对方回了 500 以上的错误，这件事就“可能已经做了”。哪怕最后一次拿到的是别的错误，也按没回音处理。

还有一个坑叫层层重试。AWS 那篇文章算过一笔账：五层调用，每层试三次，数据库出故障时负载会放大到 243 倍。所以挑一层来重试就好。调模型接口时尤其要留意，比如 Anthropic 官方 SDK [默认就会重试两次](https://platform.claude.com/docs/en/api/errors)（截至 2026 年 12 月的官方文档），外面再套一层，次数是相乘的。

## 幂等键怎么定？交给模型的结果怎么写？

```python
def refund_tool(api, ticket, order, amount, sleep, rng, use_key=True):
    """交给模型用的工具。不管结果如何，都返回一句它看得懂的话。"""
    # 键由“哪张工单、哪个订单”决定，模型换个说法再调一次，键也不变
    key = f"refund-{ticket}-{order}" if use_key else None
    try:
        return f"OK：{with_retry(lambda: api.refund(order, amount, key), sleep, rng)}"
    except ApiError as error:
        if error.status in RETRYABLE:
            return f"ERROR：{error}，这次没有退成。先别再试，告诉用户稍后处理。"
        return f"ERROR：{error}。请改正参数后再调用。"
    except NoReply:
        return "UNKNOWN：不确定退款有没有成功。不要重复退款，转人工核对。"
```

键由“哪张工单、哪个订单”拼出来，是业务决定的。模型换个说法、换个顺序再调一次，键还是同一个。要是让模型自己编键，或者每次调用时现生成一个随机数，这道保险就等于没装。

[Stripe 的文档](https://docs.stripe.com/api/idempotent_requests)建议用 V4 UUID 这类随机串，也写明怎么生成由你决定。用随机串的话，要在第一次动手前生成好、和这个动作存在一起，重试时拿出来复用。文档还提醒别拿邮箱等敏感信息当键。

返回给模型的话分三种开头：`OK`、`ERROR`、`UNKNOWN`。第三种很多人漏掉。如果只有成功和失败，超时就只能归到失败，模型看到“失败”，顺手就再来一次。`UNKNOWN` 后面直接写清下一步：别重复退款，转人工。怎么把报错写得让模型看得懂，可以接着看[智能体工具怎么设计](/wiki/harness-engineering/07-agent-tool-design)。

重试放在工具里做，还是让模型自己决定？等几秒、再发一次这种机械活放在工具里，代码能保证次数和间隔。改参数、换方案、告诉用户，才交给模型。

## 跑起来是什么样？

最后是五个剧本。教程里把等待换成空函数，跑起来不用干等。

```python
SCENES = [
    ("没有幂等键", ["busy", "lost", "ok"], 80, False),
    ("带幂等键", ["busy", "lost", "ok"], 80, True),
    ("被限流", ["limit", "ok"], 80, True),
    ("参数错误", [], -5, True),
    ("没回音之后一直忙", ["lost", "busy", "busy", "busy"], 80, True),
]

if __name__ == "__main__":
    for name, script, amount, use_key in SCENES:
        api = FakeRefunds(script)
        print(f"【{name}】")
        # 教程里不真的等，换成 time.sleep 就会真的停下来
        result = refund_tool(api, "T-7", "A123", amount, lambda seconds: None, random.Random(1), use_key)
        print(f"  告诉模型：{result}\n  实际退了 {len(api.done)} 笔")
```

```bash
python3 retry_harness.py
```

我们跑出来的全部输出：

```text
【没有幂等键】
  第 1 次没成：服务忙，等 0.1 秒再试
  第 2 次没成：等了 10 秒没有回音，等 1.7 秒再试
  告诉模型：OK：退款单 2
  实际退了 2 笔
【带幂等键】
  第 1 次没成：服务忙，等 0.1 秒再试
  第 2 次没成：等了 10 秒没有回音，等 1.7 秒再试
  告诉模型：OK：退款单 1
  实际退了 1 笔
【被限流】
  第 1 次没成：请求太频繁，等 2.0 秒再试
  告诉模型：OK：退款单 1
  实际退了 1 笔
【参数错误】
  告诉模型：ERROR：金额必须大于 0。请改正参数后再调用。
  实际退了 0 笔
【没回音之后一直忙】
  第 1 次没成：等了 10 秒没有回音，等 0.1 秒再试
  第 2 次没成：服务忙，等 1.7 秒再试
  第 3 次没成：服务忙，等 3.1 秒再试
  告诉模型：UNKNOWN：不确定退款有没有成功。不要重复退款，转人工核对。
  实际退了 1 笔
```

前两组剧本完全一样，差别只在有没有键：没键退了 2 笔，有键退了 1 笔。最后一组更值得看：第一次没回音，后面一直忙。钱其实已经退了，工具回的是 `UNKNOWN`，没有谎称“没退成”。

## 接真实接口时改哪里？

把 `FakeRefunds.refund` 换成真正的 HTTP 调用，对上三件事就行：对方回错误码时抛 `ApiError`，有等待时间就填进 `retry_after`；超时或连接中断抛 `NoReply`；幂等键按对方文档规定的方式传过去。另外一定要给请求设超时，AWS 那篇建议任何远程调用都设。`sleep` 换成 `time.sleep`。接真实模型的话，`refund_tool` 返回的字符串就是工具结果，原样交回去；循环本身见[从零写一个最小 harness](/wiki/harness-engineering/29-build-minimal-harness)。

替身证明了控制流是对的，没证明你的供应商也这么表现。几处差别要记着：

- 同一订单分两次部分退款时，键要带上退款序号，否则第二笔会被当成重复吞掉。
- 键相同但金额变了，替身照样返回旧单据。Stripe 会比对参数，不一致就报错。
- 键会过期。Stripe 的 v1 接口会清理至少 24 小时前的键，之后再用就当新请求。
- Stripe 的 v1 接口对同一个键会返回第一次保存的结果，500 错误也照样返回。重试拿到的可能一直是那个 500。
- 键只存在对方那里才有用。对方不支持幂等键，就先查状态再决定，查不到就找人。

纯查询接口不用幂等键，退避重试就够了。进程崩溃后怎么接着干是另一个问题，见[智能体断点续跑动手教程](/wiki/harness-engineering/31-resumable-agent-tutorial)。高风险动作要不要先问人，见[人工确认放在哪一步](/wiki/harness-engineering/16-human-in-the-loop)。

## 跑不通怎么查？自己改改看

提示语法错误或名字未定义，多半是代码块漏抄了一段，或者缩进乱了。输出里的等待秒数来自固定的随机种子 `random.Random(1)`，你改了种子，数字会变。

- 把“带幂等键”的剧本改成四个 `lost`。结果是 `UNKNOWN`，实际退 1 笔。再把 `use_key` 改成 `False`，变成 4 笔。
- 剧本改成四个 `limit`。一直被限流，工具回 `ERROR`，退了 0 笔，因为每次都没走到记账那一步。
- 对同一个 `api` 连调两次，第二次金额改成 30。返回的仍是“退款单 1”，这就是替身没做参数比对的缺口，试着补上。

## 今天就能做的一件事

打开你的智能体工具列表，给每个工具标一下“只读”还是“会改东西”。会改东西的那几个，查一下对方支不支持幂等键、超时后返回给模型的是什么话。

想把练习一直做下去，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F52-agent-retry-idempotency)，学到哪里会帮你记住，免费的 AI 工程师内容也能接着看。还没想好学什么顺序，先扫一眼 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter)：超时怎么定、为什么要退避和抖动。
- [Stripe Idempotent requests](https://docs.stripe.com/api/idempotent_requests)：一个真实支付接口怎么处理幂等键。
- [Claude API Errors](https://platform.claude.com/docs/en/api/errors)：各类状态码的含义和官方 SDK 的重试规则。

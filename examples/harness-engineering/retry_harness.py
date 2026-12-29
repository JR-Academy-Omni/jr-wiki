"""调外部接口的三道保险：分清错误、退避重试、幂等键。对方接口是本地替身，不联网。"""
import random

RETRYABLE = {408, 429, 500, 502, 503, 504}  # 过一会儿可能就好的错误，其他错误重试也没用


class ApiError(Exception):
    def __init__(self, status, message, retry_after=None):
        super().__init__(message)
        self.status, self.retry_after = status, retry_after


class NoReply(Exception):
    """请求发出去了，没等到回音。对方可能做了，也可能没做。"""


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

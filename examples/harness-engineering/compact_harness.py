"""上下文压缩：先清旧的工具输出，还不够再写摘要。模型是本地替身，不联网。"""
KEEP_RESULTS = 2  # 最近几条工具结果原样保留
KEEP_RECENT = 4  # 写摘要时，最近几条消息原样保留
CLEARED = "（旧输出已清理，需要时重新读取）"


def size(messages):
    """用字符数粗略代替 token 数。真实项目用服务商返回的用量。"""
    return sum(len(message["content"]) for message in messages)


def clear_old_results(messages):
    """第一招：旧工具结果换成一句占位。消息条数不变，调用和结果仍然成对。"""
    tools = [i for i, message in enumerate(messages) if message["role"] == "tool"]
    old = set(tools[:-KEEP_RESULTS])
    return [{**m, "content": CLEARED} if i in old else m for i, m in enumerate(messages)]


def summarize(messages):
    """本地替身：把“决定”和“没用”开头的话挑出来。换真实模型时只改这个函数。"""
    picked = [m["content"] for m in messages if m["content"].startswith(("决定：", "没用：", "【摘要】"))]
    return "【摘要】\n" + "\n".join(line.removeprefix("【摘要】\n") for line in picked)


def write_summary(messages):
    """第二招：开头的规则和任务原样留下，中间换成摘要，最近几条不动。"""
    head, cut = messages[:2], len(messages) - KEEP_RECENT
    while cut > 2 and messages[cut]["role"] == "tool":
        cut -= 1  # 别从一对调用和结果中间切开
    if cut <= 2:
        return messages
    return head + [{"role": "user", "content": summarize(messages[2:cut])}] + messages[cut:]


def compact(messages, limit):
    """能轻就轻：清理够用就不写摘要。返回新历史和做了什么。"""
    if size(messages) <= limit:
        return messages, ""
    cleared = clear_old_results(messages)
    if size(cleared) <= limit:
        return cleared, "清理旧输出"
    return write_summary(cleared), "写摘要"


def keep_tail(messages, limit):
    """对照组：从最早的开始扔，扔到装得下为止。规则也会一起扔掉。"""
    dropped = False
    while size(messages) > limit and len(messages) > 1:
        messages, dropped = messages[1:], True
    return messages, "扔掉最早的" if dropped else ""


def session(steps=12):
    """一段会越来越长的工作记录。每一步：说一句话，再读回一大段输出。"""
    notes = {2: "决定：金额一律用整数分计算", 4: "没用：升级 decimal 库，问题还在",
             7: "决定：先修折扣，再修运费"}
    yield {"role": "system", "content": "规则：不要改 payments/ 目录。"}
    yield {"role": "user", "content": "任务：修好订单金额偶尔差一分钱的问题。"}
    for step in range(1, steps + 1):
        yield {"role": "assistant", "content": notes.get(step, f"继续看第 {step} 个文件。") + "细节略。" * 30}
        yield {"role": "tool", "content": f"文件 {step} 的内容：" + "代码" * 600}


FACTS = {"规则": "不要改 payments/", "决定": "整数分", "走不通的路": "升级 decimal"}


def replay(strategy, limit, log=False):
    history, peak = [], 0
    for message in session():
        history, action = strategy(history + [message], limit)
        peak = max(peak, size(history))
        if log and action:
            print(f"  第 {len(history)} 条附近：{action}，剩 {size(history)} 字")
    text = "\n".join(m["content"] for m in history)
    return peak, {name: words in text for name, words in FACTS.items()}


if __name__ == "__main__":
    print("压缩过程（上限 4000 字）：")
    replay(compact, 4000, log=True)
    ways = [("全部保留", compact, 10**9), ("只留最近的", keep_tail, 4000), ("清理加摘要", compact, 4000)]
    for name, strategy, limit in ways:
        peak, kept = replay(strategy, limit)
        found = "，".join(f"{k}{'还在' if v else '丢了'}" for k, v in kept.items())
        print(f"{name}：最高 {peak} 字，{found}")

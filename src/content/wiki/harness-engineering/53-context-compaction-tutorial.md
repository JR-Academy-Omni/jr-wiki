---
title: "上下文压缩怎么写？Python 动手教程"
wiki: "harness-engineering"
order: 53
description: "动手写两级上下文压缩：先清旧工具输出，不够再写摘要，保住规则和任务原文。附完整 Python 代码、三种做法的实测对比和可照抄的摘要模板。"
---

智能体干着干着开始犯迷糊：开头说好不许改的目录，它改了；试过没用的办法，又试一遍。翻一下历史就明白了，里面堆满了几十屏旧文件内容。

上下文压缩要做的，是给历史瘦身，同时别把要紧的话扔掉。顺序很简单：先把旧的工具输出清掉，还装不下，再把中间的对话写成摘要；系统规则和原始任务永远原样留着。下面我们用一个本地替身把它写出来并跑过，模型是假的，不联网、不花钱，只用标准库。

<!-- fig:53-compact -->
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
</style><svg viewBox="0 0 360 344" role="img" aria-label="三种做法对比：全部保留最高 16137 字；只留最近的最高 3898 字但三件事全丢；清理加摘要最高 3909 字且三件事都在"><text x="16" y="26" font-size="15" text-anchor="start" class="b">全部保留</text><text x="344" y="26" font-size="14" text-anchor="end">最高 16137 字</text><rect x="16" y="36" width="328.0" height="22" rx="4" class="f-line"/><rect x="16" y="36" width="328.0" height="22" rx="4" class="f-coral"/><rect x="16" y="68" width="88" height="32" rx="8" class="mint" stroke-width="1.6"/><text x="60" y="88.86" font-size="13.5" text-anchor="middle" class="b">规则还在</text><rect x="114" y="68" width="88" height="32" rx="8" class="mint" stroke-width="1.6"/><text x="158" y="88.86" font-size="13.5" text-anchor="middle" class="b">决定还在</text><rect x="212" y="68" width="132" height="32" rx="8" class="mint" stroke-width="1.6"/><text x="278" y="88.86" font-size="13.5" text-anchor="middle" class="b">走不通的路还在</text><text x="16" y="132" font-size="15" text-anchor="start" class="b">只留最近的</text><text x="344" y="132" font-size="14" text-anchor="end">最高 3898 字</text><rect x="16" y="142" width="328.0" height="22" rx="4" class="f-line"/><rect x="16" y="142" width="79.2" height="22" rx="4" class="f-sun"/><rect x="16" y="174" width="88" height="32" rx="8" class="coral" stroke-width="1.6"/><text x="60" y="194.86" font-size="13.5" text-anchor="middle" class="b">规则丢了</text><rect x="114" y="174" width="88" height="32" rx="8" class="coral" stroke-width="1.6"/><text x="158" y="194.86" font-size="13.5" text-anchor="middle" class="b">决定丢了</text><rect x="212" y="174" width="132" height="32" rx="8" class="coral" stroke-width="1.6"/><text x="278" y="194.86" font-size="13.5" text-anchor="middle" class="b">走不通的路丢了</text><text x="16" y="238" font-size="15" text-anchor="start" class="b">先清理，再写摘要</text><text x="344" y="238" font-size="14" text-anchor="end">最高 3909 字</text><rect x="16" y="248" width="328.0" height="22" rx="4" class="f-line"/><rect x="16" y="248" width="79.5" height="22" rx="4" class="f-mint"/><rect x="16" y="280" width="88" height="32" rx="8" class="mint" stroke-width="1.6"/><text x="60" y="300.86" font-size="13.5" text-anchor="middle" class="b">规则还在</text><rect x="114" y="280" width="88" height="32" rx="8" class="mint" stroke-width="1.6"/><text x="158" y="300.86" font-size="13.5" text-anchor="middle" class="b">决定还在</text><rect x="212" y="280" width="132" height="32" rx="8" class="mint" stroke-width="1.6"/><text x="278" y="300.86" font-size="13.5" text-anchor="middle" class="b">走不通的路还在</text><text x="180" y="336" font-size="13" text-anchor="middle" class="s">上限设在 4000 字，数字来自程序输出</text></svg><figcaption>后两种占的地方差不多，留下的东西差很多。</figcaption></figure>

图里对比了三种做法的历史最高长度，以及规则、决定、走不通的路这三样东西还在不在。下面的代码块按顺序拼成 `compact_harness.py`，完整文件在 [examples/harness-engineering](https://github.com/JR-Academy-Omni/jr-wiki/tree/main/examples/harness-engineering)。

## 为什么要压缩，为什么先清工具输出？

上下文窗口像一张办公桌，东西堆得越多，找东西越费劲。Anthropic 在[上下文工程](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)那篇里说，窗口里的 token 越多，模型准确回忆其中信息的能力会下降。所以就算还没顶到上限，也值得收拾。几种手段怎么选，见[压缩、清理、卸载怎么选](/wiki/harness-engineering/05-context-management-compaction)。

同一篇文章把清理旧工具结果称作最安全、动作最轻的压缩之一。道理很直白：很早以前读过的文件原文，需要时再读一次就有了。摘要则不同，写的时候漏掉一个细节，后面就找不回来。文章也提醒，压得太狠会丢掉当时看着不起眼、后来才发现要紧的信息。轻的能解决，就别动重的。

先定三个常量和一个量长度的函数。这里用字数粗略代替 token（模型计量文本的单位），真实项目要用服务商返回的用量。

```python
"""上下文压缩：先清旧的工具输出，还不够再写摘要。模型是本地替身，不联网。"""
KEEP_RESULTS = 2  # 最近几条工具结果原样保留
KEEP_RECENT = 4  # 写摘要时，最近几条消息原样保留
CLEARED = "（旧输出已清理，需要时重新读取）"
```

```python
def size(messages):
    """用字符数粗略代替 token 数。真实项目用服务商返回的用量。"""
    return sum(len(message["content"]) for message in messages)
```

## 第一招：旧工具结果换成占位

保留最近两条工具结果，更早的换成一句提示。

```python
def clear_old_results(messages):
    """第一招：旧工具结果换成一句占位。消息条数不变，调用和结果仍然成对。"""
    tools = [i for i, message in enumerate(messages) if message["role"] == "tool"]
    old = set(tools[:-KEEP_RESULTS])
    return [{**m, "content": CLEARED} if i in old else m for i, m in enumerate(messages)]
```

注意它只换内容，没有删消息。模型仍然看得到“我读过这个文件”，调用和结果也还是一对。占位里写了“需要时重新读取”，前提是那份数据真的能再读到。只出现一次的结果，比如一次性接口的返回，清之前要先存到别处。

## 第二招：还装不下，就写摘要

```python
def summarize(messages):
    """本地替身：把“决定”和“没用”开头的话挑出来。换真实模型时只改这个函数。"""
    picked = [m["content"] for m in messages if m["content"].startswith(("决定：", "没用：", "【摘要】"))]
    return "【摘要】\n" + "\n".join(line.removeprefix("【摘要】\n") for line in picked)
```

这个替身很朴素：谁用“决定：”或“没用：”开头，就原样挑出来；旧摘要也一起带上，免得第二次压缩把第一次的成果丢了。

```python
def write_summary(messages):
    """第二招：开头的规则和任务原样留下，中间换成摘要，最近几条不动。"""
    head, cut = messages[:2], len(messages) - KEEP_RECENT
    while cut > 2 and messages[cut]["role"] == "tool":
        cut -= 1  # 别从一对调用和结果中间切开
    if cut <= 2:
        return messages
    return head + [{"role": "user", "content": summarize(messages[2:cut])}] + messages[cut:]
```

`head` 是前两条，也就是规则和任务，一个字都不改。最近四条也不动。中间的部分换成摘要。

那个 `while` 循环在找下刀的位置。如果切口正好落在一条工具结果上，就往前挪，让发起调用的那条消息和结果待在一起。模型接口通常要求两者成对，切开了请求可能直接报错，就算不报错，模型看到一段没头没尾的输出也会犯懵。

## 两招怎么串起来？

```python
def compact(messages, limit):
    """能轻就轻：清理够用就不写摘要。返回新历史和做了什么。"""
    if size(messages) <= limit:
        return messages, ""
    cleared = clear_old_results(messages)
    if size(cleared) <= limit:
        return cleared, "清理旧输出"
    return write_summary(cleared), "写摘要"
```

没超上限就什么都不做。超了先清理，清完够了就停；不够才写摘要。为了看出差别，再写一个偷懒的对照组：从最早的开始扔。

```python
def keep_tail(messages, limit):
    """对照组：从最早的开始扔，扔到装得下为止。规则也会一起扔掉。"""
    dropped = False
    while size(messages) > limit and len(messages) > 1:
        messages, dropped = messages[1:], True
    return messages, "扔掉最早的" if dropped else ""
```

它扔得很公平，公平到第一个扔掉的就是系统规则。

## 造一段越来越长的历史

`session` 模拟十二步工作，每步说一句话、读回一大段内容，中间埋了两个决定和一条走不通的路。`FACTS` 是考题：压缩完还找得到这几个词吗？

```python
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
```

```python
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
```

```bash
python3 compact_harness.py
```

我们跑出来的输出：

```text
压缩过程（上限 4000 字）：
  第 8 条附近：清理旧输出，剩 2868 字
  第 10 条附近：清理旧输出，剩 3024 字
  第 12 条附近：清理旧输出，剩 3171 字
  第 14 条附近：清理旧输出，剩 3318 字
  第 16 条附近：清理旧输出，剩 3466 字
  第 18 条附近：清理旧输出，剩 3613 字
  第 20 条附近：清理旧输出，剩 3760 字
  第 22 条附近：清理旧输出，剩 3909 字
  第 8 条附近：写摘要，剩 3265 字
  第 9 条附近：清理旧输出，剩 3282 字
  第 11 条附近：清理旧输出，剩 3430 字
全部保留：最高 16137 字，规则还在，决定还在，走不通的路还在
只留最近的：最高 3898 字，规则丢了，决定丢了，走不通的路丢了
清理加摘要：最高 3909 字，规则还在，决定还在，走不通的路还在
```

“第几条附近”指压缩之后历史里有几条消息，所以写摘要那一次，条数从二十几掉回了 8。

全部保留最高到 16137 字。只留最近的压到 3898 字，三样全丢。清理加摘要最高 3909 字，三样都在。长度差不多，结果天差地别。

再看过程：清理做了很多次才轮到写摘要，清完的剩余长度一次比一次高，从 2868 涨到 3909。这是因为模型说过的话没被清，一直在攒，攒到清理也救不了，才动摘要。

## 换成真实模型，改哪里？

只改 `summarize`：收一段消息，返回一段文字，里面换成调用模型。请求里可以直接用下面这份摘要要求：

```text
把下面的对话压缩成交接记录，按这几栏写，没有的写“无”：
1. 目标和验收标准
2. 用户给过的限制（照抄原话）
3. 已经做出的决定和原因
4. 试过但走不通的办法
5. 改过哪些文件，现在什么状态
6. 没解决的问题
7. 下一步
不要记录工具输出原文，记下在哪里能重新读到。
```

真实模型写摘要会漏，而且漏得很自然，读起来还挺通顺。要拿题目测：从真实任务里挑几段长历史，压缩后问它几个只有原文里才有的事实。Anthropic 的建议是先调到该记的都记住，再去删多余的内容。题目怎么攒，见[怎么评测 harness](/wiki/harness-engineering/21-harness-evals)；交接栏目还能参考[智能体换班怎么交接](/wiki/harness-engineering/13-agent-handoff)。

不想自己写，可以看服务商的现成功能。Claude API 有[服务端压缩](https://platform.claude.com/docs/en/build-with-claude/compaction)，也有按规则清理旧内容的[上下文编辑](https://platform.claude.com/docs/en/build-with-claude/context-editing)，截至 2026 年 12 月的官方文档里它们标着测试版。清理工具结果的请求字段长这样，还要带上请求头 `anthropic-beta: context-management-2025-06-27`：

```json
{
  "context_management": {
    "edits": [
      {
        "type": "clear_tool_uses_20250919",
        "trigger": {"type": "input_tokens", "value": 30000},
        "keep": {"type": "tool_uses", "value": 3},
        "clear_at_least": {"type": "input_tokens", "value": 5000}
      }
    ]
  }
}
```

这段配置我们没有实际发过请求。

## 压缩有什么代价，什么时候别用？

提示词缓存会受影响。缓存靠前面的内容保持不变，你改了旧消息，从改动处往后就要重新写缓存。上下文编辑的文档明确说了清理工具结果会让缓存前缀失效，所以给了 `clear_at_least`：清得不够多就干脆不清。我们这个替身第一次清理之后几乎每读一个文件就清一次，放到真实项目里不划算，更好的做法是一次清到离上限远一点。省钱的其他办法见[智能体太贵太慢怎么办](/wiki/harness-engineering/23-agent-cost-latency)。

几轮就结束的短任务不用压缩。需要逐字引用前文的工作，比如核对合同条款，也别靠摘要，让它回去读原件。

两个常见误区：一是以为摘要写得顺就等于记全了；二是把压缩后的历史当成唯一记录。完整日志要另外存一份，出了问题才有得查。

## 跑不通怎么查？自己改改看

看到 `removeprefix` 报错，说明 Python 低于 3.9。改过 `notes` 后结果显示“丢了”，先检查开头的冒号是不是全角的“：”。

- 把第 2 步的“决定：”改成“定了：”。最后会显示决定丢了，规则和走不通的路还在。靠开头词挑句子就是这么脆。
- 把上限从 4000 改成 6000（只改第一处打印过程的调用）。清理次数变少，整个过程不会写摘要。
- 把 `KEEP_RESULTS` 改成 1。清理后剩得更少，写摘要那一步不再出现。想一想代价：模型手边只剩一份原文。

## 今天就能做的一件事

找一段你的智能体跑得最长的历史，数一数工具输出占了几成。再用笔写下三件压缩后绝对不能丢的事，它们就是你的第一批测试题。

这篇练完，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F53-context-compaction-tutorial)，把进度存下来，回头继续学免费的 AI 工程师内容。下一篇动手是[从零写一个 MCP 服务器](/wiki/harness-engineering/54-mcp-server-tutorial)，整体顺序可以对照 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：压缩、记笔记、多智能体各解决什么。
- [Compaction overview](https://platform.claude.com/docs/en/build-with-claude/compaction)：服务端压缩和自己写摘要的区别。
- [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)：按规则清理旧工具结果的参数。

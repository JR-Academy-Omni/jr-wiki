---
title: "智能体日志怎么分析？找出第一个错的动手教程"
wiki: "harness-engineering"
order: 55
description: "把智能体的运行记录整理成一步一行，用五条规则找出每次运行第一个走歪的地方，再按类型计数决定先修哪个。附完整 Python 代码和真实输出。"
---

智能体又把事情办砸了。你翻开日志，几十屏工具输出滚过去，看得眼花，最后决定在提示词里加一句“请务必仔细检查”。下次它换个姿势继续错。

分析日志的办法可以很朴素：把每次运行整理成一步一行，找到第一个走歪的地方，给它归个类，多跑几条后数一数哪类最多。先知道错在哪，再动提示词、工具或代码。这篇写一个脚本干这件事，只用标准库。模型是本地替身，不联网、不花钱，几条坏记录也是照剧本造出来的。

Anthropic 的[评测文章](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)把一次运行的完整记录叫 transcript，也叫 trace（轨迹）：输出、工具调用、中间结果都在里面。harness（模型外面那一整层）本来就经手这些东西，存下来就行。该记哪些字段，见[智能体出错怎么查](/wiki/harness-engineering/22-agent-observability-traces)。

## 为什么盯着第一个错？

后面的错常常是前面的错带出来的。比如路径写错，读文件失败，模型只好猜内容，猜完写进去，最后一本正经地说修好了。你去修最后那句“修好了”，前面的坑原样留着。

出错信息还会一直待在上下文里。Cursor 在[一篇讲 harness 的文章](https://cursor.com/blog/continually-improving-agent-harness)里说，智能体常能自己纠正过来，但错误留在上下文里，既费 token（模型计量文字的单位），又会拖累后面的判断。

<!-- fig:55-trace -->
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
</style><svg viewBox="0 0 360 334" role="img" aria-label="五条运行记录，每格一次工具调用，红格是第一个走歪的位置"><text x="86" y="33" font-size="14" text-anchor="end">正常</text><rect x="98" y="14" width="27.0" height="28" rx="4" class="f-sky"/><text x="111.5" y="33" font-size="13.5" text-anchor="middle">1</text><rect x="130" y="14" width="27.0" height="28" rx="4" class="f-sky"/><text x="143.5" y="33" font-size="13.5" text-anchor="middle">2</text><rect x="162" y="14" width="27.0" height="28" rx="4" class="f-sky"/><text x="175.5" y="33" font-size="13.5" text-anchor="middle">3</text><rect x="194" y="14" width="27.0" height="28" rx="4" class="f-sky"/><text x="207.5" y="33" font-size="13.5" text-anchor="middle">4</text><text x="352" y="33" font-size="13.5" text-anchor="end" class="b">没发现问题</text><text x="86" y="87" font-size="14" text-anchor="end">路径写错</text><rect x="98" y="68" width="27.0" height="28" rx="4" class="f-coral"/><text x="111.5" y="87" font-size="13.5" text-anchor="middle">1</text><rect x="130" y="68" width="27.0" height="28" rx="4" class="f-line"/><text x="143.5" y="87" font-size="13.5" text-anchor="middle">2</text><rect x="162" y="68" width="27.0" height="28" rx="4" class="f-line"/><text x="175.5" y="87" font-size="13.5" text-anchor="middle">3</text><text x="352" y="87" font-size="13.5" text-anchor="end" class="b">工具报错</text><text x="86" y="141" font-size="14" text-anchor="end">反复看</text><rect x="98" y="122" width="27.0" height="28" rx="4" class="f-sky"/><text x="111.5" y="141" font-size="13.5" text-anchor="middle">1</text><rect x="130" y="122" width="27.0" height="28" rx="4" class="f-sky"/><text x="143.5" y="141" font-size="13.5" text-anchor="middle">2</text><rect x="162" y="122" width="27.0" height="28" rx="4" class="f-coral"/><text x="175.5" y="141" font-size="13.5" text-anchor="middle">3</text><text x="202" y="141" font-size="14" text-anchor="middle" class="s">…</text><text x="352" y="141" font-size="13.5" text-anchor="end" class="b">原地打转</text><text x="86" y="195" font-size="14" text-anchor="end">没重测</text><rect x="98" y="176" width="27.0" height="28" rx="4" class="f-sky"/><text x="111.5" y="195" font-size="13.5" text-anchor="middle">1</text><rect x="130" y="176" width="27.0" height="28" rx="4" class="f-sky"/><text x="143.5" y="195" font-size="13.5" text-anchor="middle">2</text><rect x="162" y="176" width="27.0" height="28" rx="4" class="f-coral"/><text x="175.5" y="195" font-size="13.5" text-anchor="middle">3</text><text x="352" y="195" font-size="13.5" text-anchor="end" class="b">改完没验证</text><text x="86" y="249" font-size="14" text-anchor="end">反复测</text><rect x="98" y="230" width="27.0" height="28" rx="4" class="f-sky"/><text x="111.5" y="249" font-size="13.5" text-anchor="middle">1</text><rect x="130" y="230" width="27.0" height="28" rx="4" class="f-sky"/><text x="143.5" y="249" font-size="13.5" text-anchor="middle">2</text><rect x="162" y="230" width="27.0" height="28" rx="4" class="f-sky"/><text x="175.5" y="249" font-size="13.5" text-anchor="middle">3</text><rect x="194" y="230" width="27.0" height="28" rx="4" class="f-sky"/><text x="207.5" y="249" font-size="13.5" text-anchor="middle">4</text><rect x="226" y="230" width="27.0" height="28" rx="4" class="f-coral"/><text x="239.5" y="249" font-size="13.5" text-anchor="middle">5</text><text x="266" y="249" font-size="14" text-anchor="middle" class="s">…</text><text x="352" y="249" font-size="13.5" text-anchor="end" class="b">原地打转</text><rect x="14" y="284" width="332" height="42" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="310.04" font-size="14" text-anchor="middle" class="b">空口完成：一次工具都没调</text></svg><figcaption>每格是一次工具调用。红格是第一个走歪的地方，灰格是它后面的调用，先别管。</figcaption></figure>

图里是几条轨迹，每条标出最先走歪的那一步。你要找的就是这个位置。

## 历史怎么变成一步一行？

程序叫 `trace_report.py`，下面的代码块按顺序拼起来就是整个文件。它依赖第 29 篇的 `mini_harness.py`，两个文件要放在同一个目录，没有的话先看[从零写一个最小 Agent Harness](/wiki/harness-engineering/29-build-minimal-harness)。

先把要用的东西引进来。

```python
"""读轨迹，找出每次运行第一个走歪的地方，再按类型数一数。只用标准库。"""
import contextlib
import io
import json
import sys
import tempfile
from collections import Counter
from pathlib import Path

from mini_harness import FakeModel, Tools, make_project, run

REPEAT = 3  # 同样的调用、同样的结果，第几次出现算打转
```

原始历史里，“模型要调什么工具”和“工具返回了什么”分在两条消息里，靠编号对应。下面这个函数把它们拼成一行。

```python
def steps(messages):
    """把历史整理成一步一行：调了什么工具、参数、结果。"""
    calls = {c["id"]: c for m in messages if m["role"] == "assistant" for c in m["tool_calls"]}
    return [{**calls[m["id"]], "result": m["content"]} for m in messages if m["role"] == "tool"]
```

拼完之后，每一行有工具名、参数和结果。后面所有判断都只看这张单子。

## 哪些毛病能用规则判？

接下来按顺序过一遍单子，返回第一个问题。没发现就返回 `None`。

```python
def diagnose(trace):
    """按顺序过一遍，返回第一个问题：（第几次调用，类型，说明）。没问题返回 None。"""
    seen, unverified = Counter(), None
    rows = steps(trace["messages"])
    for number, row in enumerate(rows, 1):
        if row["result"].startswith("ERROR"):
            return number, "工具报错", row["result"].split("'")[0].strip(": ")
        same = (row["name"], json.dumps(row["args"], sort_keys=True), row["result"])
        seen[same] += 1
        if seen[same] == REPEAT:
            return number, "原地打转", f"{row['name']} 重复了 {REPEAT} 次，结果一模一样"
        if row["name"] == "write_file":
            unverified = number
        if row["name"] == "run_tests" and row["result"].startswith("PASS"):
            unverified = None
    if trace["status"] != "done":
        return len(rows), "没做完", f"停下的原因是 {trace['status']}"
    if unverified:
        return unverified, "改完没验证", "写了文件，之后没有一次测试通过"
    if not any(r["result"].startswith("PASS") for r in rows):
        return len(rows), "没验证就收工", "说做完了，可从头到尾没有测试通过"
    return None
```

| 类型 | 判断依据 | 多半先查什么 |
|---|---|---|
| 工具报错 | 结果以 ERROR 开头 | 路径、参数、说明 |
| 原地打转 | 同调用同结果第三次 | 循环检测 |
| 没做完 | 状态不是 `done` | 步数上限、任务大小 |
| 改完没验证 | 写完后没通过测试 | 收工检查 |
| 没验证就收工 | 全程没通过测试 | 收工检查 |

有两处值得停一下。第一，测试返回 `FAIL` 不算工具报错，工具好好地干了活，只是代码还没修对。第二，“原地打转”要求名字、参数、结果三样都相同。结果里要是带时间戳、耗时，每次都差一点，就比不出来了，真实项目里比较前要先把这类噪声抹掉。

“没做完”指撞上步数上限之类的中途停下。最后两条只在状态是 `done` 时才会轮到，也就是模型自己说做完了的时候。

## 坏记录从哪来？

为了让脚本有东西可读，我们用一个照剧本走的替身造六条轨迹。

```python
class Script(FakeModel):
    """照剧本走的替身，用来造出几种典型的坏轨迹。"""

    def __init__(self, *moves):
        super().__init__()
        self.moves = list(moves)

    def __call__(self, messages, specs):
        if not self.moves:
            return {"content": "已经修好了。", "tool_calls": []}
        move = self.moves.pop(0)
        return self.ask("继续", move[0], **move[1])


def cases():
    look, test = ("read_file", {"path": "price.py"}), ("run_tests", {})
    wrong = "def discounted(price, percent):\n    return price\n"
    guess = ("write_file", {"path": "price.py", "content": wrong})
    return {
        "01-正常": FakeModel(),
        "02-路径写错": Script(("read_file", {"path": "src/price.py"}), look, guess),
        "03-反复看": Script(*[look] * 12),
        "04-没重测": Script(test, look, guess),
        "05-空口完成": Script(),
        "06-反复测": Script(*[look, test] * 5),
    }
```

`Script` 按给定的动作一个个出招，招出完了就说“已经修好了”。所以 `Script()` 什么都不传，就是一个上来就报喜的家伙。

下面把六个场景各跑一次，存成 JSON 文件。

```python
def record(folder):
    for name, model in cases().items():
        with tempfile.TemporaryDirectory() as project, contextlib.redirect_stdout(io.StringIO()):
            outcome = run(model, Tools(make_project(project)), "折扣价算错了，请修好")
        (folder / f"{name}.json").write_text(json.dumps(outcome, ensure_ascii=False), encoding="utf-8")
```

## 怎么读出结论？

最后逐个读文件、诊断、按类型计数。

```python
def report(folder):
    tally = Counter()
    for path in sorted(folder.glob("*.json")):
        problem = diagnose(json.loads(path.read_text(encoding="utf-8")))
        if problem:
            number, kind, detail = problem
            tally[kind] += 1
            where = f"第 {number} 次调用" if number else "一次工具都没调"
            print(f"{path.stem}：{where}，{kind}。{detail}")
        else:
            print(f"{path.stem}：没发现问题")
    print("汇总：" + "，".join(f"{kind} {count}" for kind, count in tally.most_common()))


if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "traces")
    if not target.exists():
        target.mkdir()
        record(target)
    report(target)
```

运行：

```bash
python3 trace_report.py
```

我们在 macOS、Python 3.14 上跑过，输出如下：

```text
01-正常：没发现问题
02-路径写错：第 1 次调用，工具报错。ERROR：FileNotFoundError: [Errno 2] No such file or directory
03-反复看：第 3 次调用，原地打转。read_file 重复了 3 次，结果一模一样
04-没重测：第 3 次调用，改完没验证。写了文件，之后没有一次测试通过
05-空口完成：一次工具都没调，没验证就收工。说做完了，可从头到尾没有测试通过
06-反复测：第 5 次调用，原地打转。read_file 重复了 3 次，结果一模一样
汇总：原地打转 2，工具报错 1，改完没验证 1，没验证就收工 1
```

看 06-反复测这条：剧本是读文件、跑测试来回倒腾。到第 5 次调用，同样的读取第三次出现，被抓住了。打转不一定是连着重复，交替着来也算。

## 数完之后修哪个？

汇总那一行是你的待办顺序，再加一层常识：次数多的、后果重的先修。偶尔一次的读错路径，和一周几次的“没测就说好了”，后者更值得动手。

然后把出问题的那次任务存下来，改成一道评测题：同样的起始文件、同样的要求，加一个能判对错的检查。上面那篇评测文章建议，从真实失败里挑 20 到 50 个简单任务起步就很好。改完 harness 重跑这批题，才知道是修好了还是挪了个地方坏。做法见[怎么评测 Agent Harness](/wiki/harness-engineering/21-harness-evals)。

LangChain 也是靠读轨迹改他们的编码智能体，他们在[文章](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)里提醒，只针对某一道题的改动可能让别的题退步。所以改一处，整批题都跑一遍。

## 规则判不了的怎么办？

规则只认形状。需求理解错了、改错了地方但测试刚好通过、回答得很客气可是没解决问题，这些都会显示“没发现问题”。评测文章的建议很直接：要读轨迹。每周抽几条通过的和没通过的，人眼看一遍。

反过来也有误报。中途报过一次错、下一步就自己纠正的运行，脚本照样记成“工具报错”。数字要抽查，别拿着计数直接下结论。

如果你一天只跑两三次智能体，直接打开记录读，比写规则快。轨迹多到读不完时，脚本才开始划算。轨迹里可能有用户数据和密钥，存之前先脱敏。

## 换成你自己的日志，改哪里？

让你的 harness 每次运行存一个 JSON 文件，长这样：

```json
{"status": "done", "messages": [
  {"role": "assistant", "tool_calls": [
    {"id": "call_1", "name": "run_tests", "args": {}}]},
  {"role": "tool", "id": "call_1", "content": "PASS\n"}
]}
```

然后把目录当参数传进去：`python3 trace_report.py <dir>`。规则里写死了 `write_file`、`run_tests`、`ERROR`、`PASS` 这几个名字，换成你的工具名和返回格式。接真实模型时，这个脚本不用调模型，它只读记录。

跑不通时先查这几样：

- 提示找不到 `mini_harness`：两个文件没放在一起。
- 提示 `list indices must be integers`：你喂的是第 29 篇生成的 `trace.json`，那里只有消息列表。套上 `status` 和 `messages` 两个字段再用。
- 改了剧本输出没变：`traces/` 已经存在，脚本直接读旧文件。删掉这个目录再跑。
- 目录名打错：脚本会新建它并写进六条练习记录，看到熟悉的文件名就要警觉。

完整代码在 [examples/harness-engineering](https://github.com/JR-Academy-Omni/jr-wiki/tree/main/examples/harness-engineering)。

## 自己改改看

先猜结果，再跑。改剧本的话记得换一个目录。

1. 把 `REPEAT` 改成 2。03-反复看 会提前到第 2 次，06-反复测 提前到第 3 次。抓得早了，误伤也会变多，想想你的场景该设几。
2. 在 04-没重测 的剧本末尾再加一个 `test`。这次它重测了，可代码还是错的，结论仍是第 3 次调用“改完没验证”。
3. 把 06-反复测 的 `* 5` 改成 `* 2`。同样的读取只出现两次，不算打转了，结论会变成第 4 次调用“没验证就收工”。

常见的误区有两个。一个是只读失败的运行，通过的那些里也藏着绕远路和侥幸过关。另一个是看到一条吓人的轨迹就大改提示词，先数数它出现过几回。

## 今天就能做的一件事

找出你最近一次智能体翻车的记录，从头往下读，在第一个不对劲的地方停住，写一句话：哪一步、什么类型、打算改哪里。攒到十条，你的待办清单就有了。

想继续往下学，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F55-trace-analysis-tutorial)，学习进度能存下来，免费的 AI 工程师内容接着看；整条路怎么走，见 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：轨迹是什么，失败任务怎么变成评测题。
- [Continually improving our agent harness](https://cursor.com/blog/continually-improving-agent-harness)：Cursor 怎么给工具错误分类、设告警。
- [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)：靠轨迹分析改 harness 的一轮实践。

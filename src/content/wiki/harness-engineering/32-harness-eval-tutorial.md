---
title: "动手比较两套 Harness：评测脚本从写到读结果"
wiki: "harness-engineering"
order: 32
description: "用固定随机种子的本地替身，把有无收工验收的两套 harness 各跑五十次，学会用全新目录、独立判分和逐题对比读出结果。"
---

你给智能体加了一道收工检查，感觉靠谱多了。同事问：好多少？有没有哪些原来能过的反而过不了？靠“感觉”可答不上来。

办法是做对照：同一个模型、同一批任务，两套 harness 各跑很多次，让评测脚本自己判对错。这篇写这样一个脚本。模型是带偷懒概率的本地替身，不联网、不花钱。

<!-- fig:32-ab -->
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
</style><svg viewBox="0 0 360 250" role="img" aria-label="50 次对比：没有验收时真的修好 29 次、谎报完成 21 次；加上收工验收后修好 50 次、谎报 0 次"><text x="20" y="28" font-size="15" text-anchor="start" class="b">A 没有验收</text><text x="340" y="28" font-size="13.5" text-anchor="end" class="s">平均 3.3 步</text><rect x="20" y="38" width="320.0" height="34" rx="4" class="f-line"/><rect x="20" y="38" width="185.6" height="34" rx="4" class="f-mint"/><rect x="207.6" y="38" width="132.4" height="34" rx="4" class="f-coral"/><text x="272.8" y="60" font-size="15" text-anchor="middle" class="b">21</text><text x="112.8" y="60" font-size="15" text-anchor="middle" class="b">29</text><text x="20" y="116" font-size="15" text-anchor="start" class="b">B 收工验收</text><text x="340" y="116" font-size="13.5" text-anchor="end" class="s">平均 5.0 步</text><rect x="20" y="126" width="320.0" height="34" rx="4" class="f-line"/><rect x="20" y="126" width="320.0" height="34" rx="4" class="f-mint"/><text x="180" y="148" font-size="15" text-anchor="middle" class="b">50</text><rect x="20" y="192" width="14.0" height="14" rx="4" class="f-mint"/><text x="42" y="204" font-size="13.5" text-anchor="start">真的修好</text><rect x="150" y="192" width="14.0" height="14" rx="4" class="f-coral"/><text x="172" y="204" font-size="13.5" text-anchor="start">说做完了，其实没有</text><text x="180" y="236" font-size="14" text-anchor="middle" class="b">代价是平均多走 1.7 步</text></svg><figcaption>本地替身跑 50 次的真实输出。替身四成偷懒是我们自己设的，所以这张图只说明方法能跑通。</figcaption></figure>

图里两条是两套 harness 各跑 50 次的结果：没有验收时有一段是“说做完了，其实没有”，加上验收后这段没了，代价是平均步数变多。

脚本叫 `eval_harness.py`，要和前两篇的 `mini_harness.py`、`guarded_harness.py` 放在同一个目录。下面的代码块按顺序拼起来就是完整文件。

为什么要跑很多次？模型同一道题做两遍，走法可能不一样。只跑一次就下结论，好比抛一次硬币就说它总是正面。把同一件事重复多次，你看到的才是“多大比例能做成”。

整套脚本只有四步：造一个会犯错的模型，把两套 harness 包成同样的调用方式，每次试验单独判分，最后汇总并逐个对比。

## 先固定什么、只改什么？

评测的第一条规矩是控制变量。模型、任务、初始文件都固定，只让 harness 不同。

```python
"""比较两套 harness：同一个替身模型、同一批初始文件，只换 harness。"""
import contextlib
import io
import random
import tempfile
from concurrent.futures import ProcessPoolExecutor
from functools import partial

import guarded_harness
import mini_harness
from mini_harness import FakeModel, Tools, make_project

TRIALS = 50
SKIP_RATE = 0.4  # 替身有四成概率没修就说做完。这个数是我们自己设的


class HastyModel(FakeModel):
    """有时偷懒的替身。随机种子固定，结果可以复现。"""

    def __init__(self, seed):
        super().__init__()
        self.lazy = random.Random(seed).random() < SKIP_RATE

    def __call__(self, messages, specs):
        if self.lazy:
            self.lazy = False  # 被打回一次就老实了
            return {"content": "已经修好了。", "tool_calls": []}
        if "还不能结束" in messages[-1]["content"]:
            return self.ask("读代码", "read_file", path="price.py")
        return super().__call__(messages, specs)
```

先把话说清楚：四成偷懒率是我们自己设的，“被打回一次就老实”也是。所以这份结果只能证明评测方法跑得通，不能当成任何真实模型上的提升。

同一个种子在两套 harness 里给出同样的偷懒与否，可以一次一次配对着看。

```python
def without_check(model, tools, task):
    return mini_harness.run(model, tools, task)


def with_check(model, tools, task):
    return guarded_harness.run(model, tools, task, approve=lambda call: False)
```

严格说，这两套差的不只是收工验收。后者还带权限规则和语法检查，步数上限是 12，前者是 10。这个替身碰不到那些差异，结果不受影响；换成真实模型，你应该另做一版只差一处的对照，才能把功劳算准。

两个函数的参数一模一样，评测代码就不用关心里面是哪一套。以后要比第三套，照这个样子再包一个函数就行。`approve` 固定返回拒绝，是为了让评测全程无人值守，不会停在那里等你点确认。

## 对错由谁说了算？

```python
def trial(harness, seed):
    """每次都用全新的目录，最后由评测自己跑测试，不听模型怎么说。"""
    with tempfile.TemporaryDirectory() as folder:
        tools = Tools(make_project(folder))
        with contextlib.redirect_stdout(io.StringIO()):
            outcome = harness(HastyModel(seed), tools, "折扣价算错了，请修好")
        return {
            "claimed": outcome["status"] == "done",
            "passed": tools.run_tests().startswith("PASS"),
            "steps": outcome["steps"],
        }
```

这里有两个要点。每次试验一个全新目录，Anthropic 的[评测指南](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)建议从干净环境开始，避免上一次留下的文件干扰下一次。判分看环境里的最终状态：`claimed` 是它自称做完，`passed` 是测试真过了，两个分开记，才抓得到谎报。

```python
def report(name, results):
    passed = sum(r["passed"] for r in results)
    false_done = sum(r["claimed"] and not r["passed"] for r in results)
    steps = sum(r["steps"] for r in results) / len(results)
    print(f"{name}  真的修好 {passed}/{len(results)}  谎报完成 {false_done}  平均步数 {steps:.1f}")


if __name__ == "__main__":
    seeds = range(TRIALS)
    with ProcessPoolExecutor(max_workers=4) as pool:  # 试次互不相干，四个一起跑
        before = list(pool.map(partial(trial, without_check), seeds))
        after = list(pool.map(partial(trial, with_check), seeds))
    report("A 没有验收", before)
    report("B 收工验收", after)
    worse = [s for s in seeds if before[s]["passed"] and not after[s]["passed"]]
    print("A 能过、B 反而没过的试次：", worse or "没有")
```

评测过程里 harness 自己打印的行被 `redirect_stdout` 收走了，不然 100 次试验会刷满屏幕。判分时评测脚本会再跑一遍测试，哪怕 B 在收工时已经跑过。裁判不沿用选手自己的记录，这样两套的分数出自同一把尺子。

## 结果怎么读？

```bash
python3 eval_harness.py
```

一百次试验每次都要启动几个测试进程，所以脚本让四个试次同时跑。它们各用各的目录，互不影响，结果和一个个跑完全一样。通常十几秒到几十秒，机器忙时会久一点。

```text
A 没有验收  真的修好 29/50  谎报完成 21  平均步数 3.3
B 收工验收  真的修好 50/50  谎报完成 0  平均步数 5.0
A 能过、B 反而没过的试次： 没有
```

| 指标 | A 没有验收 | B 收工验收 |
|---|---|---|
| 真的修好 | 29/50 | 50/50 |
| 谎报完成 | 21 | 0 |
| 平均步数 | 3.3 | 5.0 |

先看通过数，再看谎报数，然后看代价。A 的平均步数低，是因为偷懒的那些一步就收工了，步数少在这里是坏事。最后一行专门找退步：总分涨了，也可能有原来能过的反而过不了。

这 50 次做的是同一道题。按评测的习惯叫法，题目是任务（task），每尝试一次叫一个试次（trial）。50 个试次只说明这一道题上稳不稳，说明不了别的题。

## 换成真实模型要注意什么？

把 `HastyModel(seed)` 换成适配函数，接口和[最小 harness 那篇](/wiki/harness-engineering/29-build-minimal-harness)一样：收历史和工具清单，返回文字和工具调用。种子管不住真实模型的随机性，靠多次试验看通过率。调用一般要计费，先小批量试。

任务也要扩。上面那篇指南说，从真实失败里挑 20 到 50 个简单任务就是很好的起点。判分用的测试要放在智能体改不到的地方，A 这套 harness 可没拦着它改测试。跑的环境也要一致：Anthropic 报告过，在他们的内部实验里，Terminal-Bench 2.0 上[资源配置最多和最少的两组](https://www.anthropic.com/engineering/infrastructure-noise)差了 6 个百分点。两套 harness 分数只差一点时，先别急着下结论。

只是改个报错措辞这类小事，读几条轨迹可能就够了，不必每次都搭对照。指标和方法的完整讲法见[怎么评测 Agent Harness](/wiki/harness-engineering/21-harness-evals)。

## 跑不通怎么查？

提示找不到模块，检查三个文件是否在一起。长时间没输出是正常的，结果最后一起打印。数字和上面不一样，先看有没有改过 `TRIALS`、`SKIP_RATE` 或前两篇的代码；想看过程，暂时去掉 `redirect_stdout` 那一层，并把 `TRIALS` 调小。

自己改一改：把偷懒率调成 0，两套应该一样好，验收只剩开销；再把 `max_rejects` 设成 1 试试，看 B 会变成什么样。先猜，再跑。

读结果时还有几个误区。只看总分，会漏掉某些题退步、另一些题进步互相抵消的情况。只看成功率不看步数，会忽略你多花的时间和调用费用。还有一种是盯着同一批题反复调 harness，分数越来越好看，换一批新题就露馅，所以要留一些平时不看的题做最后验收。

另外，评测脚本本身也要测。故意塞一个永远偷懒的模型进去，A 应该全部不过；如果它居然通过了，先查判分代码，再谈 harness 好坏。

## 今天就能做的一件事

回想最近两次智能体把事情办砸的经过，各写成一个任务：初始文件、要求、一条能自动判对错的检查。这就是你评测集的头两题。

评测题攒起来了，学习记录也别丢。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F32-harness-eval-tutorial)后能保存进度，继续学免费的 AI 工程师内容。想看下一站学什么，翻 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：任务、试次、判分器怎么设计。
- [Infrastructure noise in agentic coding evals](https://www.anthropic.com/engineering/infrastructure-noise)：环境配置怎样让分数漂移。
- [给智能体加权限和收工检查](/wiki/harness-engineering/30-harness-permissions-hooks-tutorial)：B 组用的那套代码。

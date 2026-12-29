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


def without_check(model, tools, task):
    return mini_harness.run(model, tools, task)


def with_check(model, tools, task):
    return guarded_harness.run(model, tools, task, approve=lambda call: False)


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

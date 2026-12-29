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


def steps(messages):
    """把历史整理成一步一行：调了什么工具、参数、结果。"""
    calls = {c["id"]: c for m in messages if m["role"] == "assistant" for c in m["tool_calls"]}
    return [{**calls[m["id"]], "result": m["content"]} for m in messages if m["role"] == "tool"]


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


def record(folder):
    for name, model in cases().items():
        with tempfile.TemporaryDirectory() as project, contextlib.redirect_stdout(io.StringIO()):
            outcome = run(model, Tools(make_project(project)), "折扣价算错了，请修好")
        (folder / f"{name}.json").write_text(json.dumps(outcome, ensure_ascii=False), encoding="utf-8")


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

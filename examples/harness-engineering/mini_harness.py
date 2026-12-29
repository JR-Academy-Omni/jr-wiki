"""最小 harness：循环 + 工具 + 步数上限 + 轨迹。只用 Python 标准库。"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SYSTEM = "你是修 bug 的助手。先跑测试，再读代码，改完必须重新跑测试。"
MAX_OUTPUT = 2000

# 交给模型看的工具说明：名字、用途、参数
SPECS = [
    {"name": "read_file", "description": "读取工作目录里的一个文本文件", "args": {"path": "相对路径"}},
    {"name": "write_file", "description": "用新内容覆盖一个文件",
     "args": {"path": "相对路径", "content": "完整内容"}},
    {"name": "run_tests", "description": "运行全部单元测试，返回是否通过和报错", "args": {}},
]


class Tools:
    """真正动手的部分。模型只能提要求，执行权在这里。"""

    def __init__(self, root):
        self.root = Path(root).resolve()

    def _path(self, path):
        full = (self.root / path).resolve()
        if not full.is_relative_to(self.root):
            raise ValueError(f"{path} 在工作目录外面，请改用工作目录里的相对路径")
        return full

    def read_file(self, path):
        return self._path(path).read_text(encoding="utf-8")

    def write_file(self, path, content):
        self._path(path).write_text(content, encoding="utf-8")
        return f"已写入 {path}，共 {len(content)} 个字符"

    def run_tests(self):
        done = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-v"],
            cwd=self.root, capture_output=True, text=True, timeout=30,
        )
        return ("PASS\n" if done.returncode == 0 else "FAIL\n") + done.stderr


def clip(text):
    """输出太长时保留头尾，中间省略，别让一次输出占满上下文。"""
    if len(text) <= MAX_OUTPUT:
        return text
    half = MAX_OUTPUT // 2
    return f"{text[:half]}\n…省略 {len(text) - MAX_OUTPUT} 个字符…\n{text[-half:]}"


def execute(tools, call):
    """执行一次工具调用。出错也要变成文字还给模型，不能让循环崩掉。"""
    if call["name"] not in {spec["name"] for spec in SPECS}:
        return f"ERROR：没有 {call['name']} 这个工具"
    try:
        return clip(getattr(tools, call["name"])(**call["args"]))
    except Exception as error:
        return f"ERROR：{type(error).__name__}: {error}"


def run(model, tools, task, max_steps=10):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": task}]
    for step in range(1, max_steps + 1):
        reply = model(messages, SPECS)
        messages.append({"role": "assistant", **reply})
        if not reply["tool_calls"]:  # 模型不再要工具，这一轮就结束
            return {"status": "done", "steps": step, "messages": messages}
        for call in reply["tool_calls"]:
            result = execute(tools, call)
            messages.append({"role": "tool", "id": call["id"], "content": result})
            print(f"第 {step} 步  {call['name']:<10}  {result.splitlines()[0]}")
    return {"status": "max_steps", "steps": max_steps, "messages": messages}


class FakeModel:
    """本地替身：不联网、不花钱。它看上一条工具结果，决定下一步。"""

    def __init__(self):
        self.count = 0

    def ask(self, text, name, **args):
        self.count += 1
        return {"content": text, "tool_calls": [{"id": f"call_{self.count}", "name": name, "args": args}]}

    def __call__(self, messages, specs):
        last = messages[-1]
        if last["role"] == "user":
            return self.ask("先看看哪里坏了", "run_tests")
        if last["content"].startswith("FAIL"):
            return self.ask("测试没过，读一下代码", "read_file", path="price.py")
        if "price * percent" in last["content"]:
            fixed = last["content"].replace("price * percent", "price * (100 - percent)")
            return self.ask("折扣算反了，改掉", "write_file", path="price.py", content=fixed)
        if last["content"].startswith("已写入"):
            return self.ask("改完再验证一次", "run_tests")
        return {"content": "测试全部通过，折扣公式已修好。", "tool_calls": []}


def make_project(root):
    """造一个带 bug 的小项目：八折应该付 80，代码却算成 20。"""
    root = Path(root)
    (root / "price.py").write_text(
        "def discounted(price, percent):\n    return price * percent / 100\n", encoding="utf-8")
    (root / "test_price.py").write_text(
        "import unittest\nfrom price import discounted\n\n\n"
        "class PriceTest(unittest.TestCase):\n"
        "    def test_twenty_percent_off(self):\n"
        "        self.assertEqual(discounted(100, 20), 80)\n", encoding="utf-8")
    return root


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        project = make_project(folder)
        outcome = run(FakeModel(), Tools(project), "折扣价算错了，请修好")
        Path("trace.json").write_text(
            json.dumps(outcome["messages"], ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"结束：{outcome['status']}，共 {outcome['steps']} 步")
        print("模型说：", outcome["messages"][-1]["content"])

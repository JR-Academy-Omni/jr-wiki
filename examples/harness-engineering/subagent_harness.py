"""主智能体派活，三个子智能体各查各的，只交回结论和证据。模型是本地替身。"""
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MAX_REPORT = 200  # 结论最多多少字，超了就截断

FILES = {
    "api/orders.py": "import http\n" + "# 接口代码\n" * 300 + "TIMEOUT_SECONDS = 3\n",
    "db/schema.sql": "-- 表定义\n" * 300 + "CREATE TABLE refunds (id INT, order_id INT);\n",
    "legacy/refund_v1.py": "# 旧退款逻辑，已停用\n" * 300,
}

# 派活单：目标、只能看哪里、找什么
TASKS = [
    {"name": "查接口", "goal": "下单接口的超时是多少", "scope": "api", "find": "TIMEOUT_SECONDS"},
    {"name": "查数据表", "goal": "退款存在哪张表", "scope": "db", "find": "CREATE TABLE"},
    {"name": "查旧代码", "goal": "旧退款逻辑还在不在用", "scope": "legacy", "find": "is_enabled"},
]


class ReadOnly:
    """子智能体的工具：只能读，而且出不了派给它的目录。"""

    def __init__(self, root, scope):
        self.root, self.base = root, (root / scope).resolve()

    def read_all(self):
        # resolve 会展开软链接，指到目录外面的文件不读
        inside = [path for path in self.base.rglob("*") if path.resolve().is_relative_to(self.base)]
        files = sorted(path for path in inside if path.is_file())
        return {path.relative_to(self.root).as_posix(): path.read_text(encoding="utf-8") for path in files}


def fake_model(task, context):
    """替身：在读到的内容里找关键字。查旧代码那位会编一条证据，用来试核对管不管用。"""
    for path, text in context.items():
        for number, line in enumerate(text.splitlines(), 1):
            if task["find"] in line:
                return {"answer": line.strip(), "file": path, "line": number, "quote": line.strip()}
    path = next(iter(context))
    return {"answer": "还在用", "file": path, "line": 12, "quote": "is_enabled = True"}


def subagent(root, task):
    """一个子智能体：自己的上下文从空白开始，用完就扔，只返回一小段。"""
    context = ReadOnly(root, task["scope"]).read_all()
    report = fake_model(task, context)
    report["answer"] = report["answer"][:MAX_REPORT]
    return report, sum(len(text) for text in context.values())


def verified(root, scope, report):
    """主智能体不照单全收：证据指的那一行，真的写着这句话吗？"""
    try:
        path, line, quote = (root / report["file"]).resolve(), report["line"], report["quote"].strip()
        if not quote or not path.is_relative_to((root / scope).resolve()):
            return False  # 没有原句，或者引了派活范围以外的文件
        lines = path.read_text(encoding="utf-8").splitlines()
        return 1 <= line <= len(lines) and quote in lines[line - 1]
    except (OSError, KeyError, TypeError, AttributeError, ValueError):
        return False  # 文件不存在、缺字段、类型不对，一律当没核对上


def dispatch(root, tasks, worker=subagent):
    """并行派活。一个出错不连累别人，错误也变成一句话交回来。"""
    notes, read_total = [], 0
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(worker, root, task) for task in tasks]
        for task, job in zip(tasks, jobs):
            try:
                report, read = job.result(timeout=30)
            except Exception as error:
                notes.append(f"{task['name']}：没查成（{type(error).__name__}），需要重派")
                continue
            read_total += read
            if verified(root, task["scope"], report):
                notes.append(f"{task['name']}：{report['answer']}（{report['file']} 第 {report['line']} 行）")
            else:
                notes.append(f"{task['name']}：证据对不上，不采用，需要重查")
    return notes, read_total


def make_files(root):
    for name, text in FILES.items():
        path = Path(root) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return Path(root).resolve()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        notes, read_total = dispatch(make_files(folder), TASKS)
    print("\n".join(notes))
    print(f"子智能体一共读了 {read_total} 字，主智能体只收到 {sum(map(len, notes))} 字")

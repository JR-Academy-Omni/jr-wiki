"""断点恢复：每一步先落盘再往下走，进程死了重开也能接着干。"""
import json
import os
import sys
from pathlib import Path

ITEMS = ["首页", "课程页", "报名页", "帮助页"]


class Journal:
    """只追加的事件日志。一行一个 JSON，写完立刻刷到磁盘。"""

    def __init__(self, path):
        self.path = Path(path)
        self.events = []
        if self.path.exists():
            raw = self.path.read_bytes()
            whole = raw[: raw.rfind(b"\n") + 1]  # 最后半行是崩溃时没写完的，丢掉
            if whole != raw:
                self.path.write_bytes(whole)
            self.events = [json.loads(line) for line in whole.decode("utf-8").splitlines()]

    def add(self, kind, item):
        event = {"kind": kind, "item": item}
        with self.path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(event, ensure_ascii=False) + "\n")
            file.flush()
            os.fsync(file.fileno())
        self.events.append(event)

    def items(self, kind):
        return {event["item"] for event in self.events if event["kind"] == kind}


def translate(item):
    """这里代替“让模型干活”的一步，换成真实模型时只改这个函数。"""
    return f"{item}：译文\n"


def output_file(folder, item):
    return folder / f"{item}.txt"


def save(folder, item, text):
    """先写临时文件再改名，别人永远看不到写了一半的成品。"""
    draft = folder / f"{item}.tmp"
    draft.write_text(text, encoding="utf-8")
    os.replace(draft, output_file(folder, item))


def handoff(folder, journal):
    """给下一个会话看的进度说明，从日志生成，不靠模型回忆。"""
    done = [item for item in ITEMS if item in journal.items("done")]
    left = [item for item in ITEMS if item not in done]
    text = (f"已完成：{'、'.join(done) or '无'}\n"
            f"剩下：{'、'.join(left) or '无'}\n"
            f"下一步：{left[0] if left else '全部完成'}\n")
    (folder / "PROGRESS.md").write_text(text, encoding="utf-8")


def run(folder, crash_at=None):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    journal = Journal(folder / "journal.jsonl")
    for item in ITEMS:
        if item in journal.items("done"):
            print(f"跳过  {item}（日志里已完成）")
            continue
        if item in journal.items("start") and output_file(folder, item).exists():
            # 上次开了头、成品也在，只差记一笔：核对后补记，不重复干活
            if output_file(folder, item).read_text(encoding="utf-8").startswith(item):
                journal.add("done", item)
                handoff(folder, journal)
                print(f"补记  {item}（成品已在，核对通过）")
                continue
        journal.add("start", item)
        save(folder, item, translate(item))
        if item == crash_at:
            print(f"崩溃  {item}（成品写好了，还没记完成）", flush=True)
            os._exit(1)  # 模拟进程突然被杀：不清理、不收尾
        journal.add("done", item)
        handoff(folder, journal)
        print(f"完成  {item}")
    handoff(folder, journal)  # 上次可能崩在写进度之前，最后再生成一遍
    print((folder / "PROGRESS.md").read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)

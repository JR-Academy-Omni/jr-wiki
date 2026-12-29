"""教程代码的回归测试：python3 -m unittest -v test_examples"""
import contextlib
import io
import json
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import compact_harness
import eval_harness
import guarded_harness
import mcp_server
import mini_harness
import resumable_harness
import retry_harness
import subagent_harness
import trace_report
from mini_harness import FakeModel, Tools, clip, execute, make_project

HERE = Path(__file__).parent


def quiet(function, *args, **kwargs):
    with contextlib.redirect_stdout(io.StringIO()):
        return function(*args, **kwargs)


def call(name, **args):
    return {"id": "x", "name": name, "args": args}


class ExamplesTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.tools = Tools(make_project(self.root))

    def test_minimal_loop_fixes_bug(self):
        outcome = quiet(mini_harness.run, FakeModel(), self.tools, "修")
        self.assertEqual((outcome["status"], outcome["steps"]), ("done", 5))
        self.assertTrue(self.tools.run_tests().startswith("PASS"))

    def test_step_limit_stops_loop(self):
        model = lambda messages, specs: {"content": "", "tool_calls": [call("read_file", path="price.py")]}
        self.assertEqual(quiet(mini_harness.run, model, self.tools, "修", 3)["status"], "max_steps")

    def test_errors_become_text(self):
        self.assertIn("工作目录外面", execute(self.tools, call("read_file", path="../x")))
        self.assertIn("没有 _path", execute(self.tools, call("_path", path="x")))
        self.assertIn("FileNotFoundError", execute(self.tools, call("read_file", path="none.py")))

    def test_clip_keeps_head_and_tail(self):
        text = clip("a" * 3000 + "z")
        self.assertTrue(text.startswith("a") and text.endswith("z") and "省略" in text)

    def test_rules_resist_path_tricks(self):
        for path in (".env", "./.env", "a/../.env", ".ENV", ".env.local", "../.env", "config/.env"):
            self.assertEqual(guarded_harness.decide(call("read_file", path=path), self.tools), "deny", path)
        for path, want in (("./test_price.py", "deny"), ("tests/test_x.py", "deny"), ("price.py", "allow"), ("README.md", "ask")):
            self.assertEqual(guarded_harness.decide(call("write_file", path=path, content=""), self.tools), want)
        self.assertEqual(guarded_harness.decide(call("delete_all"), self.tools), "deny")

    def test_guarded_run(self):
        outcome = quiet(guarded_harness.run, guarded_harness.CarelessModel(), self.tools, "修", lambda c: False)
        self.assertEqual((outcome["status"], outcome["steps"]), ("done", 7))

    def test_guarded_run_gives_up_to_human(self):
        model = lambda messages, specs: {"content": "好了", "tool_calls": []}
        self.assertEqual(quiet(guarded_harness.run, model, self.tools, "修", lambda c: False)["status"], "needs_human")

    def test_stop_check_survives_timeout(self):
        def slow():
            raise subprocess.TimeoutExpired("unittest", 30)
        self.tools.run_tests = slow
        self.assertIn("TimeoutExpired", guarded_harness.before_stop(self.tools))

    def test_progress_is_rebuilt_after_late_crash(self):
        job = self.root / "job"
        quiet(resumable_harness.run, job)
        (job / "PROGRESS.md").write_text("旧的", encoding="utf-8")
        quiet(resumable_harness.run, job)
        self.assertIn("全部完成", (job / "PROGRESS.md").read_text(encoding="utf-8"))

    def test_resume_after_crash(self):
        job = self.root / "job"
        script = [sys.executable, str(HERE / "resumable_harness.py"), str(job)]
        first = subprocess.run([*script, "报名页"], capture_output=True, text=True)
        self.assertEqual(first.returncode, 1)
        with (job / "journal.jsonl").open("ab") as file:
            file.write('{"kind": "do'.encode())  # 崩溃时写了一半的行
        second = subprocess.run(script, capture_output=True, text=True)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertIn("补记  报名页", second.stdout)
        self.assertIn("下一步：全部完成", second.stdout)

    def test_eval_catches_false_done(self):
        lazy = next(s for s in range(50) if eval_harness.HastyModel(s).lazy)
        before = eval_harness.trial(eval_harness.without_check, lazy)
        after = eval_harness.trial(eval_harness.with_check, lazy)
        self.assertTrue(before["claimed"] and not before["passed"])
        self.assertTrue(after["claimed"] and after["passed"])

    def refund(self, script, amount=80, use_key=True):
        api, waits = retry_harness.FakeRefunds(script), []
        text = quiet(retry_harness.refund_tool, api, "T", "A", amount, waits.append, random.Random(1), use_key)
        return text, len(api.done), waits

    def test_retry_and_idempotency(self):
        self.assertEqual(self.refund(["busy", "lost"], use_key=False)[1], 2)
        self.assertEqual(self.refund(["busy", "lost"])[1], 1)
        self.assertGreaterEqual(self.refund(["limit"])[2][0], 2)
        text, done, waits = self.refund([], amount=-5)
        self.assertTrue(text.startswith("ERROR") and done == 0 and waits == [])
        self.assertTrue(self.refund(["limit"] * 4)[0].startswith("ERROR"))
        for script in (["lost", "busy", "busy", "busy"], ["busy"] * 4, ["lost", "limit", "limit", "limit"]):
            self.assertTrue(self.refund(script)[0].startswith("UNKNOWN"), script)

    def test_compaction_keeps_facts_and_pairs(self):
        history = []
        for message in compact_harness.session(30):
            history, _ = compact_harness.compact(history + [message], 4000)
            self.assertLessEqual(compact_harness.size(history), 4000)
            for before, after in zip(history, history[1:]):
                if after["role"] == "tool":
                    self.assertEqual(before["role"], "assistant")
        text = "".join(m["content"] for m in history)
        self.assertTrue(all(words in text for words in compact_harness.FACTS.values()))
        self.assertEqual(text.count("整数分"), 1)

    def test_trace_report_finds_first_problem(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            trace_report.record(self.root / ".")
            trace_report.report(self.root)
        text = out.getvalue()
        self.assertEqual(trace_report.diagnose({"status": "max_steps", "messages": []})[1], "没做完")
        for words in ("01-正常：没发现问题", "02-路径写错：第 1 次", "03-反复看：第 3 次", "04-没重测：第 3 次", "05-空口完成：一次工具都没调"):
            self.assertIn(words, text)

    def test_subagents(self):
        root = subagent_harness.make_files(self.root / "repo")
        notes, _ = subagent_harness.dispatch(root, subagent_harness.TASKS)
        self.assertIn("第 302 行", notes[0])
        self.assertIn("证据对不上", notes[2])

        def broken(root, task):
            if task["name"] == "查接口":
                raise RuntimeError("挂了")
            return subagent_harness.subagent(root, task)
        notes, _ = subagent_harness.dispatch(root, subagent_harness.TASKS, broken)
        self.assertIn("需要重派", notes[0])
        self.assertIn("CREATE TABLE", notes[1])

        good = {"file": "api/orders.py", "line": 302, "quote": "TIMEOUT_SECONDS"}
        self.assertTrue(subagent_harness.verified(root, "api", good))
        self.assertFalse(subagent_harness.verified(root, "legacy", good))
        for bad in ({"quote": " "}, {"line": "302"}, {"line": 0}, {"file": "api/none.py"}, {"quote": None}):
            self.assertFalse(subagent_harness.verified(root, "api", {**good, **bad}), bad)
        self.assertFalse(subagent_harness.verified(root, "api", {}))
        (root / "api/link.sql").symlink_to(root / "db/schema.sql")
        self.assertEqual(list(subagent_harness.ReadOnly(root, "api").read_all()), ["api/orders.py"])

    def test_mcp_server(self):
        meta = {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientCapabilities": {}}
        ask = lambda server, method, **params: server.reply(json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}))
        server = mcp_server.Server()
        self.assertEqual(ask(server, "tools/list")["error"]["code"], -32602)
        self.assertEqual(ask(server, "tools/list", _meta={**meta, "io.modelcontextprotocol/protocolVersion": "1900-01-01"})["error"]["code"], -32022)
        self.assertEqual(ask(server, "nope", _meta=meta)["error"]["code"], -32601)
        self.assertEqual(ask(server, "tools/call", name="x", _meta=meta)["error"]["code"], -32602)
        self.assertTrue(ask(server, "tools/call", name="search_notes", _meta=meta)["result"]["isError"])
        self.assertTrue(ask(server, "tools/call", name="search_notes", arguments="退款", _meta=meta)["result"]["isError"])
        self.assertEqual(ask(server, "tools/list", _meta=meta)["result"]["resultType"], "complete")
        self.assertEqual(server.reply("{坏的")["error"]["code"], -32700)
        self.assertIsNone(server.reply('{"jsonrpc": "2.0", "method": "notifications/initialized"}'))
        old = mcp_server.Server()
        self.assertEqual(ask(old, "initialize")["result"]["protocolVersion"], "2025-11-25")
        self.assertEqual(ask(old, "tools/list")["result"]["tools"][0]["name"], "search_notes")


if __name__ == "__main__":
    unittest.main()

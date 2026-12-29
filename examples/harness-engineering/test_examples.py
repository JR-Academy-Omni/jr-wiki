"""教程代码的回归测试：python3 -m unittest -v test_examples"""
import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import eval_harness
import guarded_harness
import mini_harness
import resumable_harness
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


if __name__ == "__main__":
    unittest.main()

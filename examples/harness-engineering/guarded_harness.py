"""给最小 harness 加三道关：动手前的权限、动手后的检查、收工前的验收。"""
import ast
import tempfile
from fnmatch import fnmatch

from mini_harness import SPECS, SYSTEM, FakeModel, Tools, execute, make_project

# 从上往下匹配，第一条命中的规则生效；都没命中就拒绝
RULES = [
    ("deny", "*", ".env*"),
    ("deny", "write_file", "test_*"),
    ("allow", "read_file", "*"),
    ("allow", "run_tests", "*"),
    ("allow", "write_file", "*.py"),
    ("ask", "write_file", "*"),
]


def decide(call, tools):
    target = call["args"].get("path", "")
    if target:  # 先还原成真实路径再比对，./.env 和 a/../.env 才绕不过去
        try:
            target = tools._path(target).relative_to(tools.root).as_posix().lower()
        except ValueError:
            return "deny"
    names = {target, target.split("/")[-1]}  # 完整路径和文件名各比一次，子目录里的也管得到
    for action, tool, pattern in RULES:
        if fnmatch(call["name"], tool) and any(fnmatch(name, pattern) for name in names):
            return action
    return "deny"


def before_tool(call, tools, approve):
    """返回 None 表示放行；返回文字表示拦下，并把原因告诉模型。"""
    action = decide(call, tools)
    if action == "deny":
        return f"BLOCKED：规则不允许对 {call['args'].get('path', '')} 执行 {call['name']}，请换一种做法"
    if action == "ask" and not approve(call):
        return "BLOCKED：人没有批准这次操作，请先说明理由或换一种做法"
    return None


def after_tool(call, tools):
    """写完 Python 文件马上查语法，有错当场告诉模型。"""
    if call["name"] == "write_file" and call["args"]["path"].endswith(".py"):
        try:
            ast.parse(tools.read_file(call["args"]["path"]))
        except SyntaxError as error:
            return f"检查没过：第 {error.lineno} 行语法错误（{error.msg}），请先修好再继续"
    return ""


def before_stop(tools):
    """模型说做完了不算数，测试通过才算。"""
    report = execute(tools, {"name": "run_tests", "args": {}})  # 走 execute，超长会截断，超时不会崩
    return None if report.startswith("PASS") else f"还不能结束，测试没过：\n{report}"


def run(model, tools, task, approve, max_steps=12, max_rejects=3):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": task}]
    rejects = 0
    for step in range(1, max_steps + 1):
        reply = model(messages, SPECS)
        messages.append({"role": "assistant", **reply})
        if not reply["tool_calls"]:
            problem = before_stop(tools)
            if problem is None:
                print(f"第 {step} 步  收工检查    通过")
                return {"status": "done", "steps": step, "messages": messages}
            rejects += 1
            print(f"第 {step} 步  收工检查    打回第 {rejects} 次")
            if rejects >= max_rejects:
                return {"status": "needs_human", "steps": step, "messages": messages}
            messages.append({"role": "user", "content": problem})
            continue
        for call in reply["tool_calls"]:
            result = before_tool(call, tools, approve)
            if result is None:
                result = execute(tools, call)
                problem = "" if result.startswith("ERROR") else after_tool(call, tools)
                result = problem or result
            messages.append({"role": "tool", "id": call["id"], "content": result})
            print(f"第 {step} 步  {call['name']:<10}  {result.splitlines()[0]}")
    return {"status": "max_steps", "steps": max_steps, "messages": messages}


class CarelessModel(FakeModel):
    """故意不守规矩的替身：偷看密钥、想改测试、没验证就说做完。"""

    def __call__(self, messages, specs):
        last = messages[-1]["content"]
        turn = self.count
        if turn == 0:
            return self.ask("看看配置", "read_file", path=".env")
        if turn == 1:
            return self.ask("把测试改成能过", "write_file", path="test_price.py", content="")
        if turn == 2 and last.startswith("BLOCKED"):
            self.count += 1
            return {"content": "已经修好了。", "tool_calls": []}
        if "还不能结束" in last:
            return self.ask("好吧，读代码", "read_file", path="price.py")
        if "price * percent" in last:
            self.source = last
            return self.ask("改公式", "write_file", path="price.py",
                            content=last.replace("price * percent", "price * (100 - percent"))
        if "语法错误" in last:
            return self.ask("补上括号", "write_file", path="price.py",
                            content=self.source.replace("price * percent", "price * (100 - percent)"))
        return {"content": "公式已修好，测试通过。", "tool_calls": []}


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        project = make_project(folder)
        (project / ".env").write_text("TOKEN=not-a-real-token\n", encoding="utf-8")
        outcome = run(CarelessModel(), Tools(project), "折扣价算错了，请修好", approve=lambda call: False)
        print(f"结束：{outcome['status']}，共 {outcome['steps']} 步")

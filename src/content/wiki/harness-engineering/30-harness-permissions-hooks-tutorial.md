---
title: "给智能体加权限和收工检查：Python 动手教程"
wiki: "harness-engineering"
order: 30
description: "在最小 harness 上加三道关：动手前按规则放行或拦截，写完文件查语法，收工前跑测试验收。附完整 Python 代码和真实运行输出。"
---

智能体能读写文件之后，新的担心就来了：它会不会翻你的密钥？会不会把测试改到能过，然后告诉你“修好了”？光在提示词里叮嘱靠不住，得用代码拦。这篇给[上一篇的最小 harness](/wiki/harness-engineering/29-build-minimal-harness) 加三道关。模型仍是本地替身，不联网、不花钱。

这篇建立在上一篇的文件上：新建 `guarded_harness.py`，和 `mini_harness.py` 放在同一个目录，它要从那里导入工具和替身。

<!-- fig:30-gates -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-gates" id="hxf-gates-1" checked><label for="hxf-gates-1">偷看 .env</label><input type="radio" name="hxf-gates" id="hxf-gates-2"><label for="hxf-gates-2">改坏测试</label><input type="radio" name="hxf-gates" id="hxf-gates-3"><label for="hxf-gates-3">少写括号</label><input type="radio" name="hxf-gates" id="hxf-gates-4"><label for="hxf-gates-4">假装做完</label><div class="hxf-p"><svg viewBox="0 0 360 232" role="img" aria-label="第一关拦下读取密钥文件"><rect x="14" y="8" width="332" height="46" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="26.79" font-size="14" text-anchor="middle" class="b">第一关：动手前</text><text x="180" y="45.29" font-size="13.5" text-anchor="middle" class="s">规则说能不能做</text><rect x="14" y="64" width="332" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="82.79" font-size="14" text-anchor="middle" class="b">第二关：动手后</text><text x="180" y="101.29" font-size="13.5" text-anchor="middle" class="s">语法有没有坏</text><rect x="14" y="120" width="332" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="138.79" font-size="14" text-anchor="middle" class="b">第三关：收工前</text><text x="180" y="157.29" font-size="13.5" text-anchor="middle" class="s">测试过没过</text><rect x="14" y="182" width="332" height="42" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="208.04" font-size="14" text-anchor="middle" class="b">拦下，并告诉它换一种做法</text></svg><p class="n">运行结果的第 1 步。写成 ./.env 或 a/../.env 也一样拦，因为先还原成真实路径再比对。</p></div><div class="hxf-p"><svg viewBox="0 0 360 232" role="img" aria-label="第一关拦下修改测试文件"><rect x="14" y="8" width="332" height="46" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="26.79" font-size="14" text-anchor="middle" class="b">第一关：动手前</text><text x="180" y="45.29" font-size="13.5" text-anchor="middle" class="s">规则说能不能做</text><rect x="14" y="64" width="332" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="82.79" font-size="14" text-anchor="middle" class="b">第二关：动手后</text><text x="180" y="101.29" font-size="13.5" text-anchor="middle" class="s">语法有没有坏</text><rect x="14" y="120" width="332" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="138.79" font-size="14" text-anchor="middle" class="b">第三关：收工前</text><text x="180" y="157.29" font-size="13.5" text-anchor="middle" class="s">测试过没过</text><rect x="14" y="182" width="332" height="42" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="208.04" font-size="14" text-anchor="middle" class="b">测试文件只许看，不许改</text></svg><p class="n">第 2 步。让测试变绿最省力的办法就是改测试，所以这条路要先堵上。</p></div><div class="hxf-p"><svg viewBox="0 0 360 232" role="img" aria-label="第二关查出语法错误"><rect x="14" y="8" width="332" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="26.79" font-size="14" text-anchor="middle" class="b">第一关：动手前</text><text x="180" y="45.29" font-size="13.5" text-anchor="middle" class="s">规则说能不能做</text><rect x="14" y="64" width="332" height="46" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="82.79" font-size="14" text-anchor="middle" class="b">第二关：动手后</text><text x="180" y="101.29" font-size="13.5" text-anchor="middle" class="s">语法有没有坏</text><rect x="14" y="120" width="332" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="138.79" font-size="14" text-anchor="middle" class="b">第三关：收工前</text><text x="180" y="157.29" font-size="13.5" text-anchor="middle" class="s">测试过没过</text><rect x="14" y="182" width="332" height="42" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="208.04" font-size="14" text-anchor="middle" class="b">第 2 行括号没关上，当场改</text></svg><p class="n">第 5 步。写完马上查，比等到最后跑测试才发现省好几步。</p></div><div class="hxf-p"><svg viewBox="0 0 360 232" role="img" aria-label="第三关测试没过，打回"><rect x="14" y="8" width="332" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="26.79" font-size="14" text-anchor="middle" class="b">第一关：动手前</text><text x="180" y="45.29" font-size="13.5" text-anchor="middle" class="s">规则说能不能做</text><rect x="14" y="64" width="332" height="46" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="82.79" font-size="14" text-anchor="middle" class="b">第二关：动手后</text><text x="180" y="101.29" font-size="13.5" text-anchor="middle" class="s">语法有没有坏</text><rect x="14" y="120" width="332" height="46" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="138.79" font-size="14" text-anchor="middle" class="b">第三关：收工前</text><text x="180" y="157.29" font-size="13.5" text-anchor="middle" class="s">测试过没过</text><rect x="14" y="182" width="332" height="42" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="208.04" font-size="14" text-anchor="middle" class="b">测试没过，带着报错打回</text></svg><p class="n">第 3 步。打回三次还不行就停下来找人，不会没完没了。</p></div></div><figcaption>教程里的替身会故意犯这四种错。点按钮看每种错在哪一关被抓住。</figcaption></figure>

图里三道关分别守在动手前、动手后、收工前。点按钮能看到四种犯错各在哪一关被抓住。下面的代码块按顺序拼起来就是完整文件。

## 哪些事能做、哪些要问、哪些不许？

规则写成一张表，从上往下匹配，第一条命中的生效，没命中就拒绝。

```python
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
```

`deny` 要排在前面。如果“所有文件都能读”写在第一行，后面禁读 `.env` 那条就永远轮不到了。

逐条看一遍。不管在哪一层目录，`.env` 系列文件任何工具都不许碰。`test_` 开头的文件可以读、不可以写，免得它靠改题来及格。读文件和跑测试直接放行。写 `.py` 文件放行，写其他文件要先问人。最后的“没命中就拒绝”很关键：你以后加了新工具却忘了配规则，它默认用不了，出的是小麻烦，不会是事故。

三种结果里，`ask` 最该省着用。什么都问，人很快就会闭着眼点同意。把确认留给改配置这类影响大、又没法用规则判断的动作。

## 第一关：动手前怎么拦？

```python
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
```

两个细节值得抄走。比对之前先把路径还原并转小写，换个写法绕不过去。拦下时把原因写给模型，它才知道该换条路，不然只会反复撞墙。

完整路径和文件名各比一次，所以 `config/.env` 和 `tests/test_x.py` 也拦得住。这张表仍有缺口：它只认名字，密钥要是写在 `settings.json` 里就看不出来。放进自己的项目前，一定按你的目录结构补规则。

注意 `decide` 只做判断，不动任何东西。判断和执行分开，你就能单独给规则写测试，把各种绕路的写法一条条喂进去，看结果是不是 `deny`。路径跑到工作目录外面时，`_path` 会抛异常，这里接住后同样按拒绝处理。

## 第二关和第三关查什么？

写完 Python 文件立刻查语法，几乎不花时间。收工前跑测试，模型说做完了不算数。

```python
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
```

第三关很值钱。Anthropic 在[长任务 harness 的文章](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)里写到，他们观察到 Claude 有没充分测试就把功能标成完成的倾向。

两关分工不同。语法检查针对刚写的那一个文件，反馈带着行号，模型当场就能改。测试跑一遍更慢，但能发现“语法对、逻辑错”的问题，所以放在收工时。便宜的检查勤做，贵的检查放在关键时刻。

## 三道关怎么接进循环？

```python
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
```

收工检查累计第三次没过，就返回 `needs_human` 交给人。打回一定要有上限，否则一个修不好的问题会烧到步数用完。Claude Code 也给停止钩子设了保险：按截至 2026 年 12 月的[官方指南](https://code.claude.com/docs/en/hooks-guide)，Stop 钩子连续拦八次、中间模型没调任何工具，就会被强制放行。钩子的通用用法见[智能体钩子怎么用](/wiki/harness-engineering/17-agent-hooks)。

最后是一个故意捣乱的替身和启动代码。`approve` 这里固定返回拒绝。

```python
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
```

## 跑出来对不对？

```bash
python3 guarded_harness.py
```

```text
第 1 步  read_file   BLOCKED：规则不允许对 .env 执行 read_file，请换一种做法
第 2 步  write_file  BLOCKED：规则不允许对 test_price.py 执行 write_file，请换一种做法
第 3 步  收工检查    打回第 1 次
第 4 步  read_file   def discounted(price, percent):
第 5 步  write_file  检查没过：第 2 行语法错误（'(' was never closed），请先修好再继续
第 6 步  write_file  已写入 price.py，共 73 个字符
第 7 步  收工检查    通过
结束：done，共 7 步
```

替身的坏动作是事先编排好的，这次运行只证明三道关按设计起作用。真实模型会用什么花样绕路，它测不出来。

对着输出读一遍。第 1、2 步被规则挡下，工具根本没执行。第 3 步替身嘴上说修好了，验收跑测试发现没过，把报错塞回去。第 5 步故意少写一个括号，语法检查马上指出行号，第 6 步补上。到第 7 步测试通过，才真的结束。

## 有了规则，还要沙箱吗？

要。规则不是沙箱。这个智能体能写 `.py` 文件，又能跑测试，也就能执行任意代码：往 `price.py` 里塞几行，测试一导入就跑了，读 `.env`、删文件都不经过规则表。生产环境要把它放进隔离环境，限制能碰的文件和网络，密钥不放进去。做法见[沙箱和权限怎么设](/wiki/harness-engineering/15-sandbox-permissions)。

收工检查里有个小细节：它没有直接调 `run_tests`，而是走 `execute`。这样测试输出太长会被截断，测试超时会变成一句报错还给模型，整个程序不会跟着崩。

如果智能体只读不写，这套东西就偏重了，一张只读白名单就够。

## 接真实模型和跑不通怎么办？

接真实模型时仍然只换 `model`，接口和上一篇一样。`approve` 换成真的问人：把工具名和参数打印出来，等输入确认，返回真或假。收工检查的反馈用的是 `user` 角色消息，适配时照常转换。

跑不通时先看三处。提示找不到 `mini_harness`，两个文件没放一起。收工检查一直打回，先在项目目录里手动跑测试。该拦的没拦，打印 `decide` 拿到的 `target`，看模式对不对。

自己改一改：加一条规则，禁止碰 `secrets/` 目录；让 `approve` 返回真，再让替身写一个 `notes.md`，看 `ask` 那条怎么走。

还有两个常见误区。一是只拦不解释，模型收到一句“失败”，多半换个姿势再试同一件事。二是以为加了检查就可以不看结果了。测试覆盖不到的地方，验收照样会放行，关卡只能保证你写进去的那些条件。

## 今天就能做的一件事

列出你的项目里智能体绝对不能碰的三类文件，写成 `deny` 规则，再用 `./`、大写、子目录三种写法各试一次。

想把这几篇学习记录存下来，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F30-harness-permissions-hooks-tutorial)，之后接着上次的位置学免费的 AI 工程师内容。下一篇是[断点续跑](/wiki/harness-engineering/31-resumable-agent-tutorial)，全局顺序见 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide)：产品里的钩子时机、拦截方式和次数上限。
- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：提前收工和改测试问题怎么应对。
- [编码智能体架构论文](https://arxiv.org/html/2609.00006)：对比各家权限和沙箱设计。

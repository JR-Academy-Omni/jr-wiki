---
title: "从零写一个最小 Agent Harness：120 行 Python 跑通"
wiki: "harness-engineering"
order: 29
description: "用一百二十来行标准库 Python 写出循环、三个工具、步数上限和轨迹记录，模型用本地替身，不联网不花钱，照着贴就能跑通一次修 bug。"
---

智能体的文章看了一堆，框架文档也翻过，可一问“它里面到底怎么转的”，还是有点虚。最快的办法是自己写一个小的。这篇带你写一个最小的 harness（模型外面那一整层），让它修好一个折扣算错的 bug。模型用本地替身代替，不联网、不花钱，只要装了 Python 3.10 以上就行。

一个能跑的 harness 要有四样东西：调模型的循环、能动手的工具、停下来的条件、一份记录。下面这一个文件全包了。

<!-- fig:29-code -->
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
</style><svg viewBox="0 0 360 330" role="img" aria-label="程序结构：run 循环调用模型替身，再用 execute 执行 Tools 里的三个工具，结果记进 messages"><rect x="90" y="8" width="180" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="26.15" font-size="15" text-anchor="middle" class="b">run()</text><text x="180" y="44.65" font-size="13.5" text-anchor="middle" class="s">循环和步数上限</text><path d="M130 52L96.5895 80.1352" class="ln"/><path d="M92 84L94.9 75.0L101.3 82.7Z" class="hd"/><path d="M230 52L263.411 80.1352" class="ln"/><path d="M268 84L258.7 82.7L265.1 75.0Z" class="hd"/><rect x="8" y="84" width="164" height="58" rx="12" class="sky" stroke-width="1.6"/><text x="90" y="109.15" font-size="15" text-anchor="middle" class="b">FakeModel</text><text x="90" y="127.65" font-size="13.5" text-anchor="middle" class="s">本地替身，决定下一步</text><rect x="188" y="84" width="164" height="58" rx="12" class="sun" stroke-width="1.6"/><text x="270" y="109.15" font-size="15" text-anchor="middle" class="b">execute()</text><text x="270" y="127.65" font-size="13.5" text-anchor="middle" class="s">执行，报错也变文字</text><path d="M268 142L268 164" class="ln"/><path d="M268 170L263.0 162.0L273.0 162.0Z" class="hd"/><rect x="188" y="170" width="164" height="30" rx="8" class="mint" stroke-width="1.6"/><text x="270" y="189.86" font-size="13.5" text-anchor="middle" class="b">read_file</text><rect x="188" y="206" width="164" height="30" rx="8" class="mint" stroke-width="1.6"/><text x="270" y="225.86" font-size="13.5" text-anchor="middle" class="b">write_file</text><rect x="188" y="242" width="164" height="30" rx="8" class="mint" stroke-width="1.6"/><text x="270" y="261.86" font-size="13.5" text-anchor="middle" class="b">run_tests</text><path d="M188 222L178 222" class="ln"/><path d="M172 222L180.0 217.0L180.0 227.0Z" class="hd"/><rect x="8" y="186" width="164" height="72" rx="12" class="plain" stroke-width="1.6"/><text x="90" y="208.9" font-size="15" text-anchor="middle" class="b">messages</text><text x="90" y="227.4" font-size="13.5" text-anchor="middle" class="s">历史记录，越来越长</text><text x="90" y="245.9" font-size="13.5" text-anchor="middle" class="s">最后存成 trace.json</text><path d="M90 186L90 148" class="ln"/><path d="M90 142L95.0 150.0L85.0 150.0Z" class="hd"/><text x="180" y="300" font-size="14" text-anchor="middle" class="b">换成真实模型，只动左上那一块</text><text x="180" y="320" font-size="13" text-anchor="middle" class="s">其余三块不用改</text></svg><figcaption>四块各管一件事。模型换了，工具、循环和记录都不用动。</figcaption></figure>

图里 `run` 是总调度，左边的模型替身决定下一步，右边的 `execute` 负责真正动手，每一步都记进 `messages`。把下面的代码块按顺序贴进 `mini_harness.py`，就是完整文件。

## 为什么模型外面还要包一层？

模型本身只会收文字、吐文字。它看不见你的硬盘，跑不了测试，上一轮说过什么也得由别人替它带上。你在聊天窗口里让它修 bug，实际干活的是你：复制报错、贴代码、把改好的内容存回去、再跑一次。harness 做的就是把你这双手换成程序。

所以先别急着找框架。把这几个动作亲手写一遍，以后看任何产品，你都能问到点子上：它给模型看什么、让它动什么、什么时候让它停。

## 模型能用哪些工具？

先交代导入、给模型的话，还有工具清单。`SPECS` 只是说明书：名字、用途、参数。

```python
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
```

说明写得好不好，直接影响真实模型会不会调错，细节见[智能体工具怎么设计](/wiki/harness-engineering/07-agent-tool-design)。

## 谁来真正动手？

模型只会提要求，读写文件、跑测试都由 `Tools` 执行。`_path` 会把路径还原成真实位置，跑到工作目录外面就拒绝。

```python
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
```

接下来两个小函数很容易被省掉。`clip` 把过长的输出掐掉中间；`execute` 把异常变成文字还给模型。工具一报错整个程序就崩，模型连改正的机会都没有。

```python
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
```

有个坑先记下：`read_file` 的结果也会被截。换成大文件，模型拿着缺了中间的内容整篇覆盖写回去，代码就丢了。真要用，得给读文件加分段读取。

## 循环什么时候停？

整个 harness 的心脏就是这十几行。

```python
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
```

停止条件有两个。模型不再要工具就结束，OpenAI 介绍 [Codex 的循环](https://openai.com/index/unrolling-the-codex-agent-loop/)时描述的也是这个结束信号。另一个是步数上限，防止它原地打转。成熟一点的实现限得更多，比如 [mini-swe-agent 的代码](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/agents/default.py)里还有花费和时长限制。循环本身的更多细节见[智能体循环怎么工作](/wiki/harness-engineering/04-agent-loop)。

顺着读一遍。开头 `messages` 里只有两条：给模型的规矩和你的任务。每一轮，模型拿到全部历史和工具清单，回一段话，可能带几个工具调用。回复先记下来，再挨个执行，结果用 `tool` 角色接在后面，带上对应的调用编号，模型才分得清哪条结果回答的是哪次请求。

下一轮它看到的历史就长了一截。模型的“记性”全靠这个列表，你删掉哪条，它就不知道哪件事发生过。

## 没有真实模型怎么跑？

`FakeModel` 是个写死规则的替身：看上一条结果，决定下一步。

```python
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
```

最后造一个带 bug 的小项目并跑起来。轨迹（trace，每一步的完整记录）会存进当前目录的 `trace.json`。

```python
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
```

## 跑起来是什么样？

```bash
python3 mini_harness.py
```

```text
第 1 步  run_tests   FAIL
第 2 步  read_file   def discounted(price, percent):
第 3 步  write_file  已写入 price.py，共 73 个字符
第 4 步  run_tests   PASS
结束：done，共 5 步
模型说： 测试全部通过，折扣公式已修好。
```

第 5 步只有一句回答、没调工具，所以不打印工具行。

替身证明了这套管道是通的：工具能执行，结果能传回去，循环能停，记录能留下。它没有证明任何关于模型能力的事。替身只认识这一个 bug，换个题就傻了。

这个版本也很薄：没有权限规则，没有收工验收，历史只增不减。需要框架吗？先别急。一篇分析编码智能体架构的[论文](https://arxiv.org/html/2609.00006)指出，[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) 用约 100 行就实现了他们划分的七个子系统。反过来，你只是想日常写代码的话，直接用现成工具更划算。

## 接真实模型要改哪里？

只换传给 `run` 的那个 `model`。它是任何能这样调用的东西：

```text
输入：messages（历史记录）、specs（工具清单）
输出：{"content": 文字,
      "tool_calls": [{"id": 编号, "name": 工具名, "args": 参数字典}]}
```

你要写的适配函数做三件事：把 `SPECS` 转成服务商要求的工具格式；把历史里的角色和工具结果转成它认的消息格式；把回复转回上面的字典。按服务商当前文档写，记得处理超时和限流。真实调用一般要计费，先把步数上限设小。

## 跑不通怎么查？

- 提示没有 `is_relative_to`：Python 版本太旧，升到 3.10 以上。
- 中途出现 `ERROR` 开头的行：工具抛了异常，打开 `trace.json` 看完整内容。
- 结束状态是 `max_steps`：多半是改过代码后替身的判断条件对不上了，看最后几条记录。

想练手就自己改一改。把步数上限调成 2，看结束状态；或者给 `Tools` 加一个 `list_files`，同时记得在 `SPECS` 里登记。

## 新手常踩哪几个坑？

第一个坑是把工具报错直接抛出去。文件路径写错是常事，把错误交回给模型，它下一步就可能改对；程序崩了就什么都没了。

第二个坑是没有步数上限。“模型总会停下来的”这种信心，花钱的时候很贵。

第三个坑是只打印不保存。终端一关，出过什么事就说不清了。哪怕只是一个 JSON 文件，也比没有强。轨迹里会带本机的目录路径，发给别人前先看一眼。

## 今天就能做的一件事

把文件贴好跑一遍，然后打开 `trace.json` 从头读到尾。哪一步模型看到了什么、凭什么做下一个决定，读完你心里就有数了。

下一步可以看[给它加权限和收工检查](/wiki/harness-engineering/30-harness-permissions-hooks-tutorial)。想记住学到哪了，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F29-build-minimal-harness)，保存进度，接着学免费的 AI 工程师内容。整体顺序参考 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)：一个很小的编码智能体，适合对照着读。
- [mini-swe-agent 的循环实现](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/agents/default.py)：看步数、花费、时长限制怎么写。
- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)：讲清一轮循环里发生什么。
- [编码智能体架构论文](https://arxiv.org/html/2609.00006)：看成熟系统比这 120 行多了什么。

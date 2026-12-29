---
title: "动手写子智能体：并行派活和收结论"
wiki: "harness-engineering"
order: 56
description: "用 Python 标准库写一个主智能体派活、三个子智能体并行查资料的小程序，练会派活单、只读限制、证据核对和失败隔离，附真实运行输出。"
---

让智能体查三件事，它把接口代码、表定义、旧脚本全读进了对话里。等轮到干正事，上下文（模型这一次能看到的全部内容）已经塞得满满当当，它开始忘事。

子智能体就是为这个准备的：主智能体写一张派活单，另开一个干净的上下文去查，查完只交回结论和证据。读过的几千行留在那边，用完就扔。这篇用标准库写一个最小版本，模型是本地替身，不联网、不花钱。要先弄清什么时候值得派，看[子智能体什么时候用](/wiki/harness-engineering/11-subagents)。

<!-- fig:56-sub -->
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
</style><svg viewBox="0 0 360 386" role="img" aria-label="主智能体派出三个子智能体各查一个目录，结论先核对证据，两条采用一条退回"><rect x="70" y="8" width="220" height="50" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="28.79" font-size="14" text-anchor="middle" class="b">主智能体派活</text><text x="180" y="47.29" font-size="13.5" text-anchor="middle" class="s">目标、范围、找什么</text><path d="M110 58L66.9923 86.6718" class="ln"/><path d="M62 90L65.9 81.4L71.4 89.7Z" class="hd"/><rect x="8" y="90" width="108" height="82" rx="12" class="sky" stroke-width="1.6"/><text x="62" y="117.72" font-size="14.5" text-anchor="middle" class="b">查接口</text><text x="62" y="136.22" font-size="13.5" text-anchor="middle" class="s">只看 api</text><text x="62" y="154.72" font-size="13.5" text-anchor="middle" class="s">超时 3 秒</text><path d="M62 172L62 194" class="ln"/><path d="M62 200L57.0 192.0L67.0 192.0Z" class="hd"/><path d="M180 58L180 84" class="ln"/><path d="M180 90L175.0 82.0L185.0 82.0Z" class="hd"/><rect x="126" y="90" width="108" height="82" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="117.72" font-size="14.5" text-anchor="middle" class="b">查数据表</text><text x="180" y="136.22" font-size="13.5" text-anchor="middle" class="s">只看 db</text><text x="180" y="154.72" font-size="13.5" text-anchor="middle" class="s">refunds 表</text><path d="M180 172L180 194" class="ln"/><path d="M180 200L175.0 192.0L185.0 192.0Z" class="hd"/><path d="M250 58L293.008 86.6718" class="ln"/><path d="M298 90L288.6 89.7L294.1 81.4Z" class="hd"/><rect x="244" y="90" width="108" height="82" rx="12" class="coral" stroke-width="1.6"/><text x="298" y="117.72" font-size="14.5" text-anchor="middle" class="b">查旧代码</text><text x="298" y="136.22" font-size="13.5" text-anchor="middle" class="s">只看 legacy</text><text x="298" y="154.72" font-size="13.5" text-anchor="middle" class="s">编了一条</text><path d="M298 172L298 194" class="ln"/><path d="M298 200L293.0 192.0L303.0 192.0Z" class="hd"/><rect x="8" y="200" width="344" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="220.79" font-size="14" text-anchor="middle" class="b">核对证据</text><text x="180" y="239.29" font-size="13.5" text-anchor="middle" class="s">指的那一行，真的写着这句话吗？</text><path d="M110 250L110 274" class="ln"/><path d="M110 280L105.0 272.0L115.0 272.0Z" class="hd"/><path d="M280 250L280 274" class="ln"/><path d="M280 280L275.0 272.0L285.0 272.0Z" class="hd"/><rect x="8" y="280" width="208" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="112" y="307.04" font-size="14" text-anchor="middle" class="b">前两条对得上：采用</text><rect x="226" y="280" width="126" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="289" y="307.04" font-size="14" text-anchor="middle" class="b">退回重查</text><text x="180" y="352" font-size="13.5" text-anchor="middle" class="b">一共读了 7877 字，主智能体只收到 137 字</text><text x="180" y="374" font-size="13" text-anchor="middle" class="s">数字来自程序输出</text></svg><figcaption>读的脏活留在子智能体那边，带回来的只有结论和证据。</figcaption></figure>

图里的顺序是：派活，三份各查各的，核对证据，只收结论。下面照这个顺序写，所有 `python` 代码块拼起来就是完整的 `subagent_harness.py`。

## 派活单要写什么？

Anthropic 在[多智能体研究系统的文章](https://www.anthropic.com/engineering/multi-agent-research-system)里说，每个子智能体需要目标、输出格式、用什么工具和资料的指引、清楚的任务边界。派得含糊，它们会重复劳动或漏掉东西。

我们的派活单缩成三项：目标、只能看哪里、找什么。输出格式由代码固定。

```python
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
```

三个目录里塞了几百行注释，模拟“要翻很多东西才能找到一句话”的情形。`legacy` 里故意没有 `is_enabled`，等会儿看它怎么交差。

## 子智能体的工具怎么限制？

查资料不需要写权限，那就别给。

```python
class ReadOnly:
    """子智能体的工具：只能读，而且出不了派给它的目录。"""

    def __init__(self, root, scope):
        self.root, self.base = root, (root / scope).resolve()

    def read_all(self):
        # resolve 会展开软链接，指到目录外面的文件不读
        inside = [path for path in self.base.rglob("*") if path.resolve().is_relative_to(self.base)]
        files = sorted(path for path in inside if path.is_file())
        return {path.relative_to(self.root).as_posix(): path.read_text(encoding="utf-8") for path in files}
```

这个类只有读的方法，读哪个目录由派活方决定，模型传不进路径。软链接要单独防：目录里要是有个指向外面的链接文件，不检查就会顺着读出去。这几行只管得住这个类自己，子智能体要是还能跑命令，就得靠真正的隔离，见[沙箱和权限怎么设](/wiki/harness-engineering/15-sandbox-permissions)。

## 子智能体交回什么？

每个子智能体从空白上下文开始，只装它范围里的文件，返回一小段结果。

```python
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
```

`context` 是函数里的局部变量，函数一返回就没人用它了，这就是隔离。`report` 里有四样：结论、文件、行号、原句。后三样是给主智能体核对用的。

替身模型只会按关键字找行。找不到时它会编一条证据，这是我们特意安排的，好看看下一步拦不拦得住。论文里拆解过的 Hermes 也是类似路数：子智能体用全新对话，[只把摘要交回来](https://arxiv.org/html/2609.00006)。

## 交回来的话能直接信吗？

别急着信。先看引用齐不齐、文件在不在派给它的目录里，再打开那个文件，看那一行是不是真写着这句话。

```python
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
```

它只能证明“这句话确实在那里”，证明不了结论对。子智能体引了一行注释掉的旧配置，核对照样通过。重要的结论，主智能体或你自己还得读一读上下文。

## 怎么并行派，又不互相拖累？

用线程池同时发出去，按派活顺序收。

```python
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
```

某个子智能体抛异常，只在它那一条记“需要重派”，另外两条照常收。证据对不上也单独标出来。

`timeout=30` 要看仔细。它只是主程序不再等这一条的结果，线程不会被杀掉。`with` 代码块结束时还会等所有线程跑完，所以一个卡死的子智能体仍能让整个 `dispatch` 回不来。超时应该设在模型调用和工具调用上，让子智能体自己退出。

## 跑起来长什么样？

```python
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
```

```bash
python3 subagent_harness.py
```

我们在 macOS、Python 3.14 上跑过：

```text
查接口：TIMEOUT_SECONDS = 3（api/orders.py 第 302 行）
查数据表：CREATE TABLE refunds (id INT, order_id INT);（db/schema.sql 第 301 行）
查旧代码：证据对不上，不采用，需要重查
子智能体一共读了 7877 字，主智能体只收到 137 字
```

读了 7877 字，主智能体手里只进了 137 字。第三条编出来的“还在用”被挡在门外。

替身证明的是流程接得上：范围限制、交接格式、核对、失败隔离。它证明不了真实模型能找对、会老实引用，也看不出并行能快多少。

## 接真实模型改哪里？

主要换 `fake_model`。把 `task` 里的 `goal`、`find` 和读到的内容交给模型，要求按 `answer`、`file`、`line`、`quote` 四个字段返回。

真实模型的返回没这么规矩：缺字段、行号写成文字、引用留空都有可能。`verified` 把这些一律当成没核对上，那一条会标成需要重查，不会拖垮整个派活。引用太短也要当心，比如只引一个括号，几乎哪一行都对得上，可以再加一个最短长度。

用现成工具的话，截至 2026 年 12 月的 [Claude Code 官方文档](https://code.claude.com/docs/en/sub-agents)是这样定义的：在项目的 `.claude/agents/` 里放一个 Markdown 文件，`name` 和 `description` 必填。

```markdown
---
name: code-finder
description: 查代码里某个配置或表定义在哪，只读不改
tools: Read, Grep, Glob
---

只回答派给你的问题。交回结论、文件路径、行号和原句。
找不到就直说找不到，不要猜。
```

文档说普通子智能体看不到你之前的对话，但自定义子智能体仍会加载项目的 CLAUDE.md，所以它的起点并非一张白纸。更多写法见[子代理设计](/wiki/claude-code-guide/09-subagent-design)。

## 什么时候别派？

互不依赖的读和查最适合并行。下一步要用上一步结果的活，并行不了；几个子智能体改同一批文件，多半要打架。上面那篇文章也说，多数编码任务里能真正并行的部分比研究任务少。

账也要算。Anthropic 在自己的数据里看到，智能体用的 token 通常约是聊天的 4 倍，多智能体系统约是聊天的 15 倍。比较对象是普通聊天，别理解成比单个智能体贵 15 倍。改一行配置这种事，主智能体自己读就好。

常见误区是以为派出去就省钱。主对话确实清爽了，子智能体读的每个字照样要花钱。另一个误区是只写一句“查一下退款”，然后怪它查偏了。

## 跑不通怎么查？

- 某条显示“没查成”：括号里只有异常类型。想看完整报错，在主程序里直接调 `subagent` 跑那一张派活单。
- 某条显示 `StopIteration`：派给它的目录是空的或写错了，替身取不到第一个文件。
- 每条都“证据对不上”：看返回的路径是不是相对根目录、行号是不是从 1 开始。

完整代码在 [examples/harness-engineering](https://github.com/JR-Academy-Omni/jr-wiki/tree/main/examples/harness-engineering)。

## 自己改改看

1. 把第三张派活单的 `find` 改成“已停用”。核对会通过，结论是那行注释，位置在第 1 行。它回答了“在不在用”吗？自己判断一下。
2. 把第三张的 `scope` 改成一个不存在的目录。前两条照常，第三条变成“没查成（StopIteration），需要重派”。
3. 让 `fake_model` 编证据时把 `file` 写成 `api/orders.py`、`line` 写成 302、`quote` 写成 `TIMEOUT_SECONDS`。那一行真有这句话，可它不在派给“查旧代码”的目录里，照样会被退回。

## 今天就能做的一件事

挑一个你常让智能体查的问题，写一张三行派活单：要回答什么、只看哪个目录、交回什么证据。发出去后，亲手打开它引用的那一行看一眼。

想把这几篇动手的接着练完，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F56-subagent-tutorial)记录进度，继续学免费的 AI 工程师内容。也可以先翻 [AI 工程师学习路线](/learn/ai-engineer)，或者回头看[智能体日志怎么分析](/wiki/harness-engineering/55-trace-analysis-tutorial)，给子智能体的轨迹也做个体检。

## 参考资料

- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)：怎么派活、什么任务值得用多智能体。
- [Create custom subagents](https://code.claude.com/docs/en/sub-agents)：Claude Code 子智能体的字段和加载内容。
- [Inside the Scaffold（arXiv）](https://arxiv.org/html/2609.00006)：多个开源和商用 harness 怎么做子智能体。

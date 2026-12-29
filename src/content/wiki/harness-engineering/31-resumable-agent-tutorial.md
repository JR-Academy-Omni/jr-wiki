---
title: "智能体断点续跑怎么写？崩溃恢复动手教程"
wiki: "harness-engineering"
order: 31
description: "用只追加的事件日志、先写临时文件再改名、恢复时先核对这三招，写一个中途崩溃后能接着干的任务脚本，附完整代码和两次运行输出。"
---

智能体跑了半小时，做到第三项时进程没了。重开之后它一脸茫然：从头再来吧。时间白花，已经做过的动作还可能做第二遍。

断点续跑靠的是一个朴素习惯：每做一步，先在磁盘上记一笔，重开时照着记录接着走。这篇写一个翻译四个页面的小任务，故意让它崩一次再接上。“翻译”这一步是本地替身函数，不联网、不花钱。

<!-- fig:31-resume -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-resume" id="hxf-resume-1" checked><label for="hxf-resume-1">刚开头</label><input type="radio" name="hxf-resume" id="hxf-resume-2"><label for="hxf-resume-2">写了一半</label><input type="radio" name="hxf-resume" id="hxf-resume-3"><label for="hxf-resume-3">差一笔记录</label><div class="hxf-p"><svg viewBox="0 0 360 226" role="img" aria-label="只记了开始就崩溃"><rect x="8" y="30" width="80" height="54" rx="12" class="mint" stroke-width="1.6"/><text x="48" y="61.68" font-size="13" text-anchor="middle" class="b">记“开始”</text><path d="M88 57L90 57" class="ln"/><path d="M96 57L88.0 62.0L88.0 52.0Z" class="hd"/><rect x="96" y="30" width="80" height="54" rx="12" class="dash" stroke-width="1.6"/><text x="136" y="61.68" font-size="13" text-anchor="middle" class="b">写临时文件</text><path d="M176 57L178 57" class="ln"/><path d="M184 57L176.0 62.0L176.0 52.0Z" class="hd"/><rect x="184" y="30" width="80" height="54" rx="12" class="dash" stroke-width="1.6"/><text x="224" y="61.68" font-size="13" text-anchor="middle" class="b">改名成品</text><path d="M264 57L266 57" class="ln"/><path d="M272 57L264.0 62.0L264.0 52.0Z" class="hd"/><rect x="272" y="30" width="80" height="54" rx="12" class="dash" stroke-width="1.6"/><text x="312" y="61.68" font-size="13" text-anchor="middle" class="b">记“完成”</text><path d="M92 12L92 104" class="ln"/><text x="92" y="120" font-size="13.5" text-anchor="middle" class="b">在这里崩了</text><rect x="14" y="138" width="332" height="76" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="163.4" font-size="15" text-anchor="middle" class="b">重做这一项</text><text x="180" y="181.4" font-size="13" text-anchor="middle" class="s">没有成品，直接重新做</text><text x="180" y="199.4" font-size="13" text-anchor="middle" class="s">本地写文件，重做没有副作用</text></svg><p class="n">日志里有开始，没有成品。重做就好。</p></div><div class="hxf-p"><svg viewBox="0 0 360 226" role="img" aria-label="临时文件写到一半崩溃"><rect x="8" y="30" width="80" height="54" rx="12" class="mint" stroke-width="1.6"/><text x="48" y="61.68" font-size="13" text-anchor="middle" class="b">记“开始”</text><path d="M88 57L90 57" class="ln"/><path d="M96 57L88.0 62.0L88.0 52.0Z" class="hd"/><rect x="96" y="30" width="80" height="54" rx="12" class="mint" stroke-width="1.6"/><text x="136" y="61.68" font-size="13" text-anchor="middle" class="b">写临时文件</text><path d="M176 57L178 57" class="ln"/><path d="M184 57L176.0 62.0L176.0 52.0Z" class="hd"/><rect x="184" y="30" width="80" height="54" rx="12" class="dash" stroke-width="1.6"/><text x="224" y="61.68" font-size="13" text-anchor="middle" class="b">改名成品</text><path d="M264 57L266 57" class="ln"/><path d="M272 57L264.0 62.0L264.0 52.0Z" class="hd"/><rect x="272" y="30" width="80" height="54" rx="12" class="dash" stroke-width="1.6"/><text x="312" y="61.68" font-size="13" text-anchor="middle" class="b">记“完成”</text><path d="M180 12L180 104" class="ln"/><text x="180" y="120" font-size="13.5" text-anchor="middle" class="b">在这里崩了</text><rect x="14" y="138" width="332" height="76" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="163.4" font-size="15" text-anchor="middle" class="b">重做这一项</text><text x="180" y="181.4" font-size="13" text-anchor="middle" class="s">临时文件不算数，会被覆盖</text><text x="180" y="199.4" font-size="13" text-anchor="middle" class="s">正式文件名还不存在</text></svg><p class="n">因为先写临时文件，别人不会误把半截文件当成品。</p></div><div class="hxf-p"><svg viewBox="0 0 360 226" role="img" aria-label="成品已经写好但没有记录完成"><rect x="8" y="30" width="80" height="54" rx="12" class="mint" stroke-width="1.6"/><text x="48" y="61.68" font-size="13" text-anchor="middle" class="b">记“开始”</text><path d="M88 57L90 57" class="ln"/><path d="M96 57L88.0 62.0L88.0 52.0Z" class="hd"/><rect x="96" y="30" width="80" height="54" rx="12" class="mint" stroke-width="1.6"/><text x="136" y="61.68" font-size="13" text-anchor="middle" class="b">写临时文件</text><path d="M176 57L178 57" class="ln"/><path d="M184 57L176.0 62.0L176.0 52.0Z" class="hd"/><rect x="184" y="30" width="80" height="54" rx="12" class="mint" stroke-width="1.6"/><text x="224" y="61.68" font-size="13" text-anchor="middle" class="b">改名成品</text><path d="M264 57L266 57" class="ln"/><path d="M272 57L264.0 62.0L264.0 52.0Z" class="hd"/><rect x="272" y="30" width="80" height="54" rx="12" class="dash" stroke-width="1.6"/><text x="312" y="61.68" font-size="13" text-anchor="middle" class="b">记“完成”</text><path d="M268 12L268 104" class="ln"/><text x="268" y="120" font-size="13.5" text-anchor="middle" class="b">在这里崩了</text><rect x="14" y="138" width="332" height="76" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="163.4" font-size="15" text-anchor="middle" class="b">核对后补记</text><text x="180" y="181.4" font-size="13" text-anchor="middle" class="s">成品在，内容对得上</text><text x="180" y="199.4" font-size="13" text-anchor="middle" class="s">不重复做</text></svg><p class="n">教程演示的就是这种。成品在，日志没写，核对后补一笔。</p></div></div><figcaption>一项工作分四步，崩在哪一步，恢复的做法就不同。</figcaption></figure>

图里一项工作分四步，崩在哪一步，恢复的做法就不同。下面的代码块按顺序拼成 `resumable_harness.py`，只用标准库。

它要解决的问题有两个：哪些做完了不用再做，做到一半的那件事该怎么处理。第一个好办，记下来就行。麻烦的是第二个，因为“做事”和“记账”是两个动作，中间随时可能断。

## 进度记在哪？

记在一个只追加的日志里，一行一个 JSON。进度只放在内存或对话上下文里，进程一死就没了。Anthropic 的 [Managed Agents 文章](https://www.anthropic.com/engineering/managed-agents)也把会话日志放在 harness 外面，harness 挂了换一个新的，取回事件接着跑。

```python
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
```

为什么每行都刷盘？`write` 之后数据可能还在缓冲区里。`flush` 把它交给操作系统，`os.fsync` 再要求系统写到存储设备上。少了这两句，你以为记下了的那一笔可能根本没落地。

为什么丢掉最后半行？崩溃可能正好发生在写一行的中间。半行解析不了，留着还会和下一条粘在一起。丢掉它等于当这件事没记过，后面靠核对补回来。

日志里只有两种事件：`start` 表示准备动手，`done` 表示确认做完。只记 `done` 行不行？对这个小任务勉强可以，但你会分不清一个成品是上次做到一半留下的，还是本来就在那里的。先记开头，恢复时才知道该去核对谁。

读日志时用集合收拢同类事件，重复记了 `start` 也不影响判断。日志只往后加、不回头改，出问题时还能按顺序看出它走过哪些步。

## 成品怎么写才不会只剩半截？

```python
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
```

直接往正式文件里写，崩在一半就留下一个看着像成品的残次品。先写临时文件，写完用 `os.replace` 一步换名，正式文件名要么不存在，要么是完整内容。

`handoff` 生成给下一班看的进度说明，内容全部来自日志。交接该写什么，见[智能体换班怎么交接](/wiki/harness-engineering/13-agent-handoff)。

## 恢复时怎么判断该不该重做？

```python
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
```

三种情况：记了完成就跳过；开了头、成品也在，核对后补记；其他一律重做。这里的核对很简单，只看内容是否以页面名开头。真实任务要换成更严的检查，比如跑测试、比对哈希。

## 崩一次再接上，长什么样？

第一次让它在“报名页”崩掉：

```bash
python3 resumable_harness.py job 报名页
```

```text
完成  首页
完成  课程页
崩溃  报名页（成品写好了，还没记完成）
```

这时日志最后一条是报名页的 `start`。第二次不带崩溃参数：

```bash
python3 resumable_harness.py job
```

```text
跳过  首页（日志里已完成）
跳过  课程页（日志里已完成）
补记  报名页（成品已在，核对通过）
完成  帮助页
已完成：首页、课程页、报名页、帮助页
剩下：无
下一步：全部完成
```

再想试半行的情况，往日志尾巴塞半条记录再运行，它会被裁掉：

```bash
printf '{"kind": "do' >> job/journal.jsonl
python3 resumable_harness.py job
```

对照输出看：首页和课程页有 `done`，直接跳过；报名页有 `start`、有成品、缺 `done`，走补记这条路；帮助页什么记录都没有，从头做。整个过程没有问模型“你上次做到哪了”，全看磁盘上的事实。

## 发邮件、扣款也能这么恢复吗？

不能照搬。“看成品在不在，没有就重做”只适合可以放心重做的本地写入，同一个文件覆盖两次没有坏处。邮件发出去了、钱扣了，本地看不出来，重做就是第二次。这类动作要带上对方接口支持的幂等键（同一个键的请求只生效一次），或者重做前先向对方查状态。查不清就停下来找人。

这个脚本还有一处边界。`os._exit` 模拟的是进程突然死掉；真断电的话，成品文件和改名没有刷盘，日志却刷了，两边可能对不上。

最后那次 `handoff` 看着多余，其实是补一个小洞：上次要是正好死在记完成之后、写进度说明之前，磁盘上的说明就是旧的，收尾时重新生成一遍才对得上。

几秒钟就能重跑完、又没有副作用的任务，不用做这些，直接重来。需要现成方案时可以看 LangGraph 的[持久化文档](https://docs.langchain.com/oss/python/langgraph/persistence)，它把图的状态存成检查点；文档也提醒，内存版存储在进程重启后会丢。整体思路见[长任务和断点恢复](/wiki/harness-engineering/12-long-running-agents)。

## 接真实模型和跑不通怎么办？

接真实模型只改 `translate`：收一个页面名，返回一段文字。注意现在的核对要求成品以页面名开头，真实译文未必满足，核对规则要一起改，否则会一直重做。调用超时和失败时让异常抛出去就行，重开会接着做。

跑不通时：提示下标越界，是忘了给目录名；全部显示跳过，是上次的 `job` 目录还在，换个名字；第一次运行的退出码是 1，这是故意崩的。

自己改一改：把崩溃点换成“帮助页”，先猜第二次运行会打印什么，再跑；给日志加一个时间字段。

常见的误区是靠对话历史当进度条。历史可能被压缩，可能随进程消失，模型回忆出来的“我做过了”也不等于文件真的在。另一个误区是恢复时一律相信日志的最后一行。日志说开始了，现实可能是做完了、做了一半或根本没做，先去看现实再决定。

## 今天就能做的一件事

拿你手上一个跑得久的脚本，列出它每一步的副作用，在旁边标“可重做”或“要先查”。标完你就知道恢复逻辑该写在哪。

做完想接着学，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F31-resumable-agent-tutorial)，进度会替你记着，免费的 AI 工程师内容随时续上。最后一篇动手是[比较两套 harness](/wiki/harness-engineering/32-harness-eval-tutorial)，也可以先看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Scaling Managed Agents](https://www.anthropic.com/engineering/managed-agents)：为什么把会话日志和 harness 分开。
- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：跨会话靠进度文件和 git 历史接力。
- [LangGraph Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)：框架里的检查点和存储怎么分工。

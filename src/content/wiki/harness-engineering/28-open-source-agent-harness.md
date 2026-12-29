---
title: "开源 Agent Harness 拆解：从 100 行到完整产品"
wiki: "harness-engineering"
order: 28
description: "拆解 mini-swe-agent、Pi、Deep Agents、OpenHands 四个开源项目各想证明什么、循环和工具长什么样、先读哪里，并给一条周末读源码路线。"
---

看了一堆讲智能体的文章，还是不知道代码到底长什么样。直接打开一个大仓库吧，几十个目录扑面而来，十分钟后你关掉了页面。

办法是按体量从小到大读。开源 harness（模型外面那一整层代码）刚好能排成一串台阶：[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) 看最小骨架，[Pi](https://github.com/badlogic/pi-mono) 看扩展设计，[Deep Agents](https://github.com/langchain-ai/deepagents) 看开箱即用的配置，[OpenHands](https://arxiv.org/abs/2511.03690) 看上生产要补什么。

<!-- fig:28-oss -->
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
</style><svg viewBox="0 0 360 330" role="img" aria-label="从小到大四种开源 harness：mini-swe-agent、Pi、Deep Agents、OpenHands"><rect x="73" y="8" width="214" height="68" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="28.9" font-size="15" text-anchor="middle" class="b">mini-swe-agent</text><text x="180" y="47.4" font-size="13.5" text-anchor="middle" class="s">一个循环加一个命令行工具</text><text x="180" y="65.9" font-size="13.5" text-anchor="middle" class="s">想看清最小能有多小</text><path d="M180 76L180 82" class="ln"/><path d="M180 88L175.0 80.0L185.0 80.0Z" class="hd"/><rect x="53" y="88" width="254" height="68" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="108.9" font-size="15" text-anchor="middle" class="b">Pi</text><text x="180" y="127.4" font-size="13.5" text-anchor="middle" class="s">小核心，其余都做成扩展</text><text x="180" y="145.9" font-size="13.5" text-anchor="middle" class="s">想看扩展怎么设计</text><path d="M180 156L180 162" class="ln"/><path d="M180 168L175.0 160.0L185.0 160.0Z" class="hd"/><rect x="33" y="168" width="294" height="68" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="188.9" font-size="15" text-anchor="middle" class="b">Deep Agents</text><text x="180" y="207.4" font-size="13.5" text-anchor="middle" class="s">文件、子智能体、压缩都配好</text><text x="180" y="225.9" font-size="13.5" text-anchor="middle" class="s">想拿现成的改</text><path d="M180 236L180 242" class="ln"/><path d="M180 248L175.0 240.0L185.0 240.0Z" class="hd"/><rect x="13" y="248" width="334" height="68" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="268.9" font-size="15" text-anchor="middle" class="b">OpenHands</text><text x="180" y="287.4" font-size="13.5" text-anchor="middle" class="s">事件日志、沙箱、服务端</text><text x="180" y="305.9" font-size="13.5" text-anchor="middle" class="s">想看上生产要补什么</text></svg><figcaption>从上往下读，每往下一层，就多回答一个上一层没管的问题。</figcaption></figure>

图从上往下，每一层多回答一个上层没管的问题。

## 读之前要知道的一件事

有一篇[论文逐个读了 11 个编码智能体的源码](https://arxiv.org/html/2609.00006)，版本固定在 2026 年 7 月。它发现这些运行时都没有引入 LangChain 这类通用智能体框架，检索代码也没用向量嵌入，靠的是手写的异步循环和 ripgrep 之类的确定性搜索。

看这个结论要带两个限定。第一，这 11 个里的 Claude Code 并不开源，论文读的是流传的源码快照，和现在发布的版本可能不一样。第二，它只说这批样本，下面的 Deep Agents 就建在 LangGraph 上。

## mini-swe-agent：最小能有多小？

它想回答的问题很直接：智能体简单一百倍，还能不能干活。[项目说明](https://github.com/SWE-agent/mini-swe-agent)里，智能体类大约 100 行 Python，工具只有 bash，每个动作用 `subprocess.run` 单独执行。想放进沙箱，把执行那一步换成 `docker exec` 就行。

它自报在 SWE-bench Verified 上超过 74%。这是作者自己的数字，换模型和配置会变，别拿去和别家直接比。

先读 [agents/default.py](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/agents/default.py)。`run` 里一个 `while True`，`step` 就是问模型、执行动作、把结果追加进消息。停止条件写得很清楚：步数、花费、时长、连续格式错误。默认配置里花费上限是 3 美元，步数上限为 0，也就是不限。

有个细节：项目说明强调历史是一条直线往后加，而当前源码里已经多了上下文管理配置，注释写着默认会压缩。读开源项目就是这样，以代码为准。

工具只有一个，好处和代价都很明显。模型会用 shell，你就不用给每件事单独写工具；反过来，想限制它只能做某几件事，靠工具清单是限不住的，得靠运行环境。工具接口该细做到什么程度，可以对照[工具设计](/wiki/harness-engineering/07-agent-tool-design)。

适合第一次读源码的人，也适合想要一个干净基线做实验的人。

## Pi：核心要多小，扩展怎么接？

[Pi 的自我介绍](https://github.com/badlogic/pi-mono)是一个极简、可扩展的 harness。子智能体和计划模式它故意不内置，要的话自己做扩展，或装别人打好的包。能力靠扩展、技能、提示词模板和主题来加，代码是 TypeScript，MIT 许可。

前面那篇论文说它的循环核心大约 790 行，没有回合上限，没有打转检测，没有花费熔断，模型不再调工具才停，而且这些缺席是写明的设计取舍。它默认并行执行工具调用，同一个文件的编辑会排队。还有一条值得抄：模型回复因为长度被截断时，里面的工具调用一律不执行，免得拿着半截参数去改文件。

先读仓库里的 `docs/extensions.md` 和 `AGENTS.md`，再进 `packages/` 找循环。适合想改出一套自己工作流的人。反过来，你要放着它无人值守地跑，记得自己补上限。

## Deep Agents：现成的能不能直接改？

它走另一头：默认配置给足，跑起来就能用。[README](https://github.com/langchain-ai/deepagents) 列了子智能体、文件系统、上下文管理、shell、持久记忆、人工审批和技能，每一块都能替换，底层是 LangGraph。任务清单这项要留意，[当前文档](https://docs.langchain.com/oss/python/deepagents/overview)写的是从 v0.7 起需要自己开启。

最小用法长这样，取自 README 的快速上手：

```python
from deepagents import create_deep_agent

agent = create_deep_agent(
    model="openai:gpt-6-astra",
    system_prompt="You are a research assistant.",
)
```

这段我们没有在本地跑过。要运行还得装包、配模型账号。

读源码从 `libs/deepagents` 目录开始，对照文档看每个能力是怎样当中间件装上去的。安全上它自己说得很直：信任模型，工具能做什么它就能做什么，边界要你在工具和沙箱那层设。适合要做研究、长任务类应用，又不想从零搭的人。

## OpenHands：上生产还缺什么？

[OpenHands 的 SDK 论文](https://arxiv.org/abs/2511.03690)讲的是一次整体重写：默认几行代码就能起一个智能体，需要时加自定义工具和记忆；本地和远程执行可以平移，带 REST、WebSocket 服务、沙箱执行和安全分析。

按那篇 11 系统论文的描述，它的会话是事件日志：每件事追加写进去，模型看到的历史是从日志算出来的视图，所以能回放、能分叉。它还有打转检测器，默认开着。

读的时候在 software-agent-sdk 仓库里搜 `EventLog`、`Agent.step`、`StuckDetector` 这几个名字。适合要做多人使用的服务端产品的人。只想写个本地小脚本，它就太重了。想先上手用，看 [OpenHands 入门](/wiki/openhands-guide/01-what-is-openhands)。

## Codex CLI 和 Gemini CLI 呢？

Codex CLI 的源码公开在 `github.com/openai/codex`，Rust 写的，适合想看系统级沙箱怎么落地的人。[Gemini CLI](https://github.com/google-gemini/gemini-cli) 是 TypeScript，论文提到它用哈希比对加模型自查两层来发现打转；读它之前看一眼项目页的现状说明，服务对象已经收窄到企业版等用户。

## 四个项目放一起看什么？

别比功能数量，盯住同一个问题看各家怎么答。拿“工具结果太长”来说：mini 的最小做法之外，你可以看它怎么压缩历史；Deep Agents 写明会把工具输出卸载到磁盘。拿“原地打转”来说：mini 靠步数和花费这类硬上限，OpenHands 有专门的检测器，Pi 干脆不做，留给你自己决定。

这样读有个好处：你会发现很多设计没有标准答案，只有取舍。自己做的时候，按你的场景挑。

## 周末读源码怎么安排？

```bash
git clone https://github.com/SWE-agent/mini-swe-agent
git clone https://github.com/earendil-works/pi
git clone https://github.com/langchain-ai/deepagents
```

读别人的代码先别急着跑，要跑就放进容器，别带着真实密钥。

| 时间 | 读什么 | 要答出的问题 |
| --- | --- | --- |
| 周六上午 | mini 的 `default.py` | 什么时候停？ |
| 周六下午 | Pi 的扩展文档和循环 | 扩展插在哪？ |
| 周日上午 | Deep Agents | 长输出放哪？ |
| 周日下午 | OpenHands | 崩了怎么恢复？ |

每个项目记同一张卡：

```text
项目：
停止条件：
工具有哪些：
工具报错怎么处理：
历史太长怎么办：
危险动作谁来拦：
我想抄走的一处：
```

七个问题背后的零件划分，见[七个子系统](/wiki/harness-engineering/03-agent-harness-components)。读完想自己写一个，接着做[120 行最小 harness](/wiki/harness-engineering/29-build-minimal-harness)。

## 常见误区

**代码越多越强。** 那篇论文观察到，循环写得多复杂和基准分数高低对不上号；生产系统的大部分代码在管安全、体验和扩展。

**基准分数能直接排座次。** 论文干脆把自报分数从对比表里拿掉了，原因是模型和配置各不相同。

**照抄一个就行。** 先想清你要解决什么。只是日常写代码，用现成工具更省事，不必维护一套自己的。

## 今天就能做的一件事

打开 mini-swe-agent 的 `default.py`，只找一件事：有哪几种情况会让它停下。抄到卡片上，再对照你自己的智能体，缺哪条补哪条。

读源码容易半途放下。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F28-open-source-agent-harness)后能把进度存住，下个周末接着来，也能继续学免费的 AI 工程师内容。想知道这些知识在整条路上的位置，看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)：最适合第一个读的仓库。
- [Pi](https://github.com/badlogic/pi-mono)：小核心加扩展的设计。
- [Deep Agents](https://github.com/langchain-ai/deepagents)：能力配齐的可改底座。
- [OpenHands SDK 论文](https://arxiv.org/abs/2511.03690)：服务端、沙箱和事件日志怎么配合。
- [编码智能体源码研究](https://arxiv.org/html/2609.00006)：11 个系统横向对照，当地图用。

---
title: "Claude Agent SDK、OpenAI Agents SDK、LangGraph 怎么选"
wiki: "harness-engineering"
order: 47
description: "讲清三个工具包各给你什么、哪些仍要自己补，按场景给选法，附官方文档的最小写法，也说明什么时候直接调模型接口就够了。"
---

想做一个智能体，打开搜索就是三个名字轮番出现，每篇对比文章都说得头头是道。看完更晕了：到底装哪个？

先看你最不想自己写的是哪一块。想直接拿到一套能读写文件、跑命令的智能体，看 Claude Agent SDK（软件开发工具包）。想用几个简单零件拼自己的多智能体应用，看 OpenAI Agents SDK。想精确控制每一步走向，还要能停下、存盘、接着跑，看 LangGraph。流程很短的话，直接调模型接口就行。

## 三个东西分别给你什么？

以下按截至 2026 年 12 月的官方文档来讲。

<!-- fig:47-sdk -->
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
</style><svg viewBox="0 0 360 392" role="img" aria-label="三个工具包各给什么：Claude Agent SDK 给现成工具，OpenAI Agents SDK 给零件，LangGraph 给流程图和存盘；权限、验收、评测题都要自己定"><rect x="14" y="8" width="332" height="82" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="36.26" font-size="16" text-anchor="middle" class="b">Claude Agent SDK</text><text x="180" y="54.76" font-size="13.5" text-anchor="middle" class="s">一套现成的：读写文件、跑命令、</text><text x="180" y="73.26" font-size="13.5" text-anchor="middle" class="s">循环、权限开关、钩子、子智能体</text><rect x="14" y="102" width="332" height="82" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="130.26" font-size="16" text-anchor="middle" class="b">OpenAI Agents SDK</text><text x="180" y="148.76" font-size="13.5" text-anchor="middle" class="s">几个小零件：智能体、交接、护栏、</text><text x="180" y="167.26" font-size="13.5" text-anchor="middle" class="s">会话、追踪，自己拼</text><rect x="14" y="196" width="332" height="82" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="224.26" font-size="16" text-anchor="middle" class="b">LangGraph</text><text x="180" y="242.76" font-size="13.5" text-anchor="middle" class="s">一张流程图：每一步怎么走你来画，</text><text x="180" y="261.26" font-size="13.5" text-anchor="middle" class="s">能存盘、暂停、接着跑</text><rect x="6" y="298" width="348" height="86" rx="12" class="dash" stroke-width="1.6"/><text x="180" y="327.72" font-size="14.5" text-anchor="middle" class="b">不管选哪个，这三样都要你自己定</text><text x="180" y="346.22" font-size="13.5" text-anchor="middle" class="s">权限规则：什么能做，什么先问</text><text x="180" y="364.72" font-size="13.5" text-anchor="middle" class="s">验收标准，还有一批评测题</text></svg><figcaption>工具包省的是搭架子的时间。最下面那一格，没有哪家能替你写。</figcaption></figure>

[Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) 把 Claude Code 那套工具、智能体循环和上下文管理做成了库，支持 Python 和 TypeScript。自带读写编辑文件、跑命令、搜网页这些工具，还有钩子、子智能体、MCP（接外部工具的协议）、权限和会话。好比买了一套装修好的房子，你主要决定哪些门上锁。

[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) 给的零件很少：智能体（带指令和工具的模型）、交接（handoff，把任务转给另一个智能体，也可以把智能体当工具调用）、护栏（guardrail，检查输入和输出）。循环由运行器 `Runner` 来跑，另有会话、人工介入、追踪和沙箱智能体。默认用 OpenAI 的 Responses API，文档里也说明了怎么接其他厂商的模型。

[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) 偏底层。你把流程定义成一张图：节点是步骤，边决定下一步去哪，共享状态在中间传。固定步骤和模型决定的步骤可以混在一张图里。它负责保存检查点、失败或暂停后恢复、人工介入和流式输出，提示词和智能体架构它不替你定。

## “框架、运行时、harness”这些词怎么对上号？

LangChain 创始人 Harrison Chase 有一篇[区分这三个词的文章](https://www.langchain.com/blog/agent-frameworks-runtimes-and-harnesses-oh-my)。大意是：框架给抽象写法，运行时管长时间运行需要的基础设施，harness（模型外面那一整层）则连默认提示词、工具处理、规划、文件系统都带上了。

按他的分法，OpenAI Agents SDK 归在框架，LangGraph 是运行时，Claude Agent SDK 是朝通用 harness 走的一步。他自己也承认边界很模糊。分类只帮你理解层次，选型时别太当真。

如果你喜欢 LangGraph 的底座，又想要现成的 harness，LangChain 还有 [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)，在上面加了规划、虚拟文件系统、子智能体和长期记忆。更多同类项目见[开源 harness 拆解](/wiki/harness-engineering/28-open-source-agent-harness)。

## 最小写法长什么样？

下面三段取自或删减自官方文档，我们没有运行过。版本会变，照抄前对一下最新文档。

Claude Agent SDK，发一个任务，拿最后结果：

```python
import asyncio
from claude_agent_sdk import query, ResultMessage


async def main():
    async for message in query(prompt="Summarize this project"):
        if isinstance(message, ResultMessage):
            if message.subtype == "success":
                print(message.result)


asyncio.run(main())
```

正式用的时候要加上限。`max_turns` 限轮数，`max_budget_usd` 限估算花费，[默认都不限](https://code.claude.com/docs/en/agent-sdk/agent-loop)。

OpenAI Agents SDK，先 `pip install openai-agents`，再设好环境变量 `OPENAI_API_KEY`：

```python
from agents import Agent, Runner

agent = Agent(name="Assistant", instructions="You are a helpful assistant")
result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
print(result.final_output)
```

轮数超过 `max_turns` 时，运行器[默认抛出异常](https://openai.github.io/openai-agents-python/running_agents/)，记得接住。

LangGraph，先 `pip install -U langgraph`。这段用假模型节点，只演示图的形状：

```python
from langgraph.graph import StateGraph, MessagesState, START, END

def mock_llm(state: MessagesState):
    return {"messages": [{"role": "ai", "content": "hello world"}]}

graph = StateGraph(MessagesState)
graph.add_node(mock_llm)
graph.add_edge(START, "mock_llm")
graph.add_edge("mock_llm", END)
graph = graph.compile()

graph.invoke({"messages": [{"role": "user", "content": "hi!"}]})
```

用 API key 接真实模型，一般按用量收费。Claude 这边还有一条：除非事先获批，Anthropic 不允许第三方产品提供 claude.ai 账号登录或订阅额度，要用 API key。

## 按场景怎么选？

| 你的情况 | 可以先看 | 理由 |
|---|---|---|
| 改代码、跑命令 | Claude Agent SDK | 工具现成 |
| 客服分流、多角色协作 | OpenAI Agents SDK | 有交接和护栏 |
| 审批流、要断点续跑 | LangGraph | 状态可保存恢复 |

这张表只是起点。你团队已经在用哪家模型、用什么语言、线上怎么部署，往往比功能清单更能决定结果。三家都能做人工审批，别因为表里某一格就把其他的排除掉。

真拿不准，就挑两个候选，用同一个小任务各写一个半天版本。重点看三处：出错时你能不能看懂它走了哪几步，想拦一个动作要改多少代码，停掉再启动能不能接着干。这三处比首页的功能列表诚实。

## 同一件事，三种写起来差在哪？

拿“处理一张退款工单”来说。要读订单、查规定、超过一定金额找人批、最后调退款接口。下面是按各家能力推出来的做法。

用 Claude Agent SDK，你把查订单和退款做成 MCP 工具接进去，再用权限设置和钩子拦住退款动作。智能体自己决定先查什么。要小心的是它还自带跑命令、改文件的工具，客服场景用不上，得明确禁掉。注意 `allowed_tools` 的意思是列出的工具免确认，没列的仍然存在；要彻底挡住，用 `disallowed_tools`。

用 OpenAI Agents SDK，可以让一个分流智能体判断工单类型，交接给退款智能体。查订单是一个普通 Python 函数，挂成工具。护栏负责挡明显不该进来的输入，金额审批走它的人工介入机制。

用 LangGraph，你先画出来：读单、判断、审批、执行，四个节点。超额的那条边通向审批节点，在那里暂停存盘，主管点了同意再继续。模型只在“判断”这类节点里发挥，路线由你定。好处是走向看得见，代价是每个分支都要你写。

流程越固定、出错代价越高，越值得把路线写死；步骤事先猜不到时，才把决定权多交给模型。这个取舍在[工作流还是智能体](/wiki/harness-engineering/43-workflow-vs-agent)里讲得更细。

## 选完还要自己补什么？

图最下面那一行最容易被忘掉。装好 SDK，只是有了发动机，下面三样要你自己定：

1. **权限规则**。哪些动作自动放行，哪些要问人，哪些永远不许。工具包提供开关，往哪边拨看你的业务。可以参考[沙箱和权限怎么设](/wiki/harness-engineering/15-sandbox-permissions)。
2. **验收**。什么叫做完：测试通过、订单状态正确，还是有人点了确认。模型停下来不等于任务完成，见[智能体说做完了能信吗](/wiki/harness-engineering/19-self-verification-evaluator)。
3. **评测题**。一批来自真实失败的任务。换模型、改提示词、换 SDK 之后跑一遍，才知道变好还是变坏。写法见[怎么评测 harness](/wiki/harness-engineering/21-harness-evals)。

## 什么时候什么都不用装？

一次分类、一次摘要、固定两三步的流程，直接调模型接口。OpenAI 的文档也这么建议：想自己掌握循环、工具分发和状态，或者流程很短、主要就是拿模型回复时，直接用 Responses API。Anthropic 同样提供 Client SDK，工具循环由你写，或交给它的测试版工具运行器。

自己写一遍循环其实很值，几十行就能看清工具调用是怎么来回的。可以跟着[从零写一个最小 harness](/wiki/harness-engineering/29-build-minimal-harness) 走一遍，以后用哪个 SDK 都不会觉得是黑盒。

## 常见误区

- **挑最全的总没错**。功能越多，你要理解和关掉的默认行为也越多。
- **用了护栏就安全了**。护栏检查输入输出，沙箱和权限还得另外设。
- **用了 LangGraph 就能断点续跑**。要配好持久化，还要保证重跑的步骤不会重复发邮件、重复扣款。
- **一次选型管终身**。把业务工具写成普通函数，和 SDK 分开放，以后要换会轻松很多。

## 今天就能做的一件事

拿一张纸写三行：这个智能体绝对不许做什么、怎样算做完、拿哪五个真实任务来考它。写完再挑 SDK，你会发现好几个纠结点自己消失了。

接着想系统学的话，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F47-agent-sdk-comparison)后可以保存进度，继续看免费的 AI 工程师学习内容。想先看全貌，[AI 工程师学习路线](/learn/ai-engineer)也在那里。

## 参考资料

- [Claude Agent SDK 概览](https://code.claude.com/docs/en/agent-sdk/overview)：看它自带哪些能力，和其他 Claude 工具怎么分工。
- [Claude Agent SDK 的智能体循环](https://code.claude.com/docs/en/agent-sdk/agent-loop)：查轮数、花费上限和结束状态。
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)：认识几个基本零件和上手写法。
- [LangGraph 概览](https://docs.langchain.com/oss/python/langgraph/overview)：了解图、状态和恢复。
- [框架、运行时和 harness 的区别](https://www.langchain.com/blog/agent-frameworks-runtimes-and-harnesses-oh-my)：理清这几个常混的词。

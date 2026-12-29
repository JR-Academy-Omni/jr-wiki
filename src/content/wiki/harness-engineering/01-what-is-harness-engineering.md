---
title: "Harness Engineering 是什么？智能体外围工程入门与学习路线"
wiki: "harness-engineering"
order: 1
description: "一句话讲清 harness engineering，理一遍这个叫法怎么来的、各家定义差在哪，再按四种读者给出全部 56 篇的阅读路线。"
---

同一个模型，在别人手里能把一个功能从头做完，到你这儿改两行就跑偏。你换了几版提示词，时好时坏，心里没底。差距常常在模型外面那一层。

一句话说：harness engineering 就是设计和改进模型外面那一整层（harness），让智能体看得到该看的、动得了该动的、停得下来，做错了能被发现。好比模型是一匹很有劲的马，harness 是缰绳、车架和路标。马再好，没这些也拉不了货。

<!-- fig:01-map -->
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
</style><svg viewBox="0 0 360 330" role="img" aria-label="模型在中间，harness 是外面一圈：循环、工具、上下文、权限、检查、日志，把模型和真实世界接起来"><rect x="8" y="8" width="344" height="234" rx="20" class="sky" stroke-width="1.6"/><text x="180" y="32" font-size="15" text-anchor="middle" class="b">Harness：模型以外的一整层</text><rect x="118" y="98" width="124" height="62" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="125.51" font-size="16" text-anchor="middle" class="b">模型</text><text x="180" y="144.01" font-size="13.5" text-anchor="middle" class="s">想下一步做什么</text><rect x="20" y="48" width="104" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="72" y="65.79" font-size="14" text-anchor="middle" class="b">循环</text><text x="72" y="84.29" font-size="13.5" text-anchor="middle" class="s">什么时候停</text><rect x="128" y="48" width="104" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="65.79" font-size="14" text-anchor="middle" class="b">上下文</text><text x="180" y="84.29" font-size="13.5" text-anchor="middle" class="s">给它看什么</text><rect x="236" y="48" width="104" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="288" y="65.79" font-size="14" text-anchor="middle" class="b">工具</text><text x="288" y="84.29" font-size="13.5" text-anchor="middle" class="s">它能动什么</text><rect x="20" y="184" width="104" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="72" y="201.79" font-size="14" text-anchor="middle" class="b">权限</text><text x="72" y="220.29" font-size="13.5" text-anchor="middle" class="s">哪些要先问</text><rect x="128" y="184" width="104" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="201.79" font-size="14" text-anchor="middle" class="b">检查</text><text x="180" y="220.29" font-size="13.5" text-anchor="middle" class="s">做对了没有</text><rect x="236" y="184" width="104" height="44" rx="12" class="plain" stroke-width="1.6"/><text x="288" y="201.79" font-size="14" text-anchor="middle" class="b">轨迹</text><text x="288" y="220.29" font-size="13.5" text-anchor="middle" class="s">发生过什么</text><path d="M180 242L180 266" class="ln"/><path d="M180 272L175.0 264.0L185.0 264.0Z" class="hd"/><path d="M150 272L150 248" class="ln"/><path d="M150 242L155.0 250.0L145.0 250.0Z" class="hd"/><rect x="8" y="272" width="344" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="291.79" font-size="14" text-anchor="middle" class="b">真实世界</text><text x="180" y="310.29" font-size="13.5" text-anchor="middle" class="s">代码库、命令行、浏览器、数据库、同事</text></svg><figcaption>模型负责想，外面这一圈负责让它看得到、动得了、停得下、查得出。这一圈就是 harness。</figcaption></figure>

图中间是模型，它只管想下一步做什么。外面一圈是循环、工具、上下文、权限、检查和轨迹（运行记录），再往下接着代码库、命令行、浏览器这些真实世界的东西。

## 这个叫法是怎么来的

先分两个词。agent harness 指那一层东西，harness engineering 指打磨它的这门手艺。

2025 年 10 月 25 日，LangChain 的 Harrison Chase 写了一篇[区分框架、运行时和 harness 的文章](https://www.langchain.com/blog/agent-frameworks-runtimes-and-harnesses-oh-my)。他说自己刚开始看到“agent harness”这个说法用得多起来，并且注明不是他发明的，三个词都还没有很清楚的定义。Anthropic 在讲[长任务智能体](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)的工程文章里，也把自家的 Claude Agent SDK 称作一种通用 agent harness。

到了 2026 年 2 月 5 日，Mitchell Hashimoto 在[记录自己用 AI 经历的文章](https://mitchellh.com/writing/my-ai-adoption-journey)里写道，他不确定业内有没有公认的叫法，自己渐渐把这件事称为“harness engineering”：每当发现智能体犯错，就花时间做出办法，让它别再犯。

六天后，2 月 11 日，OpenAI 发布了标题就叫 [Harness engineering](https://openai.com/index/harness-engineering/) 的文章，讲他们一个团队怎样让 Codex 写完一个内部产品的全部代码。一篇研究十一套编码智能体源码的[论文](https://arxiv.org/html/2609.00006)梳理说，这个词在 2026 年 2 月进入流通，先是 Hashimoto 顺带一提，随后由 LangChain 的 Trivedy 给出定义和展开。

## 各家说的是同一件事吗

大方向一致，边界画得不一样。到现在没有统一标准。

| 谁 | 重点 | 范围 |
|---|---|---|
| LangChain | 模型以外都算 | 很宽 |
| Hashimoto | 犯一次错就补一道机制 | 偏做法 |
| Böckeler | 编码工具用户能搭的外层 | 收窄 |
| OpenAI | 环境、意图、反馈回路 | 偏团队工作方式 |

LangChain 的 [Trivedy 写得最干脆](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)：模型本身以外的每一段代码、配置和执行逻辑都算 harness，系统提示词、工具、沙箱、编排、钩子全在内。

Birgitta Böckeler 在 [Martin Fowler 网站的文章](https://martinfowler.com/articles/harness-engineering.html)里认为这个定义太宽，值得按场景收窄。用编码智能体时，产品已经内置了一部分 harness，她关心的是你作为用户在外面再搭的那层：事前引导它的规则，事后检查它的传感器。

OpenAI 那篇则说，工程师的主要工作从写代码变成了设计环境、讲清意图、搭反馈回路。Claude Code 的官方文档也用 [agentic harness](https://code.claude.com/docs/en/how-claude-code-works) 称呼模型外面那层：提供工具，管理模型看到的上下文。

所以跟人讨论时，先问一句“你说的 harness 包到哪”，能省掉不少鸡同鸭讲。

## 为什么值得学

模型输出的是文字。跨对话记住状态、执行代码、装依赖，这些都得靠外面的程序。做得好不好，直接决定你敢不敢把活交给它。

拿一个折扣算错的小毛病来说。只靠嘴上叮嘱，你会反复打“记得跑测试”。加上 harness 的思路，就改成：测试没过，它结束不了；测试文件它改不动。叮嘱会被忘掉，机制每次都执行。

起步可以很小。上面那篇论文提到，Mini-SWE-Agent 大约 100 行就覆盖了它归纳的七个子系统，其中有的子系统做法是“刻意不做”。

## 哪些情况先不用学

- 只在聊天框里问问题、改改文案，用不上。
- 还没用任何智能体做过一件完整的事，先用起来，碰到问题再回来。
- 写一次性脚本、全程盯着屏幕，一页项目说明就够。
- 想研究怎么训练模型，这是另一条路。

常见误区也有三个。以为它是某个框架的名字；以为规则写得越多越好；以为模型变强就不需要了。模型进步会让一些旧机制过时，该删就删，但权限、项目约定和验收标准跟着你的业务走，总得有人负责。

## 全部 56 篇怎么读

先花半分钟对号入座：

```text
我每天用 Claude Code、Codex 这类工具干活     → 路线一
我在用代码自己写智能体                       → 路线二
我要为线上跑着的智能体负责                   → 路线三
我想找这方向的工作                           → 路线四
```

### 路线一：只用编码工具的人

- [给现有项目搭 harness](/wiki/harness-engineering/36-harness-checklist)：按天、周、月排好先做什么。
- [AGENTS.md 和 CLAUDE.md](/wiki/harness-engineering/06-agents-md-claude-md)：项目说明写哪些、删哪些。
- [让智能体自己发现错误](/wiki/harness-engineering/18-feedback-loops-tests)：把测试和检查接到它手上。
- [钩子怎么用](/wiki/harness-engineering/17-agent-hooks)：让关键检查每次都执行。
- [把重复流程做成技能](/wiki/harness-engineering/09-agent-skills)：发布检查这类步骤不用每次重讲。
- [MCP 接多了怎么办](/wiki/harness-engineering/08-mcp-tool-overload)：工具太多会占上下文，学会做减法。
- [换班交接](/wiki/harness-engineering/13-agent-handoff)：新开会话前把进度写清楚。
- [常见失败模式](/wiki/harness-engineering/25-agent-failure-modes)：翻车时按症状查原因。
- [让代码库好干活](/wiki/harness-engineering/20-agent-friendly-codebase)：一条命令能装能测，边界交给工具。
- [Claude Code 和 Codex 对比](/wiki/harness-engineering/27-claude-code-vs-codex-harness)：两家在说明、权限、钩子上做法有何不同。
- [Claude Code 从零配置](/wiki/harness-engineering/37-claude-code-setup)：五步配好，每步都有验证办法。
- [Codex 从零配置](/wiki/harness-engineering/38-codex-setup)：说明、沙箱、规则、钩子，还有项目信任。
- [Cursor 规则和钩子](/wiki/harness-engineering/39-cursor-rules-hooks)：四种规则各在什么时候进上下文。
- [多个智能体并行改代码](/wiki/harness-engineering/41-git-worktree-agents)：用 git worktree 分开目录，再逐个合并。
- [AI 代码审查](/wiki/harness-engineering/42-ai-code-review-agent)：怎么少误报，只留值得看的。
- [规格驱动开发](/wiki/harness-engineering/50-spec-driven-development)：先写清要什么、怎么算对，再动手。

### 路线二：自己写智能体的人

- [提示词、上下文、框架和 harness 的区别](/wiki/harness-engineering/02-harness-vs-prompt-context-engineering)：遇到问题该改哪一层。
- [七个子系统](/wiki/harness-engineering/03-agent-harness-components)：先看整张零件图。
- [智能体循环](/wiki/harness-engineering/04-agent-loop)：一轮发生什么，什么时候停。
- [工具设计](/wiki/harness-engineering/07-agent-tool-design)：名字、参数和报错怎么写模型才用得对。
- [上下文管理](/wiki/harness-engineering/05-context-management-compaction)：装不下时清什么、压什么、存什么。
- [规划和任务清单](/wiki/harness-engineering/10-agent-planning-todo)：长活怎么拆，不忘目标。
- [子智能体](/wiki/harness-engineering/11-subagents)：什么时候分出去干，代价是多少。
- [记忆](/wiki/harness-engineering/14-agent-memory)：跨会话记什么，怎么过期。
- [最小 harness 动手](/wiki/harness-engineering/29-build-minimal-harness)：约 120 行 Python 跑起一个循环。
- [权限和收工检查动手](/wiki/harness-engineering/30-harness-permissions-hooks-tutorial)：拦危险操作，测试没过不放行。
- [断点续跑动手](/wiki/harness-engineering/31-resumable-agent-tutorial)：进程崩了接着干。
- [开源 harness 拆解](/wiki/harness-engineering/28-open-source-agent-harness)：读别人的源码，从小的读起。
- [工作流还是智能体](/wiki/harness-engineering/43-workflow-vs-agent)：步骤写得出来，就先用固定流程。
- [系统提示词怎么写](/wiki/harness-engineering/44-agent-system-prompt)：五块结构和一份模板。
- [结构化输出和校验](/wiki/harness-engineering/45-structured-output)：格式对了，内容还得再查一道。
- [怎么找代码](/wiki/harness-engineering/46-code-search-grep-vs-vector)：搜文字、按意思搜、顺着代码走。
- [三个 SDK 怎么选](/wiki/harness-engineering/47-agent-sdk-comparison)：各给什么，哪些还要自己补。
- [浏览器智能体](/wiki/harness-engineering/49-browser-agent)：看页面、点按钮，再确认真的成了。
- [接口重试和幂等动手](/wiki/harness-engineering/52-agent-retry-idempotency)：没回音时怎么不把钱退两次。
- [上下文压缩动手](/wiki/harness-engineering/53-context-compaction-tutorial)：清旧输出、写摘要，要紧的话不丢。
- [MCP 服务器动手](/wiki/harness-engineering/54-mcp-server-tutorial)：不装 SDK，看懂每条消息。
- [子智能体动手](/wiki/harness-engineering/56-subagent-tutorial)：并行派活，核对证据再收结论。

### 路线三：负责上线的人

- [沙箱和权限](/wiki/harness-engineering/15-sandbox-permissions)：它能碰什么、什么要先问。
- [防提示词注入](/wiki/harness-engineering/26-prompt-injection-agent-security)：外部内容藏指令时怎么限制损失。
- [人工确认](/wiki/harness-engineering/16-human-in-the-loop)：哪一步必须有人点头。
- [长任务和恢复](/wiki/harness-engineering/12-long-running-agents)：跑几个小时，中断了不重来。
- [“做完了”能信吗](/wiki/harness-engineering/19-self-verification-evaluator)：验收清单和评审智能体。
- [评测 harness](/wiki/harness-engineering/21-harness-evals)：改动到底有没有用，用任务集说话。
- [两套 harness 对比动手](/wiki/harness-engineering/32-harness-eval-tutorial)：从写脚本到读结果走一遍。
- [轨迹和可观测性](/wiki/harness-engineering/22-agent-observability-traces)：出错后找到第一个错在哪。
- [成本和延迟](/wiki/harness-engineering/23-agent-cost-latency)：账单和等待时间花在哪。
- [多模型路由](/wiki/harness-engineering/24-model-routing)：什么活给什么模型。
- [真实案例](/wiki/harness-engineering/33-harness-engineering-case-studies)：看 OpenAI、Stripe、Anthropic 各改了哪里。
- [在 CI 里跑智能体](/wiki/harness-engineering/40-headless-agent-ci)：读写分开，密钥收好，花费封顶。
- [榜单怎么看](/wiki/harness-engineering/48-agent-benchmarks)：三个常见榜单各测什么、不告诉你什么。
- [日志分析动手](/wiki/harness-engineering/55-trace-analysis-tutorial)：找出每次运行第一个走歪的地方。
- [团队规则怎么统一](/wiki/harness-engineering/51-team-agent-governance)：公司、仓库、个人三层各放什么。

### 路线四：求职的人

- [Harness Engineer 岗位](/wiki/harness-engineering/34-harness-engineer-job)：从九份招聘看职责和要求。
- [作品集和面试](/wiki/harness-engineering/35-harness-engineer-portfolio-interview)：三个作品题目和 12 道推测题。

求职的读者读完这两篇，回到路线二做那几个动手练习，作品就有了底子。

## 今天就能做的一件事

回想智能体最近犯的一个错，写成一行：它做错了什么、什么机制能在下次拦住它。能补一条项目说明就补说明，能写一个检查脚本就写脚本。这就是你的第一次 harness engineering。

专题篇数不少，不用一口气读完。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F01-what-is-harness-engineering)后可以保存学习进度，下次接着读，也能继续学免费的 AI 工程师内容。还在纠结整体学什么，先看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [LangChain：Agent Frameworks, Runtimes, and Harnesses](https://www.langchain.com/blog/agent-frameworks-runtimes-and-harnesses-oh-my)：三个容易混的词怎么分
- [Mitchell Hashimoto：My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)：harness engineering 叫法的早期出处
- [OpenAI：Harness engineering](https://openai.com/index/harness-engineering/)：团队规模的实践记录
- [LangChain：The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)：最宽的定义和组件清单
- [Martin Fowler 网站：编码智能体用户的 harness](https://martinfowler.com/articles/harness-engineering.html)：收窄后的定义和分类方法
- [论文：Harness Engineering 源码研究](https://arxiv.org/html/2609.00006)：这个词的来历和七个子系统

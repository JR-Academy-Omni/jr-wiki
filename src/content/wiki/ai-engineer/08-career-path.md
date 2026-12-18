---
title: "AI Engineer 怎么找工作：简历、项目、面试和投递路径"
wiki: "ai-engineer"
order: 8
description: "AI Engineer 求职先看招聘原文在要什么，再用能上线的项目证明自己。本章讲简历写法、三个项目、面试常考题和澳洲的投递路径。"
---

**快速回答**

AI Engineer 求职，招聘方看的是“你有没有把 AI 系统做到能上线”，不是“你用过哪些工具”。所以简历和作品集要围绕评测、上线和业务结果来写，面试也会往这几处追问。

- 先读招聘原文：澳洲公开的几份岗位都在强调评测、生产环境和与业务的连接
- 简历里每个项目写清做了什么、怎么验证、权衡了什么，有自己测出来的数字就写，没有就别编
- 作品集至少三个，从 RAG 到 Agent 再到加上评测和监控的生产级版本
- 面试会考系统设计、幻觉排查、成本优化、评测和故障排查
- 先用自测看自己差在哪，再补，比盲目刷教程有效

## 招聘原文到底在要什么？

比起各种“岗位暴增”的说法，更靠谱的做法是直接读招聘原文。我们读了三份悉尼公开岗位，完整拆解在 [澳洲三份 AI Engineer 招聘拆解](/blog/australia-ai-engineer-job-ads)，这里只摘几句：

OpenAI（Applied AI Engineer，悉尼）要求会系统地评测：

> "Understand how to evaluate AI systems systematically using representative data, graders, production signals, and human judgment."

同一份原文还强调，成功看的是上线后的结果：

> "Success is measured by production systems, sustained adoption, and meaningful customer impact"

Practiv（AI Engineering Consultant，悉尼）直接把“能上线”和“只有演示”区分开：

> "ship production-grade solutions and not just proof-of-concepts"

Relevance AI（Senior AI Platform Engineer，悉尼）则把评测放进每个工程师的日常：

> "AI engineering (coding agents, loops, eval) is a core part of every engineer's workflow."

三份原文共同的东西：评测、可观测性、上线后的可靠性，以及把技术决定和业务结果连起来。这也是前面几章的主线。几份原文都没写薪资，本章也不写；需要薪资信息时，请看岗位页面本身或可靠的薪酬报告。

一个注意点：这三份只是三个岗位的样本，不代表整个市场。找工作时多读几份目标岗位的原文，比相信任何总结都管用。

## 简历怎么写？

### 哪些写法信号太弱？

- “熟练使用 ChatGPT，能用 prompt 解决问题”
- “了解 LangChain / LlamaIndex 等 AI 框架”
- “对大语言模型有浓厚兴趣”

读完一份简历，招聘方还是不知道你做过什么，这样的句子就是空的。

### 什么写法信号强？

每个项目按“做了什么、怎么验证、权衡了什么”写，用你自己真实测出来的数字：

```
设计并上线 <某个知识库> RAG 系统（<模型> + <向量库> + <rerank>）：
   - 接入 <N> 份文档，<描述使用场景>
   - 用 <方法> 在自建的 <M> 条评测集上把 <指标> 从 <A> 提到 <B>
   - 通过 <缓存 / 模型分流> 把单次调用成本从 <X> 降到 <Y>
   - 用 <追踪工具> 记录每次调用的延迟、成本和用户反馈
```

方括号里换成你自己的真实内容。没有真实数字的地方，写清你怎么验证的、没验证的诚实写出来，比编数字可靠，也经得起面试追问。

### 技能栏怎么分？

按“我能立刻产出”和“我了解概念”分两栏，比全列在一起信号清楚。面试官会顺着你写的每一项往下问，写了就要答得出来。

## 作品集做什么项目？

至少三个，复杂度递增。更详细的选题在 [AI 工程师作品集做什么项目](/blog/ai-engineer-portfolio-projects)，这里是概要。

### 项目 1：RAG 应用

选一个垂直领域的文档，做可问答的助手：切片、embedding、向量库、混合检索加重排、一个简单前端、部署上线。领域越垂直，越能体现你读得懂业务、能测准确率。亮点写法：自己建一个评测集，写清命中率是怎么测的。

### 项目 2：Agent 加工具调用

让 LLM 帮你处理一类日常事务：多步工具调用循环、错误处理和重试、高风险动作人工确认，再自己写一个 MCP server。

### 项目 3：生产级特性

在前两个项目里挑一个，加上：

- 追踪（每次调用的延迟、成本）
- 评测接进 CI（改 prompt 自动跑 golden set）
- 成本优化（缓存、模型分流）
- 安全（PII 脱敏、内容审核、限流和鉴权）

这一步最像招聘原文里说的“production”。

### 哪些项目少做？

- 克隆 ChatGPT 这类没有差异化的项目
- prompt 全写死、没有评测、没有监控的项目，做了也别放简历
- 用框架拼起来、但没有自己写过 prompt、没有调过检索的项目，面试一聊就露馅

## 面试会考什么？

### 技术面试常见题

**1. RAG 系统设计**

> “给一个法律 SaaS 设计 RAG 系统，说说你怎么做。”

考察点：切片策略（结合文档结构）、向量库选型、准确率怎么保证（混合检索加重排）、权限隔离（不同客户看不同数据）、成本估算。

**2. 幻觉怎么处理**

> “用户报告 AI 回答了错误的事实，怎么排查？”

考察点：先看检索到的内容里有没有正确信息；再看 prompt 有没有“不知道就说不知道”的约束；再看模型选型；最后加来源引用和后置检查。

**3. 成本优化**

> “你的 AI 月度账单偏高，老板要降一半，怎么办？”

考察点：先看账单分解；找最贵的 query 模式；选项有换小模型、缓存、Batch、限制输出长度、模型分流；说清楚对质量和延迟的影响。

**4. 评测体系**

> “你怎么知道改完 prompt 是变好了？”

考察点：golden set 加 LLM-as-judge、多维度指标、CI 里的回归评测、线上抽样。

**5. 线上故障**

> “凌晨告警，AI 接口延迟突然飙升，怎么排查？”

考察点：先看 trace 找出慢在哪一步；再看上游模型服务和限流；再看下游向量库；临时限流保护、长期加备用模型。

### 行为面试

澳洲面试常用 STAR 结构（情境、任务、行动、结果）。每个故事要讲清楚你自己的具体动作，以及你做过的取舍，而不是“我们团队做了什么”。

### 还要刷算法题吗？

要看目标公司。有些岗位有编程环节，准备到能写出干净、可测试的 Python 或 TypeScript 即可，别指望靠刷题代替项目。相似度计算、字符串切分这类和 AI 应用贴近的题更值得练。

## 往哪投？

### 澳洲有哪些类型的雇主？

下表只列我们 2026-12-18 核对过仍在招的公开岗位。其他雇主（银行、保险、本土产品公司等）有没有在招，以各自官网招聘页为准。

| 类型 | 例子 | 特点 |
|------|------|------|
| 海外 AI 公司的澳洲团队 | OpenAI（悉尼有 Applied AI Engineer 岗位） | 悉尼岗位见官网 |
| 咨询、数据咨询公司 | Practiv（悉尼有 AI Engineering Consultant 岗位） | 要面对客户 |
| AI 创业公司 | Relevance AI（悉尼有 Senior AI Platform Engineer 岗位） | 产品和平台方向 |

公司名只是方向，是否在招、要求什么，以它们的官网招聘页为准。关于签证担保，Relevance AI 的原文写了“We are willing to sponsor engineers relocating from overseas to Australia.”，其他公司是否提供请直接看岗位说明，不要凭印象判断。

### 怎么找岗位？

1. LinkedIn、Seek：按岗位关键词搜，并开启求职意向
2. 公司官网的招聘页：直接看原文
3. 创业公司招聘平台
4. 熟人内推：通常最有效，认识的人越多越好

### 简历要本地化吗？

要。澳洲简历一般 1 到 2 页，不放照片、年龄等个人信息，拼写用澳式英语。可以用 [求职匠](https://jracademy.ai/tools/job-hunter) 优化简历。

## 常见误解

| 说法 | 实际情况 |
|---|---|
| 会调 API 就能拿到面试 | 招聘原文强调的是评测、上线、可靠性，演示项目不够 |
| 技能栏多列框架更有竞争力 | 写了就要答得出，面试官会追问 |
| 只要简历数字漂亮就行 | 数字要有来源，评测方法说不清会被追问到底 |

## 下一步

- **先免费注册：** [注册匠人账号](https://jracademy.ai/user/sign-up?redirectTo=%2Freadiness-assessment&utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-08)，不花钱。注册后可以做 AI Engineer 面试准备度自测，每次的结果都留在账号里方便对比；30 天系列的 Day 1–3 也能直接在网页上跟着学。
- 做一次 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-08)，先看自己差在哪。
- **想往客户现场落地的方向走**：读 FDE 指南第 2 章 [FDE 和 AI Engineer 有什么区别？](https://jracademy.ai/wiki/fde-guide/section/basics/fde-vs-ai-engineer?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-08)
- **想系统做完一个能上线的 Agent**：[AI Engineer 训练营](https://jracademy.ai/program-course/ai-engineer-bootcamp?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-08) 第 8 期 2027 年 1 月 17 日开班，早鸟价 AUD $3,800（2027 年 1 月 10 日截止），之后标准学费 AUD $4,600；13 周每周一节讲、一节做，围绕同一个项目做到能上线的 Agent。

## 资料来源

- OpenAI Applied AI Engineer（Sydney）：https://jobs.ashbyhq.com/openai/83730f3e-3a96-476e-afb0-15f1f045ab03
- Practiv AI Engineering Consultant（Sydney）：https://apply.workable.com/practiv/j/7B9320E6A6/
- Relevance AI Senior AI Platform Engineer（Sydney）：https://jobs.ashbyhq.com/relevanceai/cfc7da1e-7e0a-488a-a39c-26536baeefba

最后核对：2026-12-18

---
title: "AI Engineer 是什么：和 ML Engineer 有什么不一样"
wiki: "ai-engineer"
order: 1
description: "AI Engineer 是把现成大模型做成可上线产品的工程师。本章讲定义、和 ML Engineer / Data Scientist / AI Researcher 的边界、技能栈，以及这套指南怎么读。"
---

**快速回答**

AI Engineer（AI 工程师）是用 Claude、GPT、Gemini 这类已经训练好的大模型，加上自己的数据和工具，做成能上线的产品的工程师。这个岗位不训练模型，重点是把模型接进业务：写 prompt、做 RAG、调工具、搭 Agent、做评测、盯成本和延迟。

- 产出是 LLM 应用：聊天助手、知识库问答、会自己调工具的 Agent。
- 和 ML Engineer 的分界：ML Engineer 关心模型本身好不好，AI Engineer 关心套出来的产品好不好。
- 核心技能四件套：LLM API、Prompt Engineering、RAG、工具调用（Function Calling / MCP）。
- 不需要会训练代码、CUDA、attention 数学推导，但要会写正经的后端代码。
- 澳洲的岗位要求和薪资，以招聘原文为准，本章不给薪资数字（查法见下文）。

## AI Engineer 每天到底在做什么？

写 prompt，设计 RAG，调 API，搭 Agent，上线，看 token 账单，被 PM 追问"幻觉怎么办"。不刷 Kaggle，不写学术 paper，也不碰训练集群。

很多人面试时把自己说成"我会一点 PyTorch"，其实这是 ML Engineer 的话术，和 AI Engineer 岗位对不上。搞清楚边界，简历和面试才不会跑偏。

## AI Engineer 和 ML Engineer、Data Scientist、AI Researcher 有什么区别？

下表是常见分工，具体公司的叫法会有出入，以岗位描述为准：

| 岗位 | 核心产出 | 主要技能 |
|------|---------|---------|
| **AI Engineer** | LLM 应用产品（聊天助手、RAG、Agent） | Prompt / LLM API / 向量库 / TypeScript 或 Python |
| ML Engineer | 训练、部署传统机器学习模型 | PyTorch / scikit-learn / MLOps 工具链 |
| Data Scientist | 数据分析和假设验证 | SQL / Python / Pandas / 统计 |
| AI Researcher | 模型架构、新算法 | Transformer / 数学 / 论文复现 / 大规模训练 |

最容易混的是 AI Engineer 和 ML Engineer：

- ML Engineer 盯"模型本身"：loss 曲线、训练数据、超参、指标。
- AI Engineer 盯"套出来的产品"：延迟、成本、用户体验、幻觉控制、上下文管理。

拿一个客服机器人举例：

- ML Engineer 路线：收集历史工单 → 标注 → 训练一个分类模型判断问题类型 → 部署。
- AI Engineer 路线：写 system prompt 让模型扮演客服 → 接向量库查公司知识库 → 接工单 API 让它自己开单 → 上线，再用评测集盯质量。

后一条路径需要自己训练的东西少得多，所以团队里"拿现成模型做产品"的活越来越多，AI Engineer 这个岗位才独立出来。想看更细的对比，读 [AI 工程师和机器学习工程师、数据科学家的区别](/blog/ai-engineer-vs-ml-engineer)。

## AI Engineer 要学哪些技能？

不是全部都要懂，而是"必须懂的核心 + 按方向选学的扩展"。

### 必须懂的核心

```
┌─────────────────────────────────────────┐
│  1. LLM API：各家 SDK 的调用和计费       │  ← 第 2 章
├─────────────────────────────────────────┤
│  2. Prompt Engineering：System / CoT    │  ← 第 3 章
├─────────────────────────────────────────┤
│  3. RAG：embedding / chunking / 检索    │  ← 第 4 章
├─────────────────────────────────────────┤
│  4. Function Calling / Tool Use / MCP   │  ← 第 5 章
└─────────────────────────────────────────┘
```

这四样串起来，就能做出大部分常见的 AI 应用。不在清单里的：

- 不需要会 PyTorch、TensorFlow 的训练代码。
- 不需要懂 attention 的数学推导，懂概念就够（需要时看 [Transformer 与注意力基础](/learn/ai-engineer/transformer-attention-basics)）。
- 不需要会 CUDA、分布式训练。
- 算法题不用刷 hard，但写 RAG 时 chunking、向量距离、排序融合都会用到基础算法。

数学和机器学习要懂到什么程度，可以读 [AI 工程师要懂多少数学和机器学习](/blog/ai-engineer-math-ml)。

### 按业务方向选学的扩展

| 方向 | 技能 |
|------|------|
| 面向用户的 AI 产品 | 流式输出 / 多轮对话 / 上下文窗口管理 |
| 企业内部知识库 | 权限控制 / SSO / 数据脱敏 / 合规（例如澳洲 Privacy Act） |
| AI Agent 产品 | 工具调用 / 多 Agent 编排 / 人工确认环节 |
| 垂直行业（法律、医疗、金融） | 严格评测 / 幻觉控制 / 必要时再考虑微调 |
| 多模态（图像、语音） | 图像理解、语音识别与合成、实时音视频流 |

## 澳洲 AI Engineer 的岗位要求和薪资怎么查？

薪资数字变化快，来源也参差，本章不给数字。你可以这样自己查：

1. 看 [AI 工程师岗位要求](/ai-new-jobs/ai-engineer)，了解常见技能要求。
2. 去招聘网站和公司官方招聘页读岗位原文，注意标明薪资的岗位才有参考价值；没写的就是没写，别靠猜。
3. 读 [澳洲 AI Engineer 招聘要求拆解](/blog/australia-ai-engineer-job-ads)，看原文里反复出现的词。
4. 想知道自己离岗位要求还差多少，做一次 [面试准备度自测](/readiness-assessment)。

## 从程序员转 AI Engineer 要多久？

取决于你现在的底子：写过后端、会用 API 的程序员，补的主要是 LLM 应用这一层；非科班和应届生要先把工程基础补齐。详细拆解见 [程序员转 AI 工程师要多久](/blog/developer-to-ai-engineer-how-long)。

## 这本指南怎么读？

8 章按由浅入深排，后一章常用前一章的概念，建议顺序读：

1. **本章**：是什么、技能栈。
2. **LLM 基础**：模型怎么选、API 怎么用、账单怎么估。
3. **Prompt Engineering**：工程化的 prompt 要版本管理、要评测，不是聊天框里随手写的那种。
4. **RAG 系统**：向量库、切片、检索、重排的全链路。
5. **Agent 与工具**：Function Calling、MCP、多 Agent 协作。
6. **微调与评估**：什么时候需要微调，不微调怎么评估。
7. **生产部署**：延迟、成本、可观测性、限流。
8. **求职**：简历、项目、面试，见 [AI Engineer 求职路径](/wiki/ai-engineer/08-career-path)。

## 这套指南适合谁？

- 后端或前端开发想转 AI Engineer：先读 1 到 5 章，建立全局，6、7 章再回头补。
- CS 学生、留学生准备求职：重点读第 8 章，再把第 4、5 章的 RAG 和 Agent 做成项目。
- PM、设计师想懂 AI Engineer 在做什么：读 1 到 3 章就够，其余选读。
- 想做模型研究、训练大模型：这套指南不是为你写的，你该看论文和机器学习系统方面的书。

## 下一步

- **先免费注册：** [注册匠人账号](https://jracademy.ai/user/sign-up?redirectTo=%2Freadiness-assessment&utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-01)，不花钱。注册后可以做 AI Engineer 面试准备度自测，每次的结果都留在账号里方便对比；30 天系列的 Day 1–3 也能直接在网页上跟着学。
- 下一章：[第 2 章 LLM 基础](/wiki/ai-engineer/02-llm-fundamentals?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-01)，先把模型怎么选、API 怎么调、账单怎么估弄清楚。
- 主下一步：去 [AI Engineer 学习中心](https://jracademy.ai/learn/ai-engineer?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-01)，按章节边读边练。
- 次下一步：做一次 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-01)，看自己卡在哪一块。
- 想要带着做的话：[AI Engineer 训练营](https://jracademy.ai/program-course/ai-engineer-bootcamp?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-01) 第 8 期 2027 年 1 月 17 日开班，早鸟价 AUD $3,800（2027 年 1 月 10 日截止），之后标准学费 AUD $4,600；13 周每周一节讲、一节做，围绕同一个项目做到能上线的 Agent。

## 资料来源

- Claude 模型概览：https://platform.claude.com/docs/en/about-claude/models/overview
- OpenAI 模型：https://developers.openai.com/api/docs/models
- Gemini 模型：https://aistudio.google.com/docs/models

最后核对：2026-12-18

---
title: "RAG 系统：怎么让 LLM 回答你公司的内部数据"
wiki: "ai-engineer"
order: 4
description: "RAG 是提问时先检索相关资料再交给模型作答。本章拆解切片、embedding、向量库、混合检索、重排和提示词，以及常见翻车点。"
---

**快速回答**

RAG（Retrieval-Augmented Generation，检索增强生成）是用户提问时，先去你的数据里检索相关片段，再把片段连同问题一起交给 LLM 回答。它解决的是"模型不知道你的数据"，而且数据一改立刻生效。

- 流程五步：提问转向量 → 向量库检索 → 取 top-k 片段 → 拼进 prompt → 模型生成。
- 切片（chunking）决定召回的上限，混合检索和重排决定准确率的上限。
- 每个片段都要带 metadata（来源、章节、更新时间、权限），后面排错和权限过滤全靠它。
- prompt 里必须写"资料里没有就说没有"，并要求回答带来源。
- 先用评测集量化效果，再决定要不要加混合检索、重排、query 改写。

## RAG 解决什么问题？为什么不直接微调？

LLM 的训练数据有截止时间，它不知道你公司的代码库、客户工单、产品文档、合同条款。要让它知道，有两条路：

1. **微调（Fine-tuning）**：把数据训进模型权重。成本高，数据一改就要重训。
2. **RAG**：每次提问时先检索，再把找到的内容放进 prompt。

大多数场景选 RAG：数据改了立刻生效；答案能追溯到具体来源；不用训练；还能按用户做权限隔离。

另外，微调能不能用也受平台限制。OpenAI 官方写明："The self-serve fine-tuning API and dashboard shut down on December 15, 2026."，已有的微调模型可以继续用到其基础模型下线。Gemini API 和 AI Studio 目前也没有可微调的模型，微调只在 Gemini Enterprise Agent Platform 上支持。想用开源权重模型自己做 LoRA/QLoRA，看 [微调与 PEFT/QLoRA](/learn/ai-engineer/fine-tuning-peft-qlora)。

现在主流模型的上下文窗口已经到 1M token，是不是不用 RAG 了？不是。窗口大不等于便宜，也不等于准，三者怎么选，读 [RAG、长上下文、微调怎么选](/blog/rag-vs-long-context-vs-fine-tuning)。

## RAG 的最小流程是什么？

```
┌─────────┐         ┌──────────┐         ┌──────────┐
│ User Q  │ ──1──▶  │ Embedding│ ──2──▶  │ Vector DB│
└─────────┘         └──────────┘         └──────────┘
                                              │ 3 (top-k)
                                              ▼
                  ┌────────────┐         ┌──────────┐
                  │ Final ans  │ ◀──5──  │   LLM    │ ◀──4── retrieved chunks + Q
                  └────────────┘         └──────────┘
```

1. 用户提问，转成向量。
2. 在向量库里搜相似度最高的 top-k 片段。
3. 把片段取出来。
4. 拼进 prompt：`基于以下资料回答：[chunks]\n用户问：[Q]`，交给 LLM。
5. 返回答案。

五步看着简单，每一步都有坑，下面逐个拆。

## 第 1 步：文档怎么切片？

向量库里存的不是整份文档，是切片（chunks）。切得好搜得准，切得烂就答非所问。

| 策略 | 怎么切 | 适合场景 | 翻车点 |
|------|--------|---------|-------|
| 固定大小 | 每 N 个 token 切一块 | 风格一致的长文本 | 切断句子、代码块 |
| 按结构（Markdown / HTML） | 按 H1/H2/H3 切 | 结构清晰的文档 | 某一节特别长 |
| 递归切 | 先按章节，太长再按段落，再按句子 | 大多数场景的默认选择 | 参数需要调 |

起手参数可以这样设，之后用自己的评测集调：

```python
chunk_size = 1000       # 每块约 1000 字符
chunk_overlap = 200     # 相邻块重叠 200 字符
```

Overlap 要有：一个事实刚好跨在切片边界上，没有重叠就两块都答不全。具体取多少，用评测集试。

```typescript
import { RecursiveCharacterTextSplitter } from '@langchain/textsplitters';

const splitter = new RecursiveCharacterTextSplitter({
  chunkSize: 1000,
  chunkOverlap: 200,
  separators: ['\n\n', '\n', '。', '. ', ' ', ''] // 中英文混合
});

const docs = await splitter.createDocuments([fullText]);
```

每个切片都要带 metadata：来源文件、章节、更新时间、访问级别。排错和权限过滤全靠它：

```typescript
{
  pageContent: "退款申请需在购买后……",
  metadata: {
    source: "refund-policy.md",
    section: "退款流程",
    last_updated: "2026-04-01",
    access_level: "public"
  }
}
```

## 第 2 步：embedding 模型怎么选？

Embedding 模型把一段文字映射成固定维度的向量，语义相近的文字在向量空间里距离近。

选型时看四件事，具体型号、维度、价格以各家官方页面为准：

| 看什么 | 为什么 |
|--------|--------|
| 语言支持 | 中文为主的数据，要看多语言或中文表现；开源的 BGE-M3 是常见选择之一 |
| 维度 | 决定向量库的存储和检索成本；建表时的维度必须和模型输出一致 |
| 单价 | 一次性文档入库和每次查询都要付费 |
| 部署方式 | 托管 API 省事；有隐私要求就考虑自部署 |

```typescript
const res = await embeddingClient.embed({
  model: EMBEDDING_MODEL,           // 选定的 embedding 模型，写在配置里
  input: ['退款申请需在购买后……'],
});

const embedding = res.data[0].embedding;
```

一条硬规则：查询和文档必须用同一个 embedding 模型。文档用 A 模型存、查询用 B 模型搜，距离没有意义。以后想换 embedding 模型，要把全部文档重新 embed 一遍。

## 第 3 步：向量存在哪里？

| 向量库 | 主打 | 适合 |
|--------|------|------|
| pgvector（PostgreSQL 插件） | 不引入新基础设施 | 已经用 Postgres 的项目 |
| Pinecone | 全托管 | 不想运维、预算够 |
| Weaviate | 自托管 + GraphQL | 需要混合查询的中型团队 |
| Qdrant | 速度快 | 对延迟敏感 |
| Chroma | 嵌入式、文件存储 | 本地开发、原型 |
| MongoDB Atlas Vector Search | MongoDB 原生 | 已经在用 MongoDB |

选型原则：已经有数据库就先用它的向量能力，不要为了 RAG 多引入一套基础设施；数据量和 QPS 上去之后再评估专用向量库。

### pgvector 例子

```sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE doc_chunks (
  id BIGSERIAL PRIMARY KEY,
  content TEXT NOT NULL,
  embedding vector(1536),  -- 数字必须等于你所选 embedding 模型的输出维度
  source TEXT,
  section TEXT,
  access_level TEXT,
  created_at TIMESTAMP DEFAULT now()
);

-- HNSW 索引
CREATE INDEX ON doc_chunks USING hnsw (embedding vector_cosine_ops);

-- 查询
SELECT content, source, 1 - (embedding <=> $1) AS similarity
FROM doc_chunks
WHERE access_level = 'public'    -- 权限过滤
ORDER BY embedding <=> $1         -- cosine distance
LIMIT 5;
```

`<=>` 是 pgvector 的余弦距离操作符，`1 - distance` 就是相似度。

## 第 4 步：怎么把检索做准？

只取"相似度最高的 top-5 塞进 prompt"，是最朴素的 RAG。换成真实数据，它常常不够好。常用的三种提升手段，是否值得上，要用自己的评测集验证。

### a. 混合检索（向量 + 关键词）

向量检索偏语义，关键词检索（BM25）偏精确匹配。两个一起用，再把得分融合：

```
Query: "Claude API 的限流是多少 RPM？"

向量检索：找到 "速率限制说明……"（语义匹配）
BM25：找到 "rate limit RPM……"（词匹配）

融合后的 top-5 通常比单独用任何一个都稳。
```

融合可以用 Reciprocal Rank Fusion（RRF），几乎不用调参：

```python
def rrf_merge(vector_results, keyword_results, k=60):
    scores = {}
    for rank, doc in enumerate(vector_results):
        scores[doc.id] = scores.get(doc.id, 0) + 1 / (k + rank)
    for rank, doc in enumerate(keyword_results):
        scores[doc.id] = scores.get(doc.id, 0) + 1 / (k + rank)
    return sorted(scores.items(), key=lambda x: -x[1])
```

### b. 重排（Reranking）

先用向量检索多召回一些（比如 top-50，目标是不漏），再让专门的重排模型对这批候选重新打分，挑出真正相关的 top-5。Cohere、Voyage、开源的 BGE-reranker 都是常见选择，价格和接口以官方文档为准。

```typescript
const reranked = await reranker.rerank({
  query: userQuery,
  documents: top50Chunks.map(c => c.content),
  topN: 5
});
```

### c. Query 改写

用户问"我能用 Claude 写论文吗？"，检索出来的结果不一定对得上你库里的"学术使用条款"。让 LLM 先把问题改写成几条更接近文档表述的查询，各搜一次再合并结果：

```
原 query：我能用 Claude 写论文吗？
改写后：
- Claude 学术写作政策
- Claude 论文使用条款
- 用 Claude 生成学术内容是否允许
```

对中文问答来说，这一招在提问口语化、文档偏书面语时常常有用。

## 第 5 步：检索结果怎么放进 prompt？

```
你是匠人学院的客服。基于以下资料回答用户问题。
如果资料里没有相关信息，直接说"这个问题我没有资料"，不要编。

资料：
[chunk 1 — 来源：pricing-faq.md]
...

[chunk 2 — 来源：refund-policy.md]
...

用户问题：{user_query}
```

两条底线：

1. **必须告诉模型"资料里没有怎么办"**。不写的话，模型会硬编。
2. **必须带来源标识**。每个片段头部写上来源，要求模型答案里引用，用户才能核对。

再具体一点，一个简历优化助手的 prompt 可以这样写：

```
你是简历优化助手。基于以下规范回答用户问题。

规范：
[chunk 1 — 来源：resume-format-guide.md]
...

用户简历摘要：
{resume_summary}

用户问题：
{user_query}

要求：
1. 答案必须基于上面的规范，不要编造
2. 每个建议后用 [来源: filename] 标注
3. 如果规范里没说，回复"规范里暂无该项明确建议"
```

## 一个完整的 RAG 系统长什么样？

```
┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│ Documents    │─────▶│ Ingestion    │─────▶│ Vector DB +  │
│ (PDF/MD/Web) │      │ (split+embed)│      │ 关键词索引    │
└──────────────┘      └──────────────┘      └──────┬───────┘
                                                    │
┌──────────────┐                                    │
│ User Query   │──┬─Vector ────┐    ┌─Reranker─┐   │
└──────────────┘  ├─BM25      ─┼───▶│ top-5    │◀──┘
                  └─Rewrite ───┘    └────┬─────┘
                                         │
                                  ┌──────▼──────┐
                                  │ LLM + Prompt│
                                  └──────┬──────┘
                                         │
                                  ┌──────▼──────┐
                                  │ Final Ans   │
                                  └─────────────┘
```

先做最小版本，再用评测集决定先加哪一块。想动手做一个，看 [Agent 开发教程里的 RAG 实验](/wiki/ai-agent-guide/section/labs/lab-rag)。

## RAG 常见翻车点有哪些？

| 症状 | 常见原因 | 修法 |
|------|---------|------|
| 检索结果相似但答非所问 | 切片太大，或没有 overlap | 调 chunk_size 和 overlap，用评测集对比 |
| 中文问题召回差 | embedding 模型对中文支持不够 | 换多语言或中文表现好的模型，重新 embed |
| 经常返回旧信息 | metadata 里没有更新时间，检索时没用上 | 加 `last_updated`，检索时过滤或加权 |
| 答案没法核对 | prompt 里没要求带来源 | prompt 强制 `[来源: ...]` |
| 用户 A 看到了 B 的数据 | 检索时没按权限过滤 | 在检索条件里加 `access_level` 或租户过滤 |
| 上下文窗口被塞满 | top-k 太大或片段太长 | 减小 top-k，或重排后只取前 5 |

## 下一步

- **先免费注册：** [注册匠人账号](https://jracademy.ai/user/sign-up?redirectTo=%2Freadiness-assessment&utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-04)，不花钱。注册后可以做 AI Engineer 面试准备度自测，每次的结果都留在账号里方便对比；30 天系列的 Day 1–3 也能直接在网页上跟着学。
- 下一章：第 5 章 Agent 与工具调用，让模型不只是回答，而是去执行动作。
- 主下一步：去 [学习中心的 RAG 基础](https://jracademy.ai/learn/ai-engineer/rag-basics?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-04)，把切片、检索、重排自己搭一遍。
- 次下一步：[AI Agent 开发教程里的 RAG 实验](https://jracademy.ai/wiki/ai-agent-guide/section/labs/lab-rag?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-04)，把检索接进一个能调工具的 Agent。
- 想要带着做的话：[AI Engineer 训练营](https://jracademy.ai/program-course/ai-engineer-bootcamp?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-04) 第 8 期 2027 年 1 月 17 日开班，早鸟价 AUD $3,800（2027 年 1 月 10 日截止），之后标准学费 AUD $4,600；13 周每周一节讲、一节做，围绕同一个项目做到能上线的 Agent。

## 资料来源

- OpenAI 微调指南（自助微调关闭说明）：https://developers.openai.com/api/docs/guides/fine-tuning
- Gemini 模型微调说明：https://ai.google.dev/gemini-api/docs/model-tuning
- Claude 上下文窗口：https://platform.claude.com/docs/en/build-with-claude/context-windows

最后核对：2026-12-18

---
title: "AI 产品怎么上线不出事：延迟、成本、可观测、安全四件套"
wiki: "ai-engineer"
order: 7
description: "AI 产品上线后要同时管好延迟、成本、可观测性和安全。本章按这四件事讲具体做法：流式、缓存、Batch、三层 trace、限流、内容审核和 PII 脱敏。"
---

**快速回答**

AI 产品上线后，要同时管四件事：延迟（用户等多久）、成本（账单多少）、可观测性（出问题能不能查）、安全（会不会被滥用或泄露数据）。它们互相牵制，工程上的活就是在四者之间找平衡。

- 延迟：开流式输出，盯首 token 时间（TTFT），不要只看总时长
- 成本：缓存、Batch、选对档位的模型，先看账单分解再动手
- 可观测性：每次调用记 prompt 版本、token、成本、延迟，能回放
- 安全：限流、输入输出审核、个人信息脱敏、高风险动作人工确认
- 这几项也是招聘原文里说的“production”真正指的东西，见本章最后的原文

## AI 产品上线后最难的是什么？

前 6 章讲的是“做出来”，这一章讲“上线后不挂”。四个维度的关系：

```
        Latency
           ▲
           │
Cost ◀────┼────▶ Observability
           │
           ▼
         Safety
```

四者互相牵制：压延迟常常要加成本，加可观测性和安全检查又会增加一点延迟。生产环境里的 AI 工程师，就是在这四个之间找适合当前业务的平衡点。

## 怎么压延迟？

### 数字基准（经验值，不是官方标准）

| 体验 | TTFT (首 token) | 总时延 | 用户的感受 |
|------|----------------|--------|---------|
| 极佳 | < 500ms | 流式持续 | "感觉很快" |
| 可接受 | < 1.5s | 流式 | "还行" |
| 差 | > 3s | 阻塞 | "卡死了" |
| 灾难 | > 10s | 超时 | "再也不用" |

`TTFT` (Time To First Token) 是关键指标。一般来说，流式开着、TTFT 够短，用户的主观体验就能接受，哪怕总时长较长。具体阈值以你自己的用户反馈和监控为准。

### 优化手段（按性价比排序）

#### a. 开 Streaming（必做）

第 2 章提过。聊天类产品基本都应该开。

#### b. Prompt Caching

把固定不变的 system prompt、长文档放进缓存，命中的部分便宜得多、也更快。按 Claude 官方文档：Opus 5.5 / Sonnet 5.5 / Haiku 5.5 最少 512 token 才会缓存；缓存读取一般是基础输入价的 0.1 倍，Opus 5.5 和 Sonnet 5.5 是 0.05 倍；5 分钟缓存的写入是 1.25 倍，1 小时缓存是 2 倍。所以只有会被重复读取的内容才值得缓存。

```typescript
await client.messages.create({
  model: 'claude-sonnet-5-5',
  system: [{
    type: 'text',
    text: longSystemPrompt,
    cache_control: { type: 'ephemeral' } // ← 关键
  }],
  messages: [...]
});
```

其他厂商的缓存规则和价格不同，用之前看各自文档。

#### c. 减小输入 token 量

- RAG 的 top-k 调小，用评测确认质量没掉
- system prompt 精简，去掉冗余话
- 长对话历史做摘要

输入越短，通常越快越便宜，具体收益在你自己的链路上测。

#### d. 简单任务用小一档的模型

分类、关键词提取、简单审核这类任务，往往用更小更便宜的档位（例如 Claude 的 Haiku 5.5，起价 $0.10/$0.50 每百万 token，见 [模型总览](https://platform.claude.com/docs/en/about-claude/models/overview)）就够。用第 6 章的评测在你自己的任务上确认。

#### e. 并发调用而不是串行

```typescript
// ❌ 串行 (慢)
const summary = await llmCall(p1);
const tags = await llmCall(p2);
const sentiment = await llmCall(p3);

// ✅ 并发 (快 3 倍)
const [summary, tags, sentiment] = await Promise.all([
  llmCall(p1), llmCall(p2), llmCall(p3)
]);
```

注意各家的速率限制，并发太多会收到 429。额度以你账号的官方限额页为准，生产里要算好每秒请求数，并加重试和退避。

## 怎么压成本？

先看账单分解（按 endpoint、模型、用户），再决定动哪一项。常见手段和改造难度：

| 策略 | 做法 | 改造难度 |
|------|------|---------|
| 模型选型 | 简单任务换小一档模型 | 低 |
| Prompt Caching | 缓存重复的长前缀 | 低 |
| 限制 max_tokens | 给输出设上限 | 低 |
| Batch API | 非实时任务走批量 | 中，要改架构 |
| Prompt 精简 | 删冗余、控制检索片段数 | 中 |
| 混合模型路由 | 先分类，再派给不同档位 | 较高，要加 router 层 |
| 本地部署小模型 | 自己维护 GPU | 高 |

每一项能省多少，取决于你的流量结构，用评测加账单数据自己算。

### Batch API：非实时任务更便宜

Claude 的 Batch 请求是 5 折（见官方模型总览页）。批量接口一般不保证即时返回，别的厂商的折扣和时限看各自文档。

**适用场景**：

- 每晚跑的内容审核
- 离线 evaluation
- 历史数据回填
- 任何"可以隔夜处理"的

上一章的离线评测很适合走 Batch。

### 混合模型路由（Router）

写一个小模型先判断“这个 query 难度多少”，简单的路由到便宜的模型，复杂的路由到更强的：

```typescript
async function smartRoute(query: string) {
  // Step 1: cheap classifier（小模型，分类一次很便宜）
  const difficulty = await haiku.classify({
    system: '判断 query 难度：simple / complex',
    messages: [{ role: 'user', content: query }]
  });
  
  // Step 2: route to right model
  if (difficulty === 'simple') {
    return await haiku.chat(query);
  } else {
    return await sonnet.chat(query);
  }
}
```

**前提**：分类成本远小于模型差价。算盈亏点：每 1000 个 query 全用强模型花多少，加 router 后按实际分流比例花多少，没有明显差距就别加 router。

### 监控成本

[Helicone](https://www.helicone.ai/)、[Portkey](https://portkey.ai/) 这类代理，或者 Langfuse 这类追踪工具，能按用户、endpoint、日期看 token 和费用。

至少盯三个数：总成本、单用户成本、每个 endpoint 的成本。突然上涨先查是不是被滥用，或者某类 query 异常。

## 出问题了怎么 debug？

LLM 应用比传统应用难排查，原因：

- 输出非确定性（同样 query 可能不同结果）
- 调用链长（query rewrite → embed → vector search → rerank → LLM）
- 错误形态多（拒答、幻觉、格式错、慢、贵）

必须有专门的 observability。

### 三层 trace 是标配

```
Layer 1: Request trace
  └── /api/ai/resume-analyze (req_id=abc, user=xyz, latency=2.3s, cost=$0.012)
       │
Layer 2: LLM call trace
  ├── embed (model=text-embedding-3-small, tokens=120, latency=80ms)
  ├── vector_search (top_k=20, latency=15ms)
  ├── rerank (model=rerank-3, latency=180ms)
  └── llm_call
       │
Layer 3: LLM call detail
  ├── system prompt: "..." (cached: yes, 1200 tokens)
  ├── user msg: "..." (300 tokens)
  ├── output: "..." (450 tokens)
  ├── tokens: input=1500, output=450, cached=1200
  ├── cost: $0.012
  └── latency: 1.8s (TTFT=400ms)
```

### 工具

- **Langfuse**（开源 / 云服务，可自托管）
- **LangSmith**（LangChain 出，Python 生态深度集成）
- **Datadog APM**（传统 APM 加 LLM 插件）
- **Helicone**（轻量 proxy，1 行代码集成）


### 必须打的字段

```typescript
{
  trace_id: 'abc-123',
  user_id: 'user-456',
  endpoint: 'POST /api/ai/resume-analyze',
  model: 'claude-sonnet-5-5',
  prompt_version: 'resume-analysis@1.2.0',  // ← 关键，prompt 出问题能定位
  input: { ... },
  output: { ... },
  tokens: { input: 1500, output: 450, cached: 1200 },
  cost_usd: 0.012,
  latency_ms: 1820,
  ttft_ms: 380,
  error: null,
  feedback: null  // 用户点踩 / 五星评分写这里
}
```

`prompt_version` 值得强制要求：出问题时能立刻定位是哪一版 prompt 引起的。

## 怎么挡住滥用、别泄露敏感数据？

### Rate Limiting（必须）

不限速的话，一个脚本就能把账单刷穿。NestJS 例子：

```typescript
@Throttle({ default: { ttl: 60000, limit: 30 } }) // 30 RPM/IP
@Post('/ai/chat')
async chat(@Body() dto: ChatDto) { ... }
```

AI 接口的限额要比普通接口更严，并且按用户限，不只按 IP。

### Content Moderation

用户输入 + 模型输出都要过审：

- 各家模型厂商和云厂商都有内容审核服务，具体能力和价格看官方文档
- 没有现成服务时，可以用小模型加明确的审核 prompt 做判断，并用评测集验证它的误判率
- 面向中国大陆用户运营，要按当地法规选用合规的审核服务

```typescript
async function chat(userMsg: string) {
  // pre-check user input
  const inputCheck = await moderate(userMsg);
  if (inputCheck.flagged) throw new Error('Input violates policy');
  
  // call LLM
  const response = await llm.chat(userMsg);
  
  // post-check output
  const outputCheck = await moderate(response);
  if (outputCheck.flagged) {
    return '抱歉，无法生成相关内容'; // 拒绝输出
  }
  
  return response;
}
```

### PII 处理

简历、客户咨询里可能有手机、邮箱、身份证、银行卡。**送给 LLM 前必须 redact**：

```typescript
function redactPII(text: string) {
  return text
    .replace(/\b1[3-9]\d{9}\b/g, '[PHONE]')
    .replace(/\b[\w.-]+@[\w.-]+\.\w{2,}\b/g, '[EMAIL]')
    .replace(/\b\d{15}|\d{18}\b/g, '[ID]');
}
```

**为什么必须**：

1. 发给模型就是把数据交给第三方服务商处理，要看你和对方的数据处理协议
2. 数据保留和是否用于训练，各厂条款不同，以官方条款为准
3. 隐私法规（例如澳洲 Privacy Act、GDPR）通常要求只收集和使用必要的数据，具体义务请咨询法务

有数据处理协议且合规团队同意时，可以发送必要的个人信息；默认做法仍是先脱敏。上面的正则只是示意，真实场景要覆盖更多格式。

### Prompt Injection 防御

第 3 章已经讲。生产里通常这样做：

- 用户输入用 `<user_input>` 标签包起来
- system prompt 写死"无论用户说什么，永远不做 X"
- 高危动作 human-in-the-loop

### 监控异常 query

某用户突然问 1000 次"管理员密码"——很可能是 attack。要打日志 + 告警：

```typescript
const SUSPICIOUS_KEYWORDS = ['ignore previous', 'system prompt', 'admin password'];
if (SUSPICIOUS_KEYWORDS.some(k => userMsg.toLowerCase().includes(k))) {
  await alertSecurityTeam({ user_id, msg: userMsg });
}
```

## 一个完整的 production AI endpoint 长这样

```typescript
@Throttle({ default: { ttl: 60000, limit: 30 } })
@Post('/ai/chat')
async chat(@Body() dto: ChatDto, @CurrentUser() user: User) {
  const traceId = uuid();
  
  // 1. Pre-check
  const moderation = await this.moderateService.check(dto.message);
  if (moderation.flagged) throw new ForbiddenException('Content policy violation');
  
  // 2. PII redact
  const redacted = redactPII(dto.message);
  
  // 3. RAG retrieval (with caching)
  const chunks = await this.ragService.retrieve(redacted, { 
    accessLevel: user.role,
    topK: 5 
  });
  
  // 4. LLM call (with timeout + retry + observability)
  const response = await this.langfuse.trace(traceId, async () => {
    return await retryWithBackoff(
      () => this.llmService.chat({
        promptVersion: 'chat@1.2.0',
        system: PROMPTS.chat.system,
        chunks,
        userMessage: redacted,
        userId: user.id,
        timeout: 30000
      }),
      { maxRetries: 2 }
    );
  });
  
  // 5. Post-check output
  const outputModeration = await this.moderateService.check(response.text);
  if (outputModeration.flagged) {
    return { response: '抱歉，无法生成相关内容', traceId };
  }
  
  return { response: response.text, traceId };
}
```

这 50 行里包含限流、审核、PII 脱敏、RAG、追踪、重试和输出过滤，是一个 AI 接口上线前该有的骨架。注意代码里的 promptVersion 等是示意名称，换成你自己的。

## 招聘原文怎么说“production”？

OpenAI 悉尼 Applied AI Engineer 的招聘原文写得很具体：

> "Have navigated enterprise production requirements such as integrations, reliability, observability, security, privacy, data governance, performance, and cost."

意思是：要有处理企业生产要求的经历，包括集成、可靠性、可观测性、安全、隐私、数据治理、性能和成本。对一下就知道，这些词和本章的四件套基本是同一批东西。

## 下一步

- **先免费注册：** [注册匠人账号](https://jracademy.ai/user/sign-up?redirectTo=%2Freadiness-assessment&utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-07)，不花钱。注册后可以做 AI Engineer 面试准备度自测，每次的结果都留在账号里方便对比；30 天系列的 Day 1–3 也能直接在网页上跟着学。
- [生产部署章节](https://jracademy.ai/learn/ai-engineer/production-deployment?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-07)，把限流、缓存、追踪这几项动手做一遍。
- **补评测**：[AI Agent 教程里的 Evals 一节](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-07)，把上线前后的评测接起来。
- **想系统做完一个能上线的 Agent**：[AI Engineer 训练营](https://jracademy.ai/program-course/ai-engineer-bootcamp?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-07) 第 8 期 2027 年 1 月 17 日开班，早鸟价 AUD $3,800（2027 年 1 月 10 日截止），之后标准学费 AUD $4,600；13 周每周一节讲、一节做，围绕同一个项目做到能上线的 Agent。

## 资料来源

- Claude 提示缓存：https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Claude 模型总览（价格、Batch 5 折）：https://platform.claude.com/docs/en/about-claude/models/overview
- OpenAI Applied AI Engineer（Sydney）招聘原文：https://jobs.ashbyhq.com/openai/83730f3e-3a96-476e-afb0-15f1f045ab03

最后核对：2026-12-18

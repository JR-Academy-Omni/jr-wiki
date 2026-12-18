---
title: "LLM 基础：你必须懂的工作原理 + 主流模型对比 + API 用法"
wiki: "ai-engineer"
order: 2
description: "LLM 本质上是下一个 token 的预测器。本章讲它的工作原理、Claude/GPT/Gemini 怎么选、context window 怎么算、API 和 streaming 怎么写、token 账单怎么估。"
---

**快速回答**

LLM（大语言模型）是一个"下一个词预测器"：给它一段文字，它算出每个可能的下一个 token 的概率，采样一个接上去，循环到结束。AI Engineer 用它时要记住：它没有你的数据，也不保证正确，这两件事要靠工程手段补。

- 模型没有"知识"，只有从训练数据里学到的模式；你的内部数据要靠 prompt 或 RAG 喂进去。
- 选型看任务、预算和生态，三家的旗舰模型价格和上下文长度的最新数字以官方页面为准。
- context window 是输入加输出一起占的空间，不是越塞满越好。
- 用户能看到结果的场景一律开 streaming；多轮对话的历史要自己维护。
- 成本估算 = token 数 × 单价；提示缓存、小模型、限制输出长度是三个最直接的省钱办法。

## LLM 的工作原理是什么？

输入 "The capital of Australia is "，模型给出每个候选词的概率，比如 "Canberra" 概率最高，"Sydney" 次之，然后按这个分布采样一个词。把它接到原文末尾，重新算下一个词，循环到出现结束 token 为止。整段"对话"就是很多次这样的预测串起来的。

听上去很笨，但训练数据和参数规模上去之后，这个机制表现出了推理、写代码、写作的能力。

作为 AI Engineer，要记住三点：

1. **它没有"知识"，只有"模式"**：它不知道今天的日期、股价、你公司的内部数据。要让它知道，就得把信息放进 prompt（这就是第 4 章的 RAG）。
2. **temperature 控制采样随机性**：低值更确定，高值更发散。事实问答、提取、分类这类任务一般用低温度；具体哪些模型允许调、默认值是多少，以官方文档为准。
3. **它不可靠**：采样有随机性，训练数据有偏差，幻觉是这套机制的结构性问题。要靠 RAG、工具、二次校验和评测兜住。

想继续往下挖，看 [Transformer 与注意力基础](/learn/ai-engineer/transformer-attention-basics)。

## Claude、GPT、Gemini 怎么选？

先说一个判断：日常任务上，几家旗舰模型的差距往往没有价格和生态的差距大。选型的第一步是给自己的任务写十几条评测用例，各家都跑一遍，别看跑分榜。

下面的价格是每百万 token 的输入/输出，来自 2026-12-18 的官方页面，改得快，用之前再点开官方页确认。

### Claude（Anthropic）

| 模型 | 模型 ID | 价格（输入/输出） | 上下文 |
|------|---------|------------------|--------|
| Fable 5.2 | `claude-fable-5-2` | $8 / $40 | 1M |
| Opus 5.5 | `claude-opus-5-5` | $4 / $20 | 1M |
| Sonnet 5.5 | `claude-sonnet-5-5` | $2 / $10 | 1M |
| Haiku 5.5 | `claude-haiku-5-5` | 起价 $0.10 / $0.50 | 1M |

四个模型最多输出 128K token。官方原话：

> "If you're unsure which model to use, start with Claude Opus 5.5 for most workloads."

Batch 请求 5 折。适合不要求实时的批处理任务。

### OpenAI

| 模型 | 模型 ID | 价格（输入/输出） |
|------|---------|------------------|
| GPT-6.3 Astra | `gpt-6.3-astra` | $8 / $40 |
| GPT-6.2 Sol | `gpt-6.2-sol` | $2 / $10 |
| GPT-6.1 Terra | `gpt-6.1-terra` | $1 / $5 |
| GPT-6 Luna | `gpt-6-luna` | $0.10 / $0.50 |

上下文 1.05M，最多输出 128K。输入超过 272K token 按长上下文价计费（例如 Astra 会变成 $16 / $60）。官方给新手的建议：

> "If you're not sure where to start, use GPT-6.3 Astra, our flagship model for complex reasoning and coding."

新项目请用 Responses API：官方写明 "While Chat Completions remains supported, Responses is recommended for all new projects."

### Gemini（Google）

| 模型 | 模型 ID | 价格（输入/输出） | 免费额度 |
|------|---------|------------------|---------|
| Gemini 4 Carbon | `gemini-4-carbon` | $4 / $20 | 无 |
| Gemini 4 Neon | `gemini-4-neon` | $3 / $15 | 无 |
| Gemini 4 Hydrogen | `gemini-4-hydrogen` | $1.50 / $7.50 | 有 |

三者上下文都是 1M。Gemini 2.5 Flash 和 2.5 Pro 已弃用，请求会被转到新模型。Gemini 官方现在默认用 Interactions API，generateContent 被标成旧接口。

### 选型怎么落地？

```
要做什么？
├── 通用 RAG / 客服 / 大多数生产场景
│   └── 先用中档模型（如 Sonnet 5.5 / GPT-6.2 Sol / Gemini 4 Neon）跑评测，够用就别上旗舰
├── 复杂代码、长链路推理
│   └── 旗舰档（Opus 5.5 / GPT-6.3 Astra / Gemini 4 Carbon）
├── 高并发的分类、提取
│   └── 小模型（Haiku 5.5 / GPT-6 Luna / Gemini 4 Hydrogen）
└── 离线批处理
    └── 看有没有 Batch 折扣（Claude 是 5 折）
```

多模型混用也很常见，比如主流程用中档模型，评测环节用另一家的旗舰当裁判，避免自己评自己。三家具体怎么选，读 [Claude、Gemini、GPT 做 Agent 怎么选](/blog/claude-gemini-gpt-for-agents)。

## Context window 是什么、怎么算？

Context window 是模型一次能"看到"的最多 token 数，包括你放进去的输入，也包括它生成的输出。超出就会报错或被截断，截哪里取决于你的实现，也是常见 bug 来源。

| 模型 | Context window |
|------|----------------|
| Claude Fable 5.2 / Opus 5.5 / Sonnet 5.5 / Haiku 5.5 | 1M（其他 Claude 模型 200K） |
| GPT-6 系列 | 1.05M |
| Gemini 4 系列 | 1M |

**实操要点**：

1. **不是塞得越满越好**：长上下文里中间部分容易被忽略，成本也线性上涨。长文档先摘要或切片，上线前用自己的数据测召回。
2. **token 数以实测为准**：中文、英文、代码的 token 密度不一样，别拿"一个字等于几个 token"的口诀估账单。API 响应里的 `usage` 字段会返回这次请求实际用了多少输入和输出 token，拿它来算。
3. **输出也占窗口**：窗口 1M 不等于你能输入 1M 再输出 1M。

长上下文、RAG 和微调怎么选，见 [RAG、长上下文、微调怎么选](/blog/rag-vs-long-context-vs-fine-tuning)。

## API 怎么用？

以 Anthropic SDK + TypeScript 为例，三家 SDK 的结构很像。

```bash
npm install @anthropic-ai/sdk
export ANTHROPIC_API_KEY=your-key
```

### 单轮调用

```typescript
import Anthropic from '@anthropic-ai/sdk';

const client = new Anthropic();

const response = await client.messages.create({
  model: 'claude-sonnet-5-5',
  max_tokens: 1024,
  messages: [
    { role: 'user', content: '用一句话解释 RAG 是什么' }
  ]
});

console.log(response.content[0].text);
console.log(response.usage); // 实际用了多少输入、输出 token
```

### 多轮对话（历史要自己维护）

```typescript
const history: Anthropic.MessageParam[] = [];

async function chat(userMsg: string) {
  history.push({ role: 'user', content: userMsg });
  const res = await client.messages.create({
    model: 'claude-sonnet-5-5',
    max_tokens: 1024,
    messages: history
  });
  const assistantMsg = res.content[0].type === 'text' ? res.content[0].text : '';
  history.push({ role: 'assistant', content: assistantMsg });
  return assistantMsg;
}

await chat('我在墨尔本');
await chat('附近有什么大学？'); // 模型靠 history 知道"附近"指墨尔本
```

常见踩坑：生产环境把 history 无限累积，请求越来越大，账单越来越高，模型还会忽略中间内容。要么保留最近 N 轮，要么每隔几轮做一次摘要再塞回去。

### Streaming（用户体验关键）

```typescript
const stream = await client.messages.stream({
  model: 'claude-sonnet-5-5',
  max_tokens: 1024,
  messages: [{ role: 'user', content: '写一篇 500 字关于 RAG 的介绍' }]
});

for await (const event of stream) {
  if (event.type === 'content_block_delta' && event.delta.type === 'text_delta') {
    process.stdout.write(event.delta.text);
  }
}
```

不开 streaming，用户要干等到整段生成完才看到第一个字。任何用户能看到结果的场景都建议开。

### System prompt（角色和行为约束）

```typescript
await client.messages.create({
  model: 'claude-sonnet-5-5',
  max_tokens: 1024,
  system: '你是匠人学院的客服助手。只回答关于课程、报名、支付的问题。其他话题礼貌拒绝。',
  messages: [{ role: 'user', content: '今天 AI 股票涨了吗？' }]
});
```

角色和边界写在 system 里，比在 user message 里写"请扮演……"稳定得多，第 3 章会展开讲。

## Token 账单怎么估？

公式：输入 token × 输入单价 + 输出 token × 输出单价。输出一般比输入贵好几倍（上面表里是 5 倍），所以限制输出长度是最直接的省钱办法。

### 一个估算例子

假设一个知识库问答，每天 1000 次查询，每次 4K 输入（其中 2K 是固定的 system prompt 和固定资料，2K 是本次检索到的内容和用户问题）加 500 输出，模型用 Sonnet 5.5（$2 / $10 每百万）。

- **不开缓存**：每次 4000 × $2 + 500 × $10 = 13,000（单位 $/百万），即 $0.013；每天 $13，一个月约 $390。
- **缓存固定的 2K 前缀**：Claude 对 Opus 5.5 和 Sonnet 5.5 的缓存读取是基础输入价的 0.05 倍，也就是 $0.10 每百万。每次 2000 × $0.10 + 2000 × $2 + 500 × $10 = 9,200（单位 $/百万），即 $0.0092；每天 $9.2，一个月约 $276，省 29% 左右。

这里假设前缀命中率接近 100%，忽略缓存写入的额外费用（5 分钟缓存写入是基础输入价的 1.25 倍，1 小时是 2 倍）。检索回来的片段每次都不同，缓存不了，所以 RAG 里能省多少，看固定前缀占多大比例。Claude 的缓存还有最小长度限制：Opus 5.5、Sonnet 5.5、Haiku 5.5 至少 512 token 才会缓存。

### 省钱三招

1. **能用小模型的别上旗舰**：先拿评测集验证小模型够不够用。
2. **固定前缀做提示缓存**：system prompt、固定的规则文档放前面，让它命中缓存。
3. **限制输出长度**：`max_tokens` 设上限，并在 prompt 里要求简洁。

生产环境的完整成本控制放在第 7 章。

## 下一步

- **先免费注册：** [注册匠人账号](https://jracademy.ai/user/sign-up?redirectTo=%2Freadiness-assessment&utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-02)，不花钱。注册后可以做 AI Engineer 面试准备度自测，每次的结果都留在账号里方便对比；30 天系列的 Day 1–3 也能直接在网页上跟着学。
- 下一章：[第 3 章 Prompt Engineering](/wiki/ai-engineer/03-prompt-engineering?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-02)，写得好的 prompt 往往比换更贵的模型更划算。
- 主下一步：去 [学习中心的 LLM API 基础](https://jracademy.ai/learn/ai-engineer/llm-api-basics?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-02)，把上面的 API 调用自己跑一遍。想先弄懂原理，也可以看 [Transformer 与注意力基础](https://jracademy.ai/learn/ai-engineer/transformer-attention-basics?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-02)。
- 次下一步：[AI Agent 开发教程](https://jracademy.ai/wiki/ai-agent-guide?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-02)，看模型怎么接工具、做成 Agent。
- 想要带着做的话：[AI Engineer 训练营](https://jracademy.ai/program-course/ai-engineer-bootcamp?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-02) 第 8 期 2027 年 1 月 17 日开班，早鸟价 AUD $3,800（2027 年 1 月 10 日截止），之后标准学费 AUD $4,600；13 周每周一节讲、一节做，围绕同一个项目做到能上线的 Agent。

## 资料来源

- Claude 模型概览：https://platform.claude.com/docs/en/about-claude/models/overview
- Claude 上下文窗口：https://platform.claude.com/docs/en/build-with-claude/context-windows
- Claude 提示缓存：https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- OpenAI 模型：https://developers.openai.com/api/docs/models
- OpenAI 价格：https://developers.openai.com/api/docs/pricing
- OpenAI 迁移到 Responses API：https://developers.openai.com/api/docs/guides/migrate-to-responses
- Gemini 模型：https://aistudio.google.com/docs/models
- Gemini 价格：https://aistudio.google.com/docs/pricing

最后核对：2026-12-18

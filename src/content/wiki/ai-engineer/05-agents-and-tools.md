---
title: "Agent 和工具调用怎么做：让 LLM 不只回答，而是去执行"
wiki: "ai-engineer"
order: 5
description: "让 LLM 去执行而不只是回答，靠的是工具调用：模型提出调用，你的代码执行并回传结果。本章讲 Tool use、Agent loop、多 Agent、MCP 和生产要解决的 5 个问题。"
---

**快速回答**

让 LLM 去“做事”，靠的是工具调用：模型只负责说“我想调用哪个工具、传什么参数”，真正执行的是你的代码，结果再作为 tool_result 回传给模型。把这一来一回放进循环里，就是 Agent。

- 模型不执行任何东西，执行权和安全边界都在你的代码里
- 多数任务先用单步工具调用，需要连续决策再上 Agent loop
- Agent loop 必须有最大步数，否则可能一直转下去
- MCP 把工具的定义和实现从各个客户端里拆出来，写一次，多处能用
- 高风险动作（删数据、转账、发邮件）放人工确认后面

## LLM 怎么从“回答”变成“执行”？

前 4 章里的 LLM 都只在“出文字”。真实产品往往要让模型去查数据库、调 API、发邮件、改文件、操作浏览器。这一章讲这套机制怎么搭。

## Tool Use / Function Calling 到底是什么？

LLM 不能直接写 SQL 查数据库（也不该）。但它可以**告诉你它想查什么**，你执行后把结果返回，它再继续生成。这个机制叫 **Tool Use**（Anthropic 叫法）或 **Function Calling**（OpenAI 叫法）。

### 一次 tool call 的完整流程

```
User: "我们公司 2025 年总营收多少？"
              │
              ▼
LLM 看完 question + 看你给它的 tool 列表，决定调用：
  query_database(sql="SELECT SUM(amount) FROM orders WHERE year=2025")
              │
              ▼
你的代码执行 SQL，拿到 result = 1250000
              │
              ▼
你把 result 塞回 LLM 作为 tool_result
              │
              ▼
LLM: "公司 2025 年总营收是 $1,250,000"
```

LLM **不直接执行 SQL**，它只生成"想调用 X 工具+这些参数"的指令。执行权在你手里——这是安全边界。

### 代码示范（Anthropic SDK）

```typescript
const tools: Anthropic.Tool[] = [{
  name: 'query_database',
  description: '执行 SQL 查询订单数据库。只允许 SELECT。',
  input_schema: {
    type: 'object',
    properties: {
      sql: { type: 'string', description: 'A SELECT-only SQL query' }
    },
    required: ['sql']
  }
}];

let response = await client.messages.create({
  model: 'claude-sonnet-5-5',
  max_tokens: 1024,
  tools,
  messages: [{ role: 'user', content: '我们 2025 年总营收？' }]
});

// 模型决定调工具
if (response.stop_reason === 'tool_use') {
  const toolBlock = response.content.find(b => b.type === 'tool_use');
  const sql = toolBlock.input.sql;
  
  // 你的代码执行（注意做安全检查）
  const result = await db.query(sql);
  
  // 把结果塞回模型继续
  const finalResp = await client.messages.create({
    model: 'claude-sonnet-5-5',
    max_tokens: 1024,
    tools,
    messages: [
      { role: 'user', content: '我们 2025 年总营收？' },
      { role: 'assistant', content: response.content },
      { role: 'user', content: [{
        type: 'tool_result',
        tool_use_id: toolBlock.id,
        content: JSON.stringify(result)
      }]}
    ]
  });
  
  console.log(finalResp.content[0].text);
}
```

⚠️ 核心安全教训：**永远在执行 tool 前做白名单 + 参数验证**。模型可能被 prompt injection 诱导生成恶意 SQL（`DROP TABLE users`）。生产代码必须：

1. 工具列表写死，不要让用户动态注入
2. SQL 工具改成"调用预定义存储过程"，不是任意 SELECT
3. 高风险动作（删数据、转账、发邮件）必须 human-in-the-loop 确认

### 各家的工具调用字段怎么对应？

写代码前先对一下字段，换模型时最容易在这里踩坑：

| | Anthropic Messages API | OpenAI Responses API |
|---|---|---|
| 模型想调工具 | `stop_reason: "tool_use"`，content 里有 tool_use 块 | 输出里有函数调用项 |
| 回传结果 | 下一条 user 消息里放 tool_result 块（带 `tool_use_id`），放在 content 数组最前面 | `{"type": "function_call_output", "call_id": ..., "output": "..."}` |
| 工具失败 | 也要回传 tool_result，并设 `is_error: true` | 把错误文本放进 output |
| 选择策略 | `tool_choice`：auto（默认）/ any / tool / none | `tool_choice`：auto（默认）/ required / 指定函数 / none |
| 并行调用 | 默认开启；关闭是在 tool_choice 对象里设 `disable_parallel_tool_use: true` | `parallel_tool_calls: false` 限制最多调 0 或 1 个 |
| 严格模式 | 工具定义上 `strict: true`，输入保证符合 JSON Schema | `strict: true`，要求 `additionalProperties: false` 且所有字段都在 required 里 |

两个容易忽略的限制：Anthropic 的 Fable 5.2、Opus 5.5、Sonnet 5.5 等模型上，`tool_choice` 设成 any 或 tool 会返回 400 错误，要强制调用工具时先查官方页面；OpenAI 新项目推荐用 Responses API，函数调用页还写明 GPT-6 Astra 等模型做工具调用需要 Responses API。Gemini 的函数调用有 auto / any / none / validated 几种模式，并支持并行和组合（链式）调用。
## 单步调用和 Agent loop 怎么选？

### Single-step（一来一回）

上面例子就是 single-step：模型决定调一个工具 → 执行 → 拿结果 → 给最终答。简单、可控，能用它解决的问题就别上 Agent。

### Multi-step（Agent loop）

模型可能调 5 个工具才能回答一个问题。比如：

```
User: "下周一的 AI 会议室还能定吗？要 10 人会议室"

Agent loop:
  1. call check_calendar_availability(date='2026-05-17')
     → 返回 5 个空闲时段
  2. call list_meeting_rooms(capacity_min=10)
     → 返回 3 个 10 人 + 房间
  3. call cross_check(timeslots, rooms)
     → 返回 "Room A 14:00-15:00 可定"
  4. call book_room(room='A', start='2026-05-17 14:00', end='15:00')
     → 返回 booking_id=xyz
  5. 生成最终回复："已预定 Room A 14:00-15:00，编号 xyz"
```

5 次 tool call 在一个对话里完成，叫 **agent loop**。代码层面就是 while loop，直到 `stop_reason !== 'tool_use'`。Anthropic 一次响应里可能带多个 tool_use 块（并行调用默认开启），下面的代码就是把它们一起执行、一起回传。

```typescript
async function runAgent(query: string) {
  const messages = [{ role: 'user', content: query }];
  let response = await client.messages.create({ /* ... */, tools, messages });
  
  while (response.stop_reason === 'tool_use') {
    messages.push({ role: 'assistant', content: response.content });
    
    const toolBlocks = response.content.filter(b => b.type === 'tool_use');
    const toolResults = await Promise.all(toolBlocks.map(async (tb) => {
      const result = await executeTools(tb.name, tb.input); // 你的执行函数
      return { type: 'tool_result', tool_use_id: tb.id, content: JSON.stringify(result) }; // 失败时加 is_error: true
    }));
    
    messages.push({ role: 'user', content: toolResults });
    response = await client.messages.create({ /* ... */, tools, messages });
  }
  
  return response.content[0].text;
}
```

## ReAct 还需要手写吗？

ReAct (Reasoning + Acting) 是 2022 年论文提出的 agent 思路，后来被很多 agent 库借鉴。

核心思想：让模型每步都先**思考 (Thought)**，再**行动 (Action)**，再**观察结果 (Observation)**：

```
Thought: 我需要先查空闲时段
Action: check_calendar_availability(date='2026-05-17')
Observation: 5 个时段...

Thought: 我现在需要找 10 人会议室
Action: list_meeting_rooms(capacity_min=10)
Observation: 3 个房间...

Thought: 现在 cross-check
...
```

现在主流的推理模型内部已经在做这件事，通常不用再手写 ReAct prompt。但**理解这个 pattern 能帮你 debug agent**：agent 卡住时，看它每一步的思考和观察，就能找到“哪里想错了”。

## 什么时候该上多 Agent？

一个 agent 同时背着太多工具和太长的上下文，容易选错工具、忘掉前面的约束。这时可以把任务拆给**几个分工明确的 agent**。先别急着拆：能用单个 agent 加几个好工具解决的，就不要上多 Agent，调试成本会翻倍。

### 场景例子

一个文档生成流程可以这样拆：

```
                    ┌──────────────┐
                    │ Coordinator  │
                    │   Agent      │
                    └──────┬───────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
  ┌──────────┐      ┌──────────┐      ┌──────────┐
  │ Research │      │ Writer   │      │ Reviewer │
  │ Agent    │      │ Agent    │      │ Agent    │
  └──────────┘      └──────────┘      └──────────┘
   找资料           写初稿            审 + 改
```

- **Coordinator** 拆任务，分配给下游
- **Research** 搜资料 + 调 RAG
- **Writer** 用资料写初稿
- **Reviewer** 检查事实 + 改格式

每个 agent 可以配不同档次的模型：检索类的用小模型，写作和审稿用更强的。小模型和大模型的价格差各家不同，以官方价格页为准（例如 [Claude 模型总览](https://platform.claude.com/docs/en/about-claude/models/overview)）。拆分后是否真的更省、更准，要用第 6 章的评测在你自己的任务上比，别凭感觉。

### 多 Agent 框架

| 框架 | 主打 | 何时用 |
|------|------|--------|
| **LangGraph** | 状态机式、可视化 | 复杂流程、需要 checkpoint |
| **CrewAI** | role-based、最易上手 | role 分工明确、demo 多 |
| **AutoGen (Microsoft)** | conversation-based | 多 agent 互相讨论 |

框架更新很快，选之前先看它的官方文档和最近的提交记录。想对比几个框架，站内有 [Agent 框架对比](/learn/ai-engineer/agent-frameworks-compare)。下面是 CrewAI 的最小写法，模型名换成你实际用的：

```python
from crewai import Agent, Task, Crew

researcher = Agent(role="researcher", goal="...", llm="<你选的模型 ID>")
writer = Agent(role="writer", goal="...", llm="<你选的模型 ID>")

research_task = Task(description="...", agent=researcher)
write_task = Task(description="...", agent=writer)

crew = Crew(agents=[researcher, writer], tasks=[research_task, write_task])
result = crew.kickoff()
```

## MCP 解决什么问题？

MCP (Model Context Protocol) 是 Anthropic 提出的开放协议，规范当前版本是 2026-07-28。它**让工具的定义和实现解耦**：以前每个客户端（Claude Code、VS Code、自己的应用）都要各写一遍工具适配，现在 server 写一次，兼容的客户端都能连。

### MCP 架构

```
┌──────────────┐         MCP protocol          ┌──────────────┐
│ MCP Client   │ ◀──────────────────────▶      │ MCP Server   │
│ (Claude /    │   list_tools / call_tool       │ (你写的)     │
│  Cursor / 你)│                                │              │
└──────────────┘                                └──────┬───────┘
                                                       │
                                                       ▼
                                                  Database / API /
                                                  Filesystem / etc.
```

### 简单例子（Python MCP server）

```python
from mcp.server import Server
from mcp.types import Tool, TextContent

server = Server("my-tools")

@server.list_tools()
async def list_tools() -> list[Tool]:
    return [Tool(
        name="get_weather",
        description="Get current weather for a city",
        inputSchema={
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"]
        }
    )]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "get_weather":
        # 真实实现
        weather = await fetch_weather(arguments["city"])
        return [TextContent(type="text", text=str(weather))]
```

写完后，MCP 兼容的客户端通过配置就能用上你的工具，不需要改客户端代码。各客户端的配置位置和写法不一样，见 [MCP 怎么接](/blog/mcp-client-setup)；第一次写 server 可以跟着 [写第一个 MCP Server](/blog/mcp-first-server-tutorial)。

### 有现成的 server 就别自己写

文件读写、数据库查询、GitHub、浏览器自动化（例如 Playwright）、HTTP 抓取都有现成的 MCP server。接第三方 server 前先看它的权限范围和维护状态：它能读写什么，你就把那部分权限交给了模型。

## 生产 Agent 必须解决哪 5 个问题？

### ① Loop 长度限制

Agent 可能无限循环（卡在 thought-action-observation 出不来）。必须设最大步数：

```typescript
const MAX_STEPS = 10;
let step = 0;
while (response.stop_reason === 'tool_use' && step < MAX_STEPS) {
  // ...
  step++;
}
if (step === MAX_STEPS) throw new Error('Agent exceeded max steps');
```

### ② Token 爆炸

每步把上一步 result 塞回 history，几步下来 history 上万 token。要么截断 history，要么把老结果 summarize。

### ③ 错误处理

工具调用失败了怎么办？两个选项：

- **告诉模型让它重试或换工具**：把错误信息塞回 tool_result，模型自己决定
- **直接 fail fast**：抛错给用户

多数场景选第一个，但要限制重试次数防止死循环。

### ④ Human-in-the-loop

高风险动作（转账、删数据、发邮件给客户）必须人工确认：

```typescript
if (toolName === 'send_email_to_customer') {
  // 不直接执行，写到任务队列等人工审批
  await taskQueue.create({
    type: 'pending_approval',
    tool: toolName,
    args: toolInput,
    user_id: ctx.userId
  });
  return { status: 'pending_human_approval' };
}
```

### ⑤ Observability

每次 tool call 必须打日志，**至少包括**：query / tool_name / tool_args / tool_result / step_index / latency / cost。出问题时能 trace 到底哪步走偏。

第 7 章有完整的 observability 方案。

## 下一步

- **先免费注册：** [注册匠人账号](https://jracademy.ai/user/sign-up?redirectTo=%2Freadiness-assessment&utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-05)，不花钱。注册后可以做 AI Engineer 面试准备度自测，每次的结果都留在账号里方便对比；30 天系列的 Day 1–3 也能直接在网页上跟着学。
- [AI Agent 开发教程：从 0 写一个能调用工具的 Agent](https://jracademy.ai/wiki/ai-agent-guide?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-05)，把本章的 loop 和工具定义跑成一个完整项目。
- **补字段细节**：[Function Calling / Tool Use 章节](https://jracademy.ai/learn/ai-engineer/function-calling-tool-use?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-05)，练工具定义和错误回传。
- **想系统做完一个能上线的 Agent**：[AI Engineer 训练营](https://jracademy.ai/program-course/ai-engineer-bootcamp?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-05) 第 8 期 2027 年 1 月 17 日开班，早鸟价 AUD $3,800（2027 年 1 月 10 日截止），之后标准学费 AUD $4,600；13 周每周一节讲、一节做，围绕同一个项目做到能上线的 Agent。

## 资料来源

- Anthropic 工具调用总览：https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- Claude 模型总览：https://platform.claude.com/docs/en/about-claude/models/overview
- OpenAI 函数调用：https://developers.openai.com/api/docs/guides/function-calling
- OpenAI 迁移到 Responses API：https://developers.openai.com/api/docs/guides/migrate-to-responses
- Gemini 函数调用：https://aistudio.google.com/docs/function-calling
- MCP 规范：https://modelcontextprotocol.io/specification/latest

最后核对：2026-12-18

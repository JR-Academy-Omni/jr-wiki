---
title: "外部集成实战：MCP Connectors、Zapier 与 API 对接"
wiki: "manus-guide"
order: 7
description: "把 Manus 接入真实工作流——Gmail、Notion、GitHub、Slack 等 MCP Connectors 配置、Zapier 多应用自动化、Manus API 编程接入，附完整实战案例"
---

Manus 自带的浏览和代码能力已经很强，但真正让它融入团队工作流的是**外部集成**——让 Manus 直接读写你们已经在用的工具，而不是靠复制粘贴传递信息。

## 什么是 MCP Connectors

MCP（Model Context Protocol）是 Anthropic 推动的开放标准，定义了 AI Agent 如何安全地连接外部工具和数据。Manus 在此基础上提供了两类连接方式：

```
Manus 集成体系
├── 预置 MCP Connectors（官方维护）
│   ├── Gmail / Google Calendar / Google Drive
│   ├── Notion / Slack / GitHub
│   ├── HubSpot / Stripe / Airtable / Shopify
│   ├── Canva / Zoom / Similarweb / Supabase
│   └── Hugging Face / Meta Ads / Instagram / ...
├── 自定义 MCP Server（你自己搭）
│   └── 适合内部系统、私有 API
└── Zapier（通过 Zapier 连接其他 5000+ 应用）
```

预置 Connectors 全部走 OAuth 2.0——Manus 不存你的密码，每个应用的权限你自己控制。

## 配置 Connector：三步搞定

以连接 Notion 为例：

```
步骤 1：选择 Connector
  Manus 设置 → Integrations → Connectors
  搜索 "Notion" → 点击 Connect

步骤 2：OAuth 认证
  跳转到 Notion 授权页
  选择哪些 Workspace 页面允许 Manus 访问
  点击 Allow Access

步骤 3：在 Prompt 里提及即可
  "读取我 Notion 里的 Q4 计划文档，
   把每个 OKR 的完成进度整理成表格"
  → Manus 自动识别需要用 Notion connector，调用对应工具
```

**关键提示**：不需要在 prompt 里写"请用 Notion connector"，Manus 会根据任务自动判断用哪个集成。

## 常用 Connector 实战场景

### Gmail + Google Calendar：会议前自动准备

```
Trigger（Automation 事件触发）：
  日历事件开始前 30 分钟

Action：
  1. 读取这个会议的 Google Calendar 事件详情
  2. 搜索 Gmail 里最近 2 周与该会议参与者的往来邮件
  3. 整理背景信息、待确认事项、上次对话结论
  4. 生成一份简洁的「会议前简报」（Markdown 格式）
  5. 发到 Slack #meetings 频道

效果：每次开会前，团队频道自动有准备材料，不用手动整理
```

### GitHub + Slack：PR 自动代码审查通知

```python
# 工作流示意（通过 Zapier 配置）
trigger = "GitHub: PR opened"
action = """
  你是高级工程师，对这个 PR 做快速审查：
  PR URL: {pr_html_url}
  
  检查项：
  - 是否有明显的安全漏洞（SQL 注入、XSS、硬编码密钥）
  - 是否有未处理的边界条件
  - 命名是否清晰
  - 是否需要添加测试
  
  输出：3-5 条审查意见（每条 1-2 句话），用 Slack 消息格式
  发到：{slack_channel}
"""
```

### HubSpot + Gmail：销售跟进自动化

```
场景：潜在客户在网站填了 Demo 申请表

Automation 触发：HubSpot → 新 Contact 创建
Action：
  1. 读取 HubSpot 里这个 Contact 的信息（公司、职位、来源）
  2. 搜索 Google 了解这家公司背景
  3. 个性化生成一封跟进邮件（提到对方公司的具体情况）
  4. 草稿保存到 Gmail（不直接发，让销售 review）
  5. Slack 通知销售：「新 Demo 申请，邮件草稿已准备好」

优点：每封跟进邮件都有针对性，而不是通用模板
```

### Notion：团队知识库 AI 助手

```
# 把 Notion 整个 Workspace 接入后，可以做的事：

task_examples = [
    "总结上个月所有会议记录里的待办事项，哪些还没有 Owner",
    "把这个竞品分析 PDF（上传附件）的关键点整理到 Notion 对应的竞品页面",
    "根据我们 Notion 里的产品 Roadmap，生成一份给投资人看的产品进展报告",
    "搜索 Notion 里所有和 '用户增长' 相关的文档，整理成一个索引页面",
]
```

## Zapier：5000+ 应用的桥梁

Manus 官方 Connector 覆盖不到的应用，通过 Zapier 接入：

```
Zapier 能连的常见应用：
  CRM：Salesforce / Pipedrive / Zoho
  项目管理：Asana / Jira / Linear / Monday.com
  电商：WooCommerce / BigCommerce
  表单：Typeform / Google Forms
  支付：PayPal / Square
  ... 以及 5000+ 个应用
```

**Zapier + Manus 双向工作方式**：

```
方向一：外部事件 → 触发 Manus 任务
  Typeform 收到新表单 → Zapier → 创建 Manus 任务 → 生成个性化报告

方向二：Manus 完成后 → 触发下游操作
  Manus 生成报告 → Zapier → 保存到 Google Drive + 发 Slack 通知 + 更新 CRM
```

Zapier 配置示例（通过 Manus 的 Zapier 集成）：

```yaml
# Zap 配置逻辑
trigger:
  app: Typeform
  event: New Entry

action_1:
  app: Manus
  event: Create Task
  task_prompt: |
    根据以下问卷回答为 {name} 生成个性化学习计划：
    当前水平：{current_level}
    目标：{goal}
    可用时间：{hours_per_week} 小时/周

action_2:
  app: Gmail
  event: Send Email
  to: "{email}"
  subject: "你的个性化学习计划来了"
  body: "{manus_output}"
```

## Manus API：编程接入

需要把 Manus 嵌入自己的产品或工作流代码里？用 **Manus API**：

```python
import requests

MANUS_API_KEY = "your_api_key"  # 从 Manus 设置页面生成

def run_manus_task(prompt: str, context_files: list = None) -> str:
    """提交任务并等待结果"""
    headers = {
        "Authorization": f"Bearer {MANUS_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # 创建任务
    response = requests.post(
        "https://api.manus.im/v1/tasks",
        headers=headers,
        json={
            "prompt": prompt,
            "files": context_files or [],
            "mode": "agent"  # 或 "chat" 用于简单问答
        }
    )
    task_id = response.json()["task_id"]
    
    # 轮询结果（实际用 webhook 更好）
    import time
    while True:
        status = requests.get(
            f"https://api.manus.im/v1/tasks/{task_id}",
            headers=headers
        ).json()
        
        if status["state"] == "completed":
            return status["output"]["text"]
        elif status["state"] == "failed":
            raise Exception(status["error"])
        
        time.sleep(5)

# 使用示例
result = run_manus_task(
    "分析这份销售数据 CSV，找出增长最快的 3 个城市",
    context_files=["sales_q4_2026.csv"]
)
print(result)
```

**实际项目推荐用 Webhook 而不是轮询**：

```python
# 创建任务时指定 webhook
requests.post(
    "https://api.manus.im/v1/tasks",
    headers=headers,
    json={
        "prompt": "...",
        "webhook_url": "https://your-server.com/manus-callback",
        "webhook_events": ["task.completed", "task.failed"]
    }
)

# 你的 webhook 处理器（Flask 示例）
@app.route("/manus-callback", methods=["POST"])
def handle_manus_webhook():
    data = request.json
    if data["event"] == "task.completed":
        output = data["task"]["output"]["text"]
        # 处理结果：存数据库、发通知、触发下一步...
    return "OK", 200
```

## 自定义 MCP Server：接私有系统

有内部数据库或私有 API，官方没有现成 Connector？自己搭 MCP Server：

```python
# 最简单的自定义 MCP Server（用 mcp Python SDK）
# pip install mcp

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

app = Server("my-internal-crm")

@app.list_tools()
async def list_tools():
    return [
        Tool(
            name="get_customer",
            description="从内部 CRM 查询客户信息",
            inputSchema={
                "type": "object",
                "properties": {
                    "customer_id": {"type": "string"}
                }
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "get_customer":
        # 调用你的内部 API
        customer = internal_crm_api.get(arguments["customer_id"])
        return [TextContent(type="text", text=str(customer))]

# 运行后，在 Manus 设置里填入 Server URL 即可
if __name__ == "__main__":
    stdio_server(app)
```

想把 MCP 协议本身弄清楚，可以翻[MCP 协议终极指南](/wiki/ai-agent-guide/section/frameworks/mcp-guide)，从头系统地看一遍。

## 集成选型指南

| 场景 | 推荐方式 |
|------|---------|
| 连接主流 SaaS（Gmail/Notion/GitHub）| 预置 MCP Connector |
| 连接小众或垂直 SaaS | Zapier |
| 嵌入自己产品的流程 | Manus API |
| 连接内部系统 / 私有数据库 | 自定义 MCP Server |
| 临时任务，不需要自动化 | 直接在 prompt 里粘贴数据 |

**核心原则**：先用预置 Connector 能搞定的就别自己搭，直接连接省去了认证和维护成本；只有官方没覆盖、或者你需要完全控制权限粒度时，才考虑自建。

## 安全注意事项

```
✅ MCP Connector 权限控制原则：
   - 只授予 Manus 完成任务的最小权限
   - 比如 GitHub 只给 read-only 而不是 write
   - Gmail 只给特定标签而不是全部邮件
   - 定期在各应用的 OAuth 管理页面 revoke 不再使用的授权

✅ Manus API Key 管理：
   - 不要把 API Key 写进代码仓库
   - 用环境变量或密钥管理服务存储
   - 生产环境和测试环境用不同的 Key

❌ 高风险操作需要人工 review：
   - Manus 草稿邮件（别让它自动发，让人先看）
   - 写入生产数据库（先写测试环境）
   - 社交媒体发帖（先预览）
```

集成接好之后，Manus 才从"你的 AI 助手"变成"团队工作流的一部分"——这是从效率工具到自动化平台的关键跨越。

Connector 会用以后，下一步是自己动手写一个。<a href="/user/sign-up?redirectTo=%2Fblog%2Fmanus-guide-07-mcp-connectors-integrations" rel="nofollow">免费注册</a>，笔记存云端，代码片段随时能翻。

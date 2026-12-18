---
title: "Manus 2.0 新架构：Cascade、Cloud Computer 与 Automations"
wiki: "manus-guide"
order: 6
description: "2026 年 9 月发布的 Manus 2.0 重构了 agent 核心——Cascade 架构、长期运行的 Cloud Computer、事件驱动的 Automations、桌面端 Manus Studio 以及 Bring-Your-Own-Key 的 Manus Flex"
---

2026 年 9 月 28 日，Manus 发布了自成立以来最大的架构升级 Manus 2.0。核心变化不是界面改版，而是底层 agent 运行方式的重构——从"单次任务执行"演进为"长期运行、事件驱动的自主 agent 平台"。

## Cascade：新 Agent 核心

Manus 2.0 的引擎叫 **Cascade**，是一个三层解耦架构：

```
┌─────────────────────────────────────────┐
│          Coordination Layer             │  ← Cascade harness
│   (任务调度 / context 管理 / 重试逻辑)    │
├─────────────────────────────────────────┤
│           Execution Layer               │  ← 浏览器 / 代码 / 文件 / API
│   (按需加载工具，不用的工具不占 context)   │
├─────────────────────────────────────────┤
│         Collaboration Layer             │  ← 2.0 新增
│   (多 agent 共享 context + 任务交接)      │
└─────────────────────────────────────────┘
```

和旧架构相比，Cascade 最大的变化是**执行层按需加载**——任务开始时只加载必要的工具，遇到需要浏览网页了再加载 Browser，需要写代码了再加载 Code Sandbox。按 Manus 官方的测试数据：

| 指标 | Manus 1.x | Manus 2.0 (Cascade) |
|------|-----------|---------------------|
| Token 消耗 | 基准 | -23.2% |
| 完成时间 | 基准 | -28.2% |
| 成本 | 基准 | -32% |

对用户的直接影响：**同样的 credits，Manus 2.0 能跑的任务量比以前多约 1/3**。

Cascade 还引入了**多 agent 协作层**：复杂任务可以拆给多个命名 agent，每个 agent 只负责自己的阶段，通过定义好的 handoff schema 传递上下文。你在界面里能看到当前是哪个 sub-agent 在跑、它产出了什么、下一步交给谁。

三层架构、多 agent 交接这些词，在[AI Agent 工程手册](/wiki/ai-agent-guide)里有更系统的梳理，读完再回头看更新会顺很多。

## Cloud Computer：长期运行的云端机器

Manus 1.x 的沙箱是"用完即销毁"的——关掉浏览器，任务状态就消失了。**Cloud Computer** 改变了这个限制：

```
传统沙箱（Manus 1.x）：
  你发任务 → Agent 跑 → 你关 Tab → 状态清空

Cloud Computer（Manus 2.0）：
  你发任务 → Agent 跑 → 你关 Tab → 任务继续在云端跑
                                   → 完成后通知你
                                   → 下次打开 Tab 状态还在
```

Cloud Computer 的典型使用场景：

```python
# 场景一：长时间数据处理
# 让 Manus 爬取 10,000 个页面并清洗数据
# 传统方式：你要开着浏览器等 2-3 小时
# Cloud Computer：发任务、关 Tab、几小时后收通知

# 场景二：24/7 自动化服务
# "每隔 1 小时检查竞品网站的定价变动"
# → 不依赖你的本地电脑，服务器持续跑

# 场景三：多人协作
# 一个 Cloud Computer 运行一个共享工作流
# 团队成员都能访问同一个运行状态
```

Cloud Computer 目前在 Pro 及以上套餐可用，按使用时长计费（官网有最新价格，credits 以外额外付费）。

## Automations：事件触发 Agent 任务

Manus 2.0 把"定时任务"升级成了"**事件驱动的 Automations**"。区别在于：

```
旧版 Scheduled Tasks：
  每天 9:00 → 执行任务 A

Automations（2.0）：
  新邮件到达 Gmail → 执行任务 B
  Slack 频道收到消息 → 执行任务 C
  Notion 文档更新 → 执行任务 D
  广告 ROI 下跌超 20% → 执行任务 E
  日历事件开始前 1 小时 → 执行任务 F
```

设置 Automation 的流程（界面操作）：

```
1. 进入 Manus 设置 → Automations → New Automation
2. 选择触发器（Trigger）：
   - Schedule（时间）：每天 / 每周 / Cron 表达式
   - Event（事件）：连接 Gmail / Slack / Notion 等
3. 定义任务（Action）：你平时怎么写 prompt，这里就怎么写
4. 保存 → Manus 在后台监听触发器
```

**实战：当有新 GitHub PR 创建时自动生成代码审查报告**

```
Trigger：GitHub webhook → PR opened
Action：
  你是资深代码审查工程师。
  
  对这个 PR 做以下分析：
  1. 读取 PR 的 diff（从 {pr_url} 获取）
  2. 检查：命名规范、安全漏洞、边界条件、测试覆盖
  3. 生成 Markdown 格式的审查意见
  4. 把结果发到 #{channel} Slack 频道

Output：直接 POST 到 Slack
```

Pro 套餐支持 20 个并发任务 + 20 个 Scheduled Tasks，足够大多数团队使用。

## Manus Studio：桌面端 + 本地文件访问

Manus 2.0 的桌面 App 更名为 **Manus Studio**，支持 macOS（Apple Silicon）和 Windows 11。

最重要的新能力是 **My Computer**——让 Manus 访问你本地指定文件夹：

```
# 配置步骤（桌面 App）：
# Settings → My Computer → 选择授权文件夹

# 授权后，Manus 可以：
# - 读取本地 .pdf / .xlsx / .docx / 代码文件
# - 把任务产出直接写入本地目录
# - 运行你本地安装的命令行工具

# 实例 prompt：
"分析我桌面 Reports 文件夹里上个月的所有销售 CSV，
 生成趋势分析报告，直接保存到同一目录。"
```

Manus Studio 还包含：
- **Video Editor 模式**：从自然语言描述生成和编辑视频
- **Game Dev 模式**：用对话方式开发 Web 小游戏（底层跑 Godot 引擎）
- **Remote Control**：手机 App 监控和管理桌面端正在跑的任务

## Manus Flex：带自己的 API Key

**Manus Flex**（2026 年 9 月 Beta 上线）解决了一个常见痛点：公司已经有 Anthropic / OpenAI / Google 的企业 API 合约，不想再单独为 Manus 付模型费。

```yaml
# Manus Flex 支持的模型提供商（Beta）
providers:
  - Anthropic (Claude 系列)
  - OpenAI (GPT 系列)
  - Google AI Studio (Gemini 系列)

# 费用分配：
# - 模型推理：走你自己的 API Key，由对应服务商计费
# - 其他功能（图像生成、视频、Cloud Computer、Web 托管）：
#   仍然消耗 Manus credits
```

适合谁：
- 已有企业 AI 预算和合约的公司
- 需要用特定模型版本（比如只能用 Claude 合规版本）
- 想对模型费用做更精细的核算

Manus Flex 目前还是 Beta，部分高级功能（如 Wide Research 的部分模式）还在适配中。

## 升级小结

| 功能 | 2.0 之前 | Manus 2.0 |
|------|---------|-----------|
| Agent 效率 | 基准 | 更快 28%、更省 32% |
| 任务持续性 | 关 Tab 就停 | Cloud Computer 持续跑 |
| 触发方式 | 仅定时 | 定时 + 事件驱动 |
| 本地文件 | 仅上传 | My Computer 双向读写 |
| 模型选择 | Manus 内置 | 可插自有 API Key |

如果你已经用 Manus 一段时间，最值得马上试的升级是 **Automations 事件触发**——把你现在手动触发的重复工作流，改成"事件发生 → 自动跑"，这才是 Manus 2.0 对效率提升最大的一块。

架构看得懂，选工具时就不容易被术语绕晕。想继续补这块基础，<a href="/user/sign-up?redirectTo=%2Fblog%2Fmanus-guide-06-manus-2-new-architecture" rel="nofollow">免费注册</a>后保存学习进度。

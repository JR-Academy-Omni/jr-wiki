---
title: "Trae 高频踩坑 & 2026 重大更新：统一平台、SOLO Pro、Max Mode"
wiki: "trae-guide"
order: 7
description: "Trae 实战最常见的 7 个坑、上下文溢出应对策略，以及 2026 年 Trae 合并 TraeWork 后的新能力"
---

用了一段时间 Trae 的开发者通常会遇到同一批问题：上下文莫名乱掉、SOLO 跑偏、MCP 连不上、AI 忽略了 rules 文件……这章把最高频的坑和应对方案整理出来，外加 2026 年 Trae 最重要的产品更新。

---

## 2026 年最重要的变化：Trae 统一平台

**2026 年 10 月，字节跳动把 TraeWork（办公 AI Agent）和 TraeCode（编程 IDE）合并成了同一个 Trae 应用**。

这意味着什么？

| 之前 | 2026 年 10 月后 |
|------|---------------|
| TraeCode：写代码 | **IDE 模式**：写代码、调试 |
| TraeWork：管任务、写文档 | **Agent 模式**：跨项目任务规划、内容创作 |
| 两个独立 App | 一个 App，随时切换 |

**Agent 模式 vs IDE 模式**：
- **IDE 模式**（原来的 TraeCode）：精细的代码编辑、调试、MCP 工具调用，Builder/SOLO/Chat 三模式继续在这里
- **Agent 模式**（原来的 TraeWork）：管理跨多个项目的任务队列，适合"让 AI 自动追踪一组任务并汇报进度"

**跨端使用**：统一后的 Trae 支持桌面端启动任务、手机端查看进度和追加指令。在等代码跑测试的时候，掏出手机给 Agent 追加"顺便把 README 也更新了"。

如果你是从旧版 TraeWork 迁移过来的，账号、对话历史都能在新版 App 里一键导入。

---

## 高频坑 #1：上下文无限膨胀，AI 开始"失忆"

**症状**：对话进行到 20-30 轮后，AI 明显开始忽略之前的上下文，重复犯已经纠正过的错误。

**原因**：每次工具调用（文件读取、终端命令、编译错误）都在消耗 token。一个典型的 Builder 任务：

```
任务描述 (1,000 tokens)
+ 读取 10 个文件 (8,000 tokens)
+ 3 次编译错误输出 (3,000 tokens)
+ 两次修改后的 diff (5,000 tokens)
= 已用 ~17,000 tokens，标准模式下 200k 窗口用了近 10%
```

**应对策略**：

1. **主动触发 Context Compaction**：在聊天面板找到「压缩上下文」按钮，把已完成的部分归纳为摘要，释放 token 空间

2. **新任务开新对话**：完成一个功能模块后，不要继续在同一对话里做下一个。上下文不延续反而更清晰

3. **用 Max Mode 处理超长任务**：Trae Pro 的 Max Mode 支持更大的上下文窗口和每次任务最多 200 轮工具调用，适合大型重构

```
// 使用场景：需要理解整个代码库再做修改时
// 在聊天框右上角切换到 Max Mode
// 注意：Max Mode 消耗 credits 更快
```

---

## 高频坑 #2：SOLO 模式跑偏，越走越歪

**症状**：SOLO 任务开始时方向对，但跑了几步后 AI 开始做与目标无关的事，或者陷入修了又改的死循环。

**根因**：没有开 Plan Mode，AI 在没有明确计划的情况下边想边做。

**开启 Plan Mode 的方法**：

```
macOS：Option + P
Windows：Alt + P
```

开启后，SOLO 会先输出一个分步计划：

```
任务：为用户登录模块添加 OAuth 支持

计划：
Step 1: 安装 next-auth 依赖
Step 2: 创建 app/api/auth/[...nextauth]/route.ts
Step 3: 配置 Google Provider 和 GitHub Provider  
Step 4: 在 middleware.ts 添加路由保护
Step 5: 更新登录页面 UI

是否确认此计划？[确认 / 修改 Step 3 / 重新规划]
```

你可以在确认前调整步骤顺序、删掉某步、或让 AI 重新规划。这个确认环节是避免跑偏的关键。

**中途纠偏**：SOLO 运行时发现跑偏了，不用 Kill 任务。在聊天框直接追加指令——SOLO 会把新指令插入当前计划：

```
等等，Step 4 应该在 Step 2 之后，别用 middleware，
改用 Server Component 里直接检查 session
```

---

## 高频坑 #3：MCP 连接失败或红灯不亮

**症状**：在 Settings → MCP 里添加了 server，但状态一直是红色或 undefined。

**排查步骤**：

```bash
# 1. 确认 MCP server 本体能正常运行
npx @modelcontextprotocol/server-filesystem /tmp/test

# 2. 检查 .trae/mcp.json 语法（JSON 不能有注释！）
cat .trae/mcp.json | python3 -m json.tool

# 3. 重启 Trae 后再检查状态（Settings 里的 Reload 按钮有时不够）
```

`.trae/mcp.json` 正确格式：

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/Users/你的用户名/Projects"
      ]
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_xxxx"
      }
    }
  }
}
```

**常见错误**：
- `args` 里的路径用了 `~`（Trae 不展开 `~`，必须写绝对路径）
- 忘记 `-y` flag 导致 npx 卡在交互确认
- `env` 里的 token 没有对应权限（GitHub token 需要 `repo` 和 `read:org` scope）

---

## 高频坑 #4：Rules 文件被 AI 忽略

**症状**：写了 `.trae/rules/architecture.md`，但 AI 生成代码时仍然用 `.then()` 而不是 `async/await`。

**原因**：Rules 文件必须在对话里**主动引用**，Trae 不会自动加载所有 rules。

```
// 错误：只是把 rules 放在目录里，不引用
"帮我重构这个函数"

// 正确：用 # 显式引用
"#architecture #development 帮我重构 #File:lib/auth.ts，
注意不要用 .then() 链式调用"
```

**批量引用技巧**：如果每次都要打 `#architecture #development`，在 `.trae/rules/` 下建一个汇总文件：

```markdown
// .trae/rules/all.md
@import architecture.md
@import development.md
@import design.md
```

然后每次只需要 `#all` 一个引用。

---

## 高频坑 #5：Builder Mode 把本来好的代码删掉了

**症状**：让 Builder 添加新功能，结果它把另一个完全无关的函数也顺手改了。

**应对方法**：

1. **范围限定**：用 `#File` 只给它看需要改的文件，不要用 `#Workspace`

2. **明确告知不要碰什么**：

```
#File:app/components/TaskCard.tsx
只在这个组件里加一个删除按钮，
不要改 handleUpdate 函数，不要动 CSS 类名，
只在 return 的 JSX 末尾加一个删除按钮和对应的 handleDelete 函数
```

3. **DiffView 部分接受**：生成后，对每个被修改的文件单独审查，只接受你想要的改动

---

## 高频坑 #6：没有跨会话记忆，每次都要重新解释项目

**现状**：Trae 目前没有类似 Cursor 那样的全局 Memory 功能，每个新对话都是白板。

**工程化解决方案**：把项目背景写进 rules 文件，每次开新对话时引用：

```markdown
// .trae/rules/project-context.md
# 项目背景
这是 JR Academy 的学员作业提交系统：
- 技术栈：Next.js 14 + Prisma + PostgreSQL + Redis
- 部署：Vercel（前端）+ Railway（数据库）
- 认证：NextAuth.js with Google Provider
- 现有用户：约 2,000 名在读学员

# 已知限制
- Railway 免费版有连接数限制（max 20 connections），Prisma 必须开启连接池
- Vercel serverless function 超时限制 10s，长任务需要 Vercel Functions Pro

# 当前阶段
正在开发第三期：批量作业评分功能
```

新对话开始时：

```
#project-context 继续开发批量评分功能，
今天要做的是……
```

---

## 高频坑 #7：Pro 计划的 credits 耗尽

**症状**：月初用得很爽，月底 SOLO 开不了，Builder 也变慢了。

**省 credits 的配置**：

```
日常代码问答、解释错误 → Chat Mode（消耗最少）
中等任务、单文件重构 → Builder Mode（标准）
跨文件大任务、新功能开发 → Builder with SOLO Plan Mode（适量）
大型重构、完整功能模块 → Max Mode（计划好再开，不要乱试）
```

**OpenRouter 作为备用模型源**：Trae v3.x 在 SOLO Mode 的设置里加入了 OpenRouter 作为模型提供商选项，可以接入 Mistral、Llama 等开源模型降低成本（实验性功能，稳定性不如官方模型）：

```
Settings → AI Services → Add Provider → OpenRouter
填入你的 OpenRouter API Key
在 SOLO Mode 设置里选择对应模型
```

---

## 一句话总结

Trae 的核心竞争力——免费 Claude Sonnet + 低门槛——2026 年依然成立，但要用出生产力，配置工作不能省：`.trae/rules/` 是你的 AI 记忆，`.traeignore` 是你的性能开关，Plan Mode 是你的防跑偏保险。把这三件事做好，大部分坑自然就绕开了。

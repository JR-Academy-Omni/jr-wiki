---
title: "Trae 实战全流程：从需求到上线，一套可复用的开发 SOP"
wiki: "trae-guide"
order: 6
description: "用 Trae 完整跑完一个 Next.js 全栈项目：上下文管理、.trae 配置、自定义 Agent、DiffView 审查、Vercel 部署"
---

新手用 Trae 最常犯的错：把它当 ChatGPT 用——把整个需求一次性糊进去，然后祈祷 AI 不出错。这一章给你一套可复用的 SOP，让 Trae 真正跑起一个完整的生产项目。

![Trae Builder Mode 实战](https://img.youtube.com/vi/FLJSndDR3gA/maxresdefault.jpg)

## 项目目标

用 Trae Builder Mode 搭一个 **任务追踪 Web App**：
- Next.js 14 App Router + TypeScript
- Tailwind CSS 样式
- 本地 SQLite + Prisma ORM
- 增删改查 + 状态切换
- 一键 Vercel 部署

---

## Step 1：先配好 `.trae/`，再开始写代码

很多人跳过这步，导致 AI 每次都要猜你的技术栈和代码风格。正确做法是在项目根目录建好 `.trae/` 文件夹。

### `.trae/rules/architecture.md` — 告诉 AI 你的技术决策

```markdown
# 技术栈
- Next.js 14 App Router（不用 Pages Router）
- TypeScript strict mode
- Tailwind CSS（禁止 styled-components 或 CSS modules）
- Prisma + SQLite（开发），Prisma + PostgreSQL（生产）

# 目录约定
- components/ — 纯 UI 组件，无业务逻辑
- app/api/ — API Route Handlers
- lib/ — 数据库操作和工具函数
- types/ — 全局类型定义

# 代码风格
- 函数组件 + hooks，禁止类组件
- async/await，禁止 .then() 链式调用
- 每个文件只导出一个默认组件
```

### `.trae/rules/development.md` — 工作流规范

```markdown
# 开发规范
- 每次只修改一个功能模块
- 新增 API 路由必须同时写 TypeScript 类型
- 数据库 schema 变更必须生成 migration 文件
- 用 Zod 做接口参数校验
```

### `.traeignore` — 排除不需要索引的目录

```
node_modules/
.next/
dist/
prisma/migrations/
*.sqlite
*.log
coverage/
```

这份配置能把 Trae 的索引量减少 60% 以上，避免上下文被 `node_modules` 污染。

---

## Step 2：分阶段拆解任务，不要一次性全提交

错误示范：
> "帮我做一个任务追踪 app，要有登录、任务增删改查、统计图表……"

AI 会开始乱生成，改了前端忘了后端，改了后端又把前端搞坏。

正确做法——把工作分成 4 个对话阶段：

| 阶段 | 目标 | 触发规则 |
|------|------|---------|
| 1. Schema | 定义 Prisma 数据模型 | `#architecture` |
| 2. API | 写 CRUD Route Handlers | `#architecture #development` |
| 3. UI | 写界面组件 | `#architecture` |
| 4. 集成 | 连接前后端 + 测试 | `#development` |

在 Trae 聊天框里，用 `#rulename` 引入对应规则：

```
#architecture 帮我设计 Task 和 User 的 Prisma schema，
Task 需要有 title、description、status（todo/in_progress/done）、
priority（low/medium/high）、dueDate 和关联的 userId
```

---

## Step 3：用 `#File` 和 `#Folder` 精准控制上下文

Trae 提供四种上下文范围选择符：

| 选择符 | 范围 | 适用场景 |
|--------|------|---------|
| `#File` | 单个文件 | 修改某个组件或函数 |
| `#Folder` | 整个目录 | 重构一个模块 |
| `#Workspace` | 整个项目 | 全局搜索 / 架构理解 |
| `#Doc` | 外部文档链接 | 引入最新 API 文档 |

实战举例：修改 API 路由时，只给它看 `app/api/tasks/` 下的文件，而不是整个项目：

```
#Folder:app/api/tasks 
现在 PUT /api/tasks/[id] 没有更新 updatedAt 字段，帮我补上，
同时用 Zod 校验 body 的 status 字段只能是 "todo" | "in_progress" | "done"
```

这样 AI 不会跑去动其他文件，改动范围可控。

---

## Step 4：Builder Mode 生成代码后必须 DiffView 审查

Builder Mode 会一次性修改多个文件。生成完别急着运行——先点击每个改动文件，查看 DiffView：

**审查清单**：
- [ ] 新增了哪些 import？有没有引入不认识的包？
- [ ] 类型定义对不对？有没有 `any` 偷跑进来？
- [ ] 有没有删掉本来好用的逻辑？
- [ ] 数据库查询有没有漏掉 `await`？

实际案例：Builder 在生成 Prisma 查询时，经常会写出这样的代码：

```typescript
// Builder 生成的（有问题）
const tasks = prisma.task.findMany({
  where: { userId: session.user.id }
})
// 漏了 await！tasks 是 Promise 对象

// 正确写法
const tasks = await prisma.task.findMany({
  where: { userId: session.user.id }
})
```

发现问题直接在 DiffView 里选择"部分接受"或"拒绝这个文件的改动"，不用回滚整个任务。

---

## Step 5：自定义 Agent 分工

Trae 支持创建专用的自定义 Agent，把重复性工作自动化。在 `.trae/agents/` 下新建配置：

```json
// .trae/agents/code-reviewer.json
{
  "name": "CodeReviewer",
  "description": "专注代码质量审查",
  "instructions": "审查代码时检查：1) TypeScript 类型完整性 2) 未处理的 async/await 3) SQL 注入风险 4) 缺少的错误边界处理。给出具体改动建议，不要泛泛而谈。",
  "model": "claude-sonnet-4-5"
}
```

在聊天里用 `@CodeReviewer` 触发：

```
@CodeReviewer 审查一下 #File:lib/db.ts，重点看事务处理有没有问题
```

---

## Step 6：一键部署到 Vercel

代码跑通后，Trae 的 Builder Mode 内置了 Vercel 部署按钮：

1. 在 Builder 面板底部点 **Deploy to Vercel**
2. 授权 Vercel 账号（首次需要）
3. 配置环境变量：`DATABASE_URL`、`NEXTAUTH_SECRET` 等
4. 点击 **Deploy**，等待 2-3 分钟

**常见部署失败原因**：
- SQLite 在 Vercel 无服务器环境里不工作 → 换 Vercel Postgres 或 Neon
- 忘记把 `.env.local` 里的变量添加到 Vercel 环境变量 → 在 Vercel 控制台手动补充
- Prisma Client 没有在 `postinstall` 里 generate → 在 `package.json` 加 `"postinstall": "prisma generate"`

---

## 完整 SOP 总结

```
1. 建 .trae/rules/*.md → 告诉 AI 你的技术规范
2. 建 .traeignore → 排除 node_modules 等噪声
3. 按功能模块分阶段开对话，每次聚焦一件事
4. 用 #File / #Folder 精准限定上下文范围
5. 每次 Builder 生成后 DiffView 审查，部分接受
6. 复杂任务用自定义 Agent 分工
7. 本地跑通后一键 Vercel 部署
```

走完这套流程，一个 Next.js CRUD 应用从零到部署大概需要 2-3 小时，而且改动可追溯、可回滚。

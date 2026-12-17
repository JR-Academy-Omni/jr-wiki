---
title: "Watch Mode：在 IDE 里写 AI 注释，让 Aider 自动改代码"
wiki: "aider-guide"
order: 6
description: "Aider --watch-files 的正确用法、AI 注释语法（AI / AI! / AI?）、多文件协作编辑、和 VS Code / Vim 的联动实战"
---

## 什么是 Watch Mode

Aider 的 Watch Mode（`--watch-files`）让你**不需要切换窗口**就能触发 AI 修改代码——你在自己的编辑器（VS Code、Vim、Zed 等）里写一行注释，保存，Aider 自动检测到并执行。

这和第 4 章提到的"命令行对话式"工作流形成互补：Watch Mode 更适合**知道要改哪里**的场景，你直接在上下文里标注意图，AI 拿到最精准的信息。

## 启动 Watch Mode

```bash
# 启动时加 --watch-files
aider --watch-files --model sonnet
```

Aider 启动后会监听整个仓库里所有文件的变化。你在编辑器里保存文件，它就会扫描是否有新的 AI 注释。

## AI 注释语法

Watch Mode 的核心是**三种 AI 注释标记**，支持 `#`、`//`、`--` 等所有主流注释风格：

| 标记 | 作用 |
|------|------|
| `AI` | 只标记，不触发。收集多处注释后统一执行 |
| `AI!` | 触发执行——Aider 收集所有 AI 注释并**修改代码** |
| `AI?` | 触发执行——Aider 收集所有 AI 注释并**回答问题**，不修改代码 |

> 大小写不敏感：`ai`、`ai!`、`ai?` 均有效。

### 示例一：单行修改（最常用）

在 Python 文件里：

```python
def calculate_discount(price, rate):
    return price * rate  # AI! 改成：先校验 rate 必须在 0-1 之间，超出范围抛 ValueError
```

保存文件 → Aider 自动检测到 `AI!` → 修改函数 → 自动 git commit → 移除 AI 注释。

### 示例二：只问不改（`AI?`）

```typescript
// 这个函数的时间复杂度是多少？有没有更优化的写法？AI?
function findDuplicates(arr: number[]): number[] {
  return arr.filter((item, index) => arr.indexOf(item) !== index);
}
```

Aider 分析代码后在终端里回答，**不修改文件**。

### 示例三：多处注释 + 一次触发

用 `AI`（不带感叹号）标记多个地方，最后用一个 `AI!` 一次性触发：

```python
# AI 把这个接口加上速率限制
@app.route("/api/search")
def search():
    ...

# AI 这里需要加上认证中间件
@app.route("/api/admin")
def admin():
    ...

# AI! 执行以上所有修改，保持代码风格一致
```

Aider 看到 `AI!` 后，会把**所有带 `AI` 标记的注释**一起打包发给 LLM，一次性处理所有修改。

## 跨文件协作

Watch Mode 对多文件修改特别有用。你可以在不同文件里分别放 `AI` 注释，最后在任意文件里放 `AI!` 触发：

```python
# src/models/user.py
class User:
    # AI 给 User 模型增加 last_login 字段（datetime，可空）
    pass
```

```python
# src/services/auth.py
def login(username, password):
    # AI 登录成功后更新 user.last_login
    pass
```

```python
# src/api/auth_routes.py
# AI! 执行以上两处修改，确保数据库迁移文件也同步生成
```

Aider 会收集三个文件里的所有注释，把相关文件加入上下文，统一分析后修改。

## VS Code 推荐配置

在 VS Code 里使用 Watch Mode 的最佳姿势：

1. **分屏布局**：左侧 VS Code 编辑器，右侧 Terminal 跑 Aider
2. **自动保存**：开启 `files.autoSave: "afterDelay"`，改完注释不用手动 Ctrl+S
3. **Git Lens 或 Source Control**：实时查看 Aider 自动生成的 commit

```json
// .vscode/settings.json（建议加入项目）
{
  "files.autoSave": "afterDelay",
  "files.autoSaveDelay": 1000
}
```

## Watch Mode 和命令行模式的选择

| 场景 | 推荐模式 |
|------|----------|
| 知道要改哪行，意图很具体 | Watch Mode（`AI!` 注释） |
| 需要多轮对话确认方案 | 命令行 `/ask` + `/code` |
| 大型重构，跨 10+ 文件 | Architect Mode（第 4 章） |
| 只想快速问个问题 | Watch Mode（`AI?` 注释） |
| 添加新文件、新模块 | 命令行（先 `/add` 新文件） |

## 常见问题

**Q: Aider 没有检测到我的注释怎么办？**

确认启动时用了 `--watch-files`（不是 `--watch`，那个标志无效）。另外确认注释里的 `AI`/`AI!` 是完整独立的词，不是 `TRAIN` 这种包含 AI 字母的单词。

**Q: AI 注释被改掉了但结果不对，怎么回滚？**

Aider 每次修改都会自动 git commit，直接 `git revert HEAD` 或在 Aider 里输入 `/undo` 即可。

**Q: 可以在 `.gitignore` 的文件里写 AI 注释吗？**

Watch Mode 只监听 git 追踪的文件。未追踪（untracked）或在 `.gitignore` 里的文件不会被扫描。先 `git add` 再写注释。

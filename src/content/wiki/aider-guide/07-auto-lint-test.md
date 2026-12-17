---
title: "自动 Lint/Test 循环：让 Aider 发现错误、修复错误、再验证"
wiki: "aider-guide"
order: 7
description: "配置 --lint-cmd 和 --test-cmd、开启 auto-test 自动修 Bug 循环、TDD 工作流、格式化器误报处理、.aider.conf.yml 完整配置模板"
---

## 为什么要接 Lint 和 Test

Aider 修改代码后，你最怕的是：AI 把语法写错了但你没发现，或者改了一个地方导致其他测试挂了。

Aider 的 Lint/Test 自动循环解决这个问题：**每次 AI 改完代码，立刻跑 lint 和 test，如果失败，把错误日志直接喂回 AI 让它自己修，直到通过为止。**

## 配置方式

### 命令行参数

```bash
# 接 pytest（Python）
aider --test-cmd "pytest tests/" --auto-test --model sonnet

# 接 flake8 + black 双重 lint
aider --lint-cmd "flake8 ." --model sonnet

# 同时开两个
aider --lint-cmd "eslint src/" --test-cmd "npm test" --auto-test --model sonnet
```

### `.aider.conf.yml` 持久化配置（推荐）

在项目根目录创建 `.aider.conf.yml`，这样每次启动不用重复输入参数：

```yaml
# .aider.conf.yml
model: sonnet
weak-model: haiku

# Lint 配置
lint-cmd: "flake8 --max-line-length=100 ."
auto-lint: true          # 默认就是 true，可以不写

# Test 配置
test-cmd: "pytest tests/ -x --tb=short"
auto-test: true          # 默认是 false，必须显式开启

# 其他推荐配置
map-tokens: 2048
auto-commits: true
```

## 核心行为

### Auto-Lint（默认开启）

Aider 内置多语言 lint，默认在每次编辑后自动 lint 修改过的文件（`auto-lint: true`）。

- Lint 失败 → Aider 把错误内容喂给 LLM → LLM 修复 → 再次 lint → 通过后 commit
- 整个循环**无需人工介入**

也可以用自定义 linter 覆盖内置行为：

```bash
# Python：用 ruff（比 flake8 快 10-100x）
aider --lint-cmd "ruff check ."

# TypeScript：用 tsc + eslint
aider --lint-cmd "tsc --noEmit && eslint src/"

# Go
aider --lint-cmd "go vet ./..."
```

### Auto-Test（默认关闭，需手动开启）

```yaml
# 必须在配置里显式写 auto-test: true，或命令行加 --auto-test
auto-test: true
test-cmd: "pytest tests/ -x"
```

行为：Aider 修完代码 → 自动跑 `test-cmd` → 如果返回非零退出码且有错误输出 → 把错误喂给 LLM 修复 → 循环直到测试全绿。

## TDD 工作流：先写测试，让 Aider 实现

这是 Aider 最强的工作模式之一——用测试驱动 AI 写实现：

```bash
aider --test-cmd "pytest tests/test_payment.py -x" --auto-test --model sonnet
```

**步骤：**

1. 自己写失败的测试（只写测试，不写实现）：

```python
# tests/test_payment.py
def test_calculate_refund_partial():
    order = Order(total=100.0, items=[Item("shirt", 30.0), Item("shoes", 70.0)])
    refund = calculate_refund(order, return_items=["shirt"])
    assert refund == 30.0

def test_calculate_refund_full():
    order = Order(total=100.0, items=[Item("shirt", 30.0)])
    refund = calculate_refund(order, return_items=["shirt"])
    assert refund == 100.0
```

2. 在 Aider 里：

```bash
> /add src/payment/refund.py tests/test_payment.py
> 实现 calculate_refund 函数，让所有测试通过
```

3. Aider 写实现 → 自动跑测试 → 如果失败自动修 → 直到全绿 → 自动 commit。

整个过程你只需要描述**意图**（测试），不需要指导 AI 怎么实现。

## 处理格式化器误报

如果你用 Black（Python）或 Prettier（JS）这类格式化器，它们在格式化文件后会退出非零代码——这会让 Aider 误以为 lint 失败，触发不必要的修复循环。

**解决方案：写一个 wrapper 脚本运行两次格式化器**，第二次通过说明没有真正的问题：

```bash
#!/bin/bash
# lint-wrapper.sh
black "$@"      # 第一次：格式化（可能非零退出）
black --check "$@"  # 第二次：只检查（如果已格式化，返回 0；有真正问题返回 1）
```

```yaml
# .aider.conf.yml
lint-cmd: "./lint-wrapper.sh ."
```

这样真正的语法错误会被第二次检查捕获，格式化本身不会误触 auto-fix 循环。

## 在 CI/CD 中用 Aider 非交互跑

Aider 支持非交互模式，可以接入 GitHub Actions 自动修复 lint 错误：

```yaml
# .github/workflows/aider-lint-fix.yml
name: Auto-fix lint errors
on:
  pull_request:
    types: [opened, synchronize]

jobs:
  autofix:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install Aider
        run: pip install aider-chat
      - name: Run lint fix
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: |
          aider \
            --lint-cmd "flake8 ." \
            --lint \
            --yes-always \
            --model sonnet \
            --message "修复所有 lint 错误，不改变功能逻辑"
      - name: Commit fixes
        run: |
          git config user.name "aider-bot"
          git config user.email "bot@example.com"
          git add -A && git diff --staged --quiet || git commit -m "fix: auto lint fixes"
          git push
```

> **注意**：`--lint` 标志让 Aider 在修复后退出，不进入交互模式。`--yes-always` 跳过所有确认提示。

## 完整配置模板

适合中大型 Python 项目的 `.aider.conf.yml`：

```yaml
# 模型配置
model: claude-sonnet-5-5
weak-model: claude-haiku-5-5
architect: false

# Lint（Python 项目）
lint-cmd: "ruff check --fix . && ruff format --check ."
auto-lint: true

# 测试
test-cmd: "pytest tests/ -x --tb=short -q"
auto-test: true

# 上下文
map-tokens: 2048
map-refresh: auto

# Git
auto-commits: true
attribute-co-authored-by: true  # commit 里注明 AI 协作

# 交互
suggest-shell-commands: true
multiline: false
```

## 小结

| 功能 | 配置键 | 默认值 | 建议 |
|------|--------|--------|------|
| 自定义 Linter | `lint-cmd` | 内置 | 换成 ruff（Python）或 eslint（JS） |
| 自动 Lint | `auto-lint` | `true` | 保持默认 |
| 测试命令 | `test-cmd` | 无 | 配上项目的测试命令 |
| 自动 Test | `auto-test` | `false` | **手动开启** |

把 `test-cmd` + `auto-test: true` 加进 `.aider.conf.yml` 是提升 Aider 可靠性的最高性价比配置——只需 3 行，就能让 AI 在每次修改后自我验证。

---
title: "规格驱动开发（SDD）是什么？让智能体照着规格写代码"
wiki: "harness-engineering"
order: 50
description: "规格驱动开发先写清要什么、怎么算对，再让智能体计划、拆任务、写代码、对照验收。附 spec-kit 命令、一页规格模板和不该用的场合。"
---

你跟智能体说“做个预约功能”，它做出来了，能跑，可惜不是你要的：你以为一个时段只能约一个人，它以为随便约。你改口，它改代码；改到第五轮，谁也说不清现在的规矩是什么了。

规格驱动开发（Spec-Driven Development，简称 SDD）的办法是：动手写代码之前，先写一份规格，说清要什么、怎么算对。智能体照着它干活，你也照着它验收。规矩写在文件里，就不用靠聊天记录回忆。

## SDD 到底是什么

先打个预防针：这个词还没有统一定义。Thoughtworks 的 Birgitta Böckeler 在 2025 年 10 月[看过三个自称 SDD 的工具](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)后，发现大家说的不是一回事，大致能分三档：

| 档位 | 做法 | 规格的寿命 |
|---|---|---|
| 规格先行 | 先写规格再开工 | 这次任务 |
| 规格锚定 | 做完还留着，跟着功能改 | 功能的一生 |
| 规格即源码 | 人只改规格，不碰代码 | 一直是主文件 |

对大多数人来说，从第一档开始就够了。等你发现同一个功能被改了好几轮，每次都要重新解释一遍规矩，再考虑把规格长期留下来维护。

## 五步怎么走

常见的走法从上到下五步：规格（要什么、怎么算对），计划（用什么做），任务（切成小块），写代码，最后对照规格验收。

<!-- fig:50-spec -->
<figure class="hxf"><style>
.hxf{margin:28px 0;padding:16px 12px;border:1px solid var(--jc-hairline,#efe8da);border-radius:20px;background:var(--jc-canvas,#fffef7);color:var(--jc-ink,#1f1b2d)}
.hxf svg{display:block;width:100%;max-width:560px;height:auto;margin:0 auto}
.hxf svg text{font-family:inherit;fill:var(--jc-ink,#1f1b2d)}
.hxf .s{fill:var(--jc-slate,#6b6478)}
.hxf .b{font-weight:650}
.hxf .plain{fill:var(--jc-canvas-pure,#fff);stroke:var(--jc-slate,#6b6478)}
.hxf .coral{fill:var(--jc-wash-coral,#ffefe9);stroke:var(--jc-coral,#ff7a66)}
.hxf .sky{fill:var(--jc-wash-sky,#e8f2ff);stroke:var(--jc-sky,#5daeff)}
.hxf .mint{fill:var(--jc-wash-mint,#dcf6ec);stroke:var(--jc-mint,#3dd9a9)}
.hxf .sun{fill:var(--jc-wash-sunshine,#fff7d6);stroke:var(--jc-sunshine,#ffd43b)}
.hxf .dash{fill:none;stroke:var(--jc-slate,#6b6478);stroke-dasharray:5 5}
.hxf .f-coral{fill:var(--jc-coral,#ff7a66)}.hxf .f-sky{fill:var(--jc-sky,#5daeff)}.hxf .f-mint{fill:var(--jc-mint,#3dd9a9)}.hxf .f-sun{fill:var(--jc-sunshine,#ffd43b)}.hxf .f-line{fill:var(--jc-hairline,#efe8da)}
.hxf .ln{fill:none;stroke:var(--jc-slate,#6b6478);stroke-width:1.8;stroke-linecap:round}
.hxf .hd{fill:var(--jc-slate,#6b6478)}
.hxf figcaption{max-width:560px;margin:0 auto;padding-top:12px;font-size:13px;line-height:1.7;color:var(--jc-slate,#6b6478)}
.hxf-t{position:relative;display:flex;flex-wrap:wrap;gap:8px;margin:0 auto 14px;max-width:560px}
.hxf-t>input{position:absolute;opacity:0;width:1px;height:1px}
.hxf-t>label{padding:9px 14px;border:1px solid var(--jc-slate,#6b6478);border-radius:999px;font-size:14px;line-height:1.4;cursor:pointer;background:var(--jc-canvas-pure,#fff)}
.hxf-t>input:checked+label{background:var(--jc-ink,#1f1b2d);color:var(--jc-canvas-pure,#fff);border-color:var(--jc-ink,#1f1b2d)}
.hxf-t>input:focus-visible+label{outline:3px solid var(--jc-focus,#2563d6);outline-offset:2px}
.hxf-p{display:none;flex-basis:100%;order:9;margin-top:6px}
.hxf-p>.n{margin:10px 0 0;font-size:14px;line-height:1.75}
@media(max-width:600px){.hxf{margin:28px -14px;padding:14px 6px}.hxf figcaption,.hxf-p>.n,.hxf-t{padding-left:8px;padding-right:8px}.hxf-p{margin-left:-8px;margin-right:-8px}}
.hxf-t>input:nth-of-type(1):checked~.hxf-p:nth-of-type(1){display:block}
.hxf-t>input:nth-of-type(2):checked~.hxf-p:nth-of-type(2){display:block}
.hxf-t>input:nth-of-type(3):checked~.hxf-p:nth-of-type(3){display:block}
.hxf-t>input:nth-of-type(4):checked~.hxf-p:nth-of-type(4){display:block}
.hxf-t>input:nth-of-type(5):checked~.hxf-p:nth-of-type(5){display:block}
.hxf-t>input:nth-of-type(6):checked~.hxf-p:nth-of-type(6){display:block}
.hxf-t>input:nth-of-type(7):checked~.hxf-p:nth-of-type(7){display:block}
.hxf-t>input:nth-of-type(8):checked~.hxf-p:nth-of-type(8){display:block}
</style><svg viewBox="0 0 360 366" role="img" aria-label="规格、计划、任务、写代码、对照规格验收，验收发现规格错了就先回去改规格"><rect x="14" y="8" width="270" height="54" rx="12" class="coral" stroke-width="1.6"/><text x="149" y="30.79" font-size="14" text-anchor="middle" class="b">规格</text><text x="149" y="49.29" font-size="13.5" text-anchor="middle" class="s">要什么，怎么算对</text><path d="M149 62L149 74" class="ln"/><path d="M149 80L144.0 72.0L154.0 72.0Z" class="hd"/><rect x="14" y="80" width="270" height="54" rx="12" class="plain" stroke-width="1.6"/><text x="149" y="102.79" font-size="14" text-anchor="middle" class="b">计划</text><text x="149" y="121.29" font-size="13.5" text-anchor="middle" class="s">这次用什么做</text><path d="M149 134L149 146" class="ln"/><path d="M149 152L144.0 144.0L154.0 144.0Z" class="hd"/><rect x="14" y="152" width="270" height="54" rx="12" class="plain" stroke-width="1.6"/><text x="149" y="174.79" font-size="14" text-anchor="middle" class="b">任务</text><text x="149" y="193.29" font-size="13.5" text-anchor="middle" class="s">切成一小块一小块</text><path d="M149 206L149 218" class="ln"/><path d="M149 224L144.0 216.0L154.0 216.0Z" class="hd"/><rect x="14" y="224" width="270" height="54" rx="12" class="plain" stroke-width="1.6"/><text x="149" y="246.79" font-size="14" text-anchor="middle" class="b">写代码</text><text x="149" y="265.29" font-size="13.5" text-anchor="middle" class="s">一次做一块</text><path d="M149 278L149 290" class="ln"/><path d="M149 296L144.0 288.0L154.0 288.0Z" class="hd"/><rect x="14" y="296" width="270" height="54" rx="12" class="mint" stroke-width="1.6"/><text x="149" y="318.79" font-size="14" text-anchor="middle" class="b">对照规格验收</text><text x="149" y="337.29" font-size="13.5" text-anchor="middle" class="s">逐条拿出证据</text><path d="M284 323L318 323L318 35L290 35" class="ln" stroke-dasharray="5 5"/><path d="M284 35L292.0 30.0L292.0 40.0Z" class="hd"/><text x="338" y="116" font-size="13.5" text-anchor="middle" class="s">规</text><text x="338" y="135" font-size="13.5" text-anchor="middle" class="s">格</text><text x="338" y="154" font-size="13.5" text-anchor="middle" class="s">错</text><text x="338" y="173" font-size="13.5" text-anchor="middle" class="s">了</text><text x="338" y="192" font-size="13.5" text-anchor="middle" class="s">先</text><text x="338" y="211" font-size="13.5" text-anchor="middle" class="s">改</text><text x="338" y="230" font-size="13.5" text-anchor="middle" class="s">规</text><text x="338" y="249" font-size="13.5" text-anchor="middle" class="s">格</text></svg><figcaption>虚线是最容易漏的一步：规格写错了，先改规格，再改代码。</figcaption></figure>

图里那条从验收回到规格的虚线别忽略。验收时发现规格本身写错了，比如漏了“取消预约后时段要放出来”，先改规格，再改代码。顺序反过来，规格很快就成了一份过期文件，下一个会话读到它还会照旧的做。

这套东西也是 harness（模型外面那一整层）的一部分：规格告诉智能体往哪走，验收告诉它走到没有。

## 它和计划文件有什么区别

你可能已经在用[计划文件和任务清单](/wiki/harness-engineering/10-agent-planning-todo)了。两者有重叠，分工可以这么记：规格回答“要什么”，换个技术栈它基本不变；计划回答“这次怎么做”，做完就完成使命了。

分开写有个实在的好处。Anthropic 在一篇[长任务 harness 设计文章](https://www.anthropic.com/engineering/harness-design-long-running-apps)里说，他们让负责规划的智能体把产品规格停在交付物和大方向技术设计上，担心的是细节一开始写错，会一路错到实现里。

## 用 spec-kit 走一遍

GitHub 的开源工具 [spec-kit](https://github.com/github/spec-kit) 把这几步做成了现成流程。需要 Python 3.11 以上、`uv` 和一个它支持的编码智能体。在终端安装并建项目，README 用的是 GitHub Copilot：

```bash
uv tool install specify-cli
specify init my-project --integration copilot
cd my-project
```

然后打开智能体，在对话框里（注意不是终端）一条一条跑，每一步看过结果再走下一步：

```text
/speckit-constitution Create principles focused on code quality,
  testing, and maintainability.
/speckit-specify Build a photo organizer with albums grouped by date
  and a tile preview of each album.
/speckit-plan Use Vite with vanilla JavaScript. Keep images local
  and store metadata in SQLite.
/speckit-tasks
/speckit-implement
/speckit-converge
```

这里为了手机好读折了行，实际输入时一条命令写成一行。`constitution` 是整个项目的原则，建一次就行；后面几步每个功能走一遍。README 说实现和 `converge` 要反复跑，直到它报告 `Converged`。

用别的智能体，命令写法可能不同，按它的文档换。截至 2026 年 12 月的 README 就是这套写法，我们没有实际跑过。

## 不装工具也能做

一个 Markdown 文件就能开始。照抄这一页，存成 `docs/specs/booking.md`：

```markdown
# 规格：课程时段预约

## 要解决什么
学员现在靠私信约时间，经常撞车。

## 谁能做什么
- 学员：看空闲时段，预约，取消
- 老师：开放和关闭时段

## 规则
- 一个时段只能被一人预约
- 开始前 24 小时内不能自行取消
- 取消后时段重新开放

## 怎么算对
- [ ] 两人同时约同一时段，只有一人成功
- [ ] 取消后别人能立刻看到并预约
- [ ] 距开始不足 24 小时，取消按钮不可用

## 不做
- 不做支付
- 不做日历同步

## 还没定
- 老师临时关闭已被预约的时段怎么处理
```

“怎么算对”里的每一条都要能测。“体验流畅”没法验收，“只有一人成功”可以。“还没定”这一栏也很要紧，空着不写，智能体就替你定了。

规格写不出来怎么办？让它采访你。Claude Code 的[最佳实践](https://code.claude.com/docs/en/best-practices)给的做法是让它提问到能写出 `SPEC.md`，再开一个新会话照着实现，上下文干净，手里又有书面的完成标准。写完还可以让子智能体拿着规格审改动，只报影响正确性的缺口。验收方法展开讲在[让智能体自己发现错误](/wiki/harness-engineering/18-feedback-loops-tests)。

## 验收时拿什么对

写完代码别急着问“做好了吗”，它多半回你好了。换个问法：让它按“怎么算对”逐条给证据，每条写明跑了什么、看到了什么。没有证据的那条，按没做算。

拿上面的预约规格来说，第一条“两人同时约同一时段，只有一人成功”，证据应该是一个并发测试和它的运行结果。只在页面上点一次预约成功，证明不了这一条。第三条“不足 24 小时不能取消”，要看它有没有分别试过 23 小时和 25 小时两种情况，接口直接调用时是不是也拦得住，因为按钮变灰不等于后端拒绝。

对不上的地方分三种处理：

- **代码错了**：改代码，重跑这一条。
- **规格漏了**：补进规格，再让它改代码和测试。
- **规格和现实冲突**：比如老师确实需要临时关掉已被预约的时段。这要人拍板，别让智能体自己圆过去。

每次改规格都和代码放在同一个提交里，审查的人一眼能看到规矩变了什么。

## 有哪些冷水要泼

Böckeler 那篇文章提了几个很实在的疑问，值得先听完再决定。

**杀鸡用牛刀。** 她让 Kiro 修一个小 bug，需求文档拆出了 4 个用户故事、16 条验收标准。

**审 Markdown 比审代码还累。** 她用 spec-kit 时生成的文件又多又重复，她说自己宁可直接审代码。

**写了不等于照做。** 即使有模板和清单，她仍经常看到智能体不按指令走，比如把描述现有类的笔记当成新需求，又生成了一遍。

她还担心一次写一大份设计，和小步迭代的经验相冲突。她对规格先行本身是肯定的，疑问主要在流程太重、定义太散。

## 什么时候别用

- 改文案、修一个明确的小 bug：直接说清现象和修好的样子就行。
- 你还在探索要做什么：先做个粗版本看看，想清楚再写。
- 一次性脚本：用完就扔，规格没人读第二遍。

值得用的场合：规则多、边界容易扯不清、要跨好几个会话，或者好几个人要对同一件事达成一致。

常见误区是把“很长的提示词”当规格。规格要能放进仓库、能被别人审、能改。OpenAI 在 [harness engineering 文章](https://openai.com/index/harness-engineering/)里说得很直接：智能体运行时读不到的东西，对它等于不存在。仓库怎么摆见[代码库怎么改，智能体才好干活](/wiki/harness-engineering/20-agent-friendly-codebase)。

## 今天就能做的一件事

挑手上下一个小功能，只写“规则”“怎么算对”和“还没定”三节，十分钟的事。写的时候卡住的地方，正是智能体本来会瞎猜的地方。

想继续学怎么和智能体配合做项目，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F50-spec-driven-development)一个匠人账号，可以保存进度，接着看免费的 AI 工程师学习内容。顺手也能看看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [spec-kit](https://github.com/github/spec-kit)：安装方法和 SDD 各步命令。
- [Understanding Spec-Driven-Development](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)：三种档位和对现有工具的疑问。
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices)：让智能体采访你写规格，再对照规格审查。
- [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)：规格写到多细的取舍。
- [Harness engineering](https://openai.com/index/harness-engineering/)：把知识和计划放进仓库。

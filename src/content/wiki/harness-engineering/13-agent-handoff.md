---
title: "智能体换班怎么交接？进度文件和交接模板"
wiki: "harness-engineering"
order: 13
description: "上下文快满或要换会话时，交接文件该写哪七栏，怎么从 git 和日志生成，下一班开工前查什么，以及交给真人接手时的写法。附好坏对比和模板。"
---

新会话一开，你发现智能体又在研究上一班早就试过、而且行不通的那个办法。上一班知道它不行，可惜没告诉任何人。它下班了，记忆也跟着下班了。

交接文件要回答接班者的几个问题：要做什么、做到哪了、哪些是验证过的、下一步干什么、哪条路别再走。写给一个聪明但完全没参与过的人，就对了。进程崩了怎么恢复是另一件事，见[长任务和断点恢复](/wiki/harness-engineering/12-long-running-agents)，这篇只管写什么。

## 压缩和“重置加交接”有什么不同

聊得太久，上下文快装不下了，常见的应对有两种。

**压缩**是把前面的对话总结成摘要，同一个会话接着干。**重置加交接**是整段清空，开一个全新的智能体，靠一份交接文件接上。

Anthropic 在一篇[长任务设计文章](https://www.anthropic.com/engineering/harness-design-long-running-apps)里讲了取舍：压缩保住了连续性，但智能体拿不到干净的开局。他们观察到某些模型在感觉上下文快到头时会急着收尾，压缩后这个倾向可能还在。重置能给一张白纸，代价是交接文件必须装下足够的状态，编排也更复杂。

日常用压缩往往够了。要跨天、换机器、换人、换工具时，交接文件省不掉，因为压缩摘要只活在那个会话里。

压缩时丢什么也值得知道。截至 2026 年 12 月的 [Claude Code 文档](https://code.claude.com/docs/en/context-window)写明，项目根目录的 `CLAUDE.md` 会从磁盘重新加载；带路径条件的规则和子目录里的 `CLAUDE.md`，会跟着对话被总结掉，之后按需再载入。只在聊天里说过的要求，能留下多少全看摘要。压缩的几种做法见[上下文管理](/wiki/harness-engineering/05-context-management-compaction)。

## 什么时候动笔

等上下文快满了才写，往往太晚：智能体这时候记得最乱，进程也可能说断就断。比较稳的节奏是小步更新：

- 每做完并验证一项，改一次“已完成”和“下一步”
- 发现一条路走不通，马上记进“试过不行的”
- 做了一个会影响后面的选择，当场写理由
- 停下来等人回复之前，整份过一遍

这样最后收尾只是补几行。就算会话突然没了，文件也只落后一小步。

同时开着几条线的话，一条线一个交接文件，文件名带上任务名，比如 `HANDOFF-export.md`。几个任务挤在一份里，接班的很容易挑错“下一步”。

## 交接文件写哪七栏

照抄，存成仓库里的 `HANDOFF.md`：

```markdown
# 交接

## 1. 目标和边界
订单列表支持导出 CSV。不换表格组件。

## 2. 已完成（附验证方式）
- 导出接口：接口测试通过，提交 <提交号>

## 3. 做到一半
- 前端按钮已放上，点击还没接接口
- 有未提交改动：src/pages/Orders.tsx

## 4. 下一步（按顺序）
1. 接按钮点击，处理下载
2. 端到端点一遍，核对行数

## 5. 做过的决定
- 同步返回文件。理由：数据量小，不值得上后台任务

## 6. 试过不行的
- 前端拼 CSV：分页只拿得到当前页，已放弃

## 7. 怎么启动和检查
- 启动：<启动命令>
- 冒烟检查：<命令>，预期看到 <结果>
```

第 6 栏最容易被漏掉，偏偏最省时间。没有它，接班的会满怀信心地重走一遍死胡同。

第 2 栏要带证据。只写“已完成”，下一班只能选择信或者全部重查。附上跑过哪条检查、对应哪个提交，它就能放心往下走。功能清单怎么标通过状态，见[计划和任务清单](/wiki/harness-engineering/10-agent-planning-todo)。

## 从记录里生成，别靠回忆

到了会话末尾，上下文往往又长又乱，让智能体凭印象总结，容易把“打算做”写成“做了”。让它先查事实再动笔：

```bash
git status --short          # 还有什么没提交
git diff --stat             # 改了哪些文件
git log --oneline -15       # 最近做了什么
```

再加上最后一次测试的实际输出。提示词可以这么写：

```text
更新 HANDOFF.md。先运行 git status、git diff --stat、
git log --oneline -15 和测试命令。
“已完成”只写有命令输出或提交号能证明的事项。
没验证过的放进“做到一半”，并注明没验证。
```

Anthropic 的[长任务做法](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)就是进度文件配 git 历史：每个会话结束时提交代码、更新进度，下一个会话开场先读这两样。

想让交接不靠自觉，可以挂一个收工检查：文件没更新就不让结束。写法见[钩子怎么用](/wiki/harness-engineering/17-agent-hooks)。

<!-- fig:13-handoff -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-handoff" id="hxf-handoff-1" checked><label for="hxf-handoff-1">接不住的</label><input type="radio" name="hxf-handoff" id="hxf-handoff-2"><label for="hxf-handoff-2">接得住的</label><div class="hxf-p"><svg viewBox="0 0 360 156" role="img" aria-label="含糊的交接，下一班得重新摸索"><rect x="14" y="10" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="32.86" font-size="13.5" text-anchor="middle" class="b">“登录功能基本做完了”</text><rect x="14" y="54" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="76.86" font-size="13.5" text-anchor="middle" class="b">“有个测试偶尔不过，应该没事”</text><rect x="14" y="98" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="120.86" font-size="13.5" text-anchor="middle" class="b">“接下来把剩下的做掉”</text></svg><p class="n">哪些做完了、哪个测试、剩下什么，全靠下一班猜。它会花很多时间重新查一遍。</p></div><div class="hxf-p"><svg viewBox="0 0 360 288" role="img" aria-label="具体的交接，下一班读完就能动手"><rect x="14" y="10" width="332" height="36" rx="10" class="sky" stroke-width="1.6"/><text x="180" y="32.86" font-size="13.5" text-anchor="middle" class="b">目标：邮箱登录，验收见清单第 1 到 4 项</text><rect x="14" y="54" width="332" height="36" rx="10" class="mint" stroke-width="1.6"/><text x="180" y="76.86" font-size="13.5" text-anchor="middle" class="b">已通过：1、2 项，提交 a1b2c3</text><rect x="14" y="98" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="120.86" font-size="13.5" text-anchor="middle" class="b">没过：第 3 项，过期链接返回 500</text><rect x="14" y="142" width="332" height="36" rx="10" class="sun" stroke-width="1.6"/><text x="180" y="164.86" font-size="13.5" text-anchor="middle" class="b">试过：改时区，没用，已撤回</text><rect x="14" y="186" width="332" height="36" rx="10" class="sun" stroke-width="1.6"/><text x="180" y="208.86" font-size="13.5" text-anchor="middle" class="b">别动：旧的手机登录接口</text><rect x="14" y="230" width="332" height="36" rx="10" class="mint" stroke-width="1.6"/><text x="180" y="252.86" font-size="13.5" text-anchor="middle" class="b">下一步：先跑 test_expired_link</text></svg><p class="n">每一条都能核对。下一班先跑那个测试，看到同样的报错，就说明接上了。</p></div></div><figcaption>同一个进度，两种交接写法。</figcaption></figure>

图里是同一个进度的两种写法，点一下就能切换。第一种读着顺，接班的却一句都没法核对；第二种每行都能拿命令或提交号去查，第一步该跑什么也写明了。

## 下一班先别急着写代码

交接文件是上一班的说法，现场才是事实。开工顺序建议这样：

1. 确认当前目录和分支
2. 读交接文件、git 日志、任务清单
3. 启动项目，跑一遍冒烟检查（几条最基本的功能还通不通）
4. 现场和文件对不上，先修或先记下来
5. 挑一项开工

冒烟检查不用大而全，挑最能说明“东西没坏”的两三条，写成一个脚本最省事。比如 Web 项目，查服务起得来、健康检查接口返回正常、核心页面打得开。跑一次应该只要一两分钟，太慢就会被跳过。

如果第 3 步就发现交接写的和现场不一样，比如文件说测试通过、现在却是红的，让智能体把差异写进交接文件，注明什么时候、跑什么命令看到的。别让它默默改掉测试继续往前冲。

Anthropic 的做法里，编码智能体每次都会先确认基本功能能用，再碰新功能。这样上一班留下的暗伤，不会被埋在新改动下面。

## 好交接和坏交接长什么样

| 坏写法 | 好写法 |
|---|---|
| 基本做完了 | 接口测试通过，按钮未接 |
| 修了一些问题 | 修了中文列名乱码 |
| 测试没问题 | 单测过，端到端没跑 |
| 继续优化 | 下一步：接按钮点击 |

坏写法的共同点是接班的人拿着它什么也做不了。检验办法：把文件发给一个没参与的同事，对方能不能说出第一步该敲什么命令。

也别走另一个极端，把整个聊天过程贴进去。Anthropic 谈[上下文工程](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)时建议调压缩提示词要先保证关键信息不漏，再删多余的。交接文件也可以这么改：第一版宁可多一点，看下一班哪些没用上，再砍。

## 交给真人接手时怎么写

人和智能体需要的东西差不多，但人更没耐心。把最要紧的放最前面：

```text
结论：导出接口可用，前端按钮未接，不能发布。
需要你决定：超过一万行时是报错还是分批？
风险：导出接口还没加权限校验。
怎么验证：<命令>
细节见 HANDOFF.md
```

“需要你决定”单独拎出来。埋在第三段中间的问题，多半没人回。

## 什么时候不用交接文件

一个会话能做完、做完就合并的小任务，提交信息写清楚就够了。硬写七栏，维护它的功夫比任务还大。

另外两个坑：只追加不清理，几周后新会话光读历史就读掉一大截上下文，过时内容该删就删，历史留给 git；一直重复的规矩写在交接文件里，应该挪进项目说明文件。OpenAI 在他们的[实践文章](https://openai.com/index/harness-engineering/)里强调，计划、进度和决策记录要进仓库版本管理，让智能体不依赖外部背景就能接上。

## 今天就能做的一件事

现在手上那个做到一半的任务，让智能体按上面的七栏写一份交接，然后开个新会话只给它这份文件。它问出来的第一个问题，就是你模板里缺的那一行。

这套写法值得练熟。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F13-agent-handoff)后可以记录自己学到哪一节，也能继续看免费的 AI 工程师课程内容，相当于给自己也留了份进度文件。整体顺序可参考 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：进度文件加 git 历史的接班方式。
- [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)：压缩和重置的区别与代价。
- [Claude Code context window](https://code.claude.com/docs/en/context-window)：压缩后哪些内容会重新加载。
- [Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：摘要该保什么，结构化笔记怎么用。
- [Harness engineering](https://openai.com/index/harness-engineering/)：进度和决策记录进仓库的做法。

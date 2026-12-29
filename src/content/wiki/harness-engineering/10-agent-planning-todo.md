---
title: "智能体怎么做规划？计划文件和任务清单的写法"
wiki: "harness-engineering"
order: 10
description: "什么任务值得先写计划，计划里该有哪几项，任务清单为什么用 JSON 并且一开始全标未通过，以及模型变强后哪些规划步骤该拆掉。附可照抄的模板。"
---

你让智能体“给后台加个导出功能”，它二话不说就开干。半小时后你回来，发现它顺手重构了三个文件，换了个表格库，导出按钮倒是还没接上。这事不全怪它：它手里只有一句话，剩下的全靠猜。

智能体做规划，靠的是两样落在文件里的东西：一份**计划**，写清目标、边界和怎么算完成；一份**任务清单**，记录做到哪了。它动手前读，做完一步改一次。聊天记录会被压缩、会被清空，文件还在。负责安排读写这些文件的，就是 harness（模型外面那一整层代码、规则和工具）。

## 什么任务需要先写计划

改个错别字还要先交一份方案，那是给自己找罪受。拿不准的时候，看任务有没有下面这些特征：

- 要改好几个文件，或者你自己也说不清要改哪几个
- 有两种以上合理的做法，选错了返工很贵
- 一次会话做不完，中途要换班
- 做完没法一眼看出对不对

一条都不沾，直接让它做。沾了一条以上，先让它只看不改。

不少工具自带这个开关。拿 Claude Code 来说，[计划模式](https://code.claude.com/docs/en/permission-modes)会让它先读代码、跑命令摸情况、写出方案，你批准了再动手。用 `claude --permission-mode plan` 启动就行，会话中按 `Shift+Tab` 也能切进去。有个细节要留神：截至 2026 年 12 月的官方文档写明，它自带的文件编辑工具在批准前通常会被拦住，但规划阶段跑的 shell 命令仍然可能改到文件。所以别把计划模式当保险箱。

你连自己要什么都没想清楚？可以反过来，让它采访你。官方的[最佳实践](https://code.claude.com/docs/en/best-practices)给的做法是让 Claude 一直提问，问到能写出一份规格文件，然后开一个新会话照着做。新会话脑子干净，手里又有书面的验收标准。

## 计划里写什么

别写成几十页的方案，六项够用了。

| 项 | 回答的问题 | 漏掉会怎样 |
|---|---|---|
| 目标 | 做完后谁能干什么 | 做偏了也不知道 |
| 范围 | 这次动哪些地方 | 越改越大 |
| 不做什么 | 哪些先别碰 | 顺手重构 |
| 验收 | 跑什么算过 | 自称完成 |
| 步骤 | 先后顺序 | 一口气全做 |
| 决策记录 | 为什么这么选 | 下一班推翻重来 |

“不做什么”最容易省，也最值钱。“这次不换表格库”这一行字，能省掉你一晚上的回滚。

照抄这个模板，存成仓库里的一个文件，比如 `docs/plans/export-orders.md`：

```markdown
# 计划：订单列表支持导出 CSV

## 目标
运营在订单页点一下，拿到当前筛选结果的 CSV。

## 范围
- 订单列表页加导出按钮
- 后端加一个导出接口

## 不做
- 不做 Excel 格式
- 不换表格组件，不改现有筛选逻辑

## 验收
- [ ] 导出行数和页面筛选总数一致
- [ ] 中文列名用表格软件打开不乱码
- [ ] 现有测试全部通过

## 步骤
1. 写导出接口和它的测试
2. 接前端按钮
3. 端到端点一遍

## 决策记录
- 同步返回文件，不做后台任务。理由：目前数据量小。
  数据量涨上来要重新评估。
```

计划写多细？细到能验收就行，别替它把代码先写一遍。Anthropic 在一篇[长任务 harness 设计文章](https://www.anthropic.com/engineering/harness-design-long-running-apps)里提到，他们让负责规划的智能体只定交付什么和大方向的技术设计，理由是担心细节一开始写错，错误会一路传到实现里。

计划放哪儿也有讲究。OpenAI 在他们的 [harness engineering 文章](https://openai.com/index/harness-engineering/)里说，小改动用轻量的临时计划，复杂工作写成带进度和决策记录的执行计划，提交进仓库。原因很实在：智能体运行时看不到的东西，对它来说等于不存在。躺在聊天记录和你脑子里的决定，它一概不知道。仓库里还该放什么，可以看[怎么把代码库改得适合智能体](/wiki/harness-engineering/20-agent-friendly-codebase)。

## 任务清单为什么用 JSON

计划讲方向，清单记进度。Anthropic 做[长任务实验](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)时碰到两个毛病：智能体想一口气做完整个应用，做到一半上下文用光；或者后来的会话看了看，觉得已经做得差不多了，直接宣布收工。

他们的办法是让第一个会话把需求拆成一份功能清单，每一项都带验收步骤，并且**全部标成未通过**。后面的会话一次只挑一项做，测过了才把 `passes` 改成 `true`。在他们复刻聊天网站的那个任务里，这份清单超过 200 项。

格式选了 JSON。他们试下来发现，比起 Markdown，模型不太容易乱改或整个覆盖 JSON 文件。照着这个结构写：

```json
[
  {
    "id": "export-01",
    "description": "导出当前筛选结果为 CSV",
    "steps": [
      "打开订单页，选状态为已支付",
      "点导出按钮",
      "核对文件行数和页面总数"
    ],
    "passes": false
  }
]
```

再在提示词里写死一条：只许改 `passes` 字段，不许删条目、不许改验收步骤。不然它可能发现，让测试变简单比让功能变对要省力得多。提示词只是请求，想真正拦住，得靠[钩子这类一定会执行的检查](/wiki/harness-engineering/17-agent-hooks)。

<!-- fig:10-plan -->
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
</style><svg viewBox="0 0 360 330" role="img" aria-label="计划文件管方向，任务清单管进度，每做完一步先验证再打勾，情况变了回去改计划"><rect x="14" y="8" width="332" height="74" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="31.9" font-size="15" text-anchor="middle" class="b">计划文件</text><text x="180" y="50.4" font-size="13.5" text-anchor="middle" class="s">目标、不做什么、怎么算完成</text><text x="180" y="68.9" font-size="13.5" text-anchor="middle" class="s">决定过的事和原因</text><path d="M180 82L180 98" class="ln"/><path d="M180 104L175.0 96.0L185.0 96.0Z" class="hd"/><rect x="14" y="104" width="77" height="56" rx="12" class="mint" stroke-width="1.6"/><text x="52.5" y="127.79" font-size="14" text-anchor="middle" class="b">建表</text><text x="52.5" y="146.29" font-size="13.5" text-anchor="middle" class="s">已通过</text><rect x="99" y="104" width="77" height="56" rx="12" class="coral" stroke-width="1.6"/><text x="137.5" y="127.79" font-size="14" text-anchor="middle" class="b">写接口</text><text x="137.5" y="146.29" font-size="13.5" text-anchor="middle" class="s">进行中</text><rect x="184" y="104" width="77" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="222.5" y="127.79" font-size="14" text-anchor="middle" class="b">接页面</text><text x="222.5" y="146.29" font-size="13.5" text-anchor="middle" class="s">未通过</text><rect x="269" y="104" width="77" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="307.5" y="127.79" font-size="14" text-anchor="middle" class="b">补文档</text><text x="307.5" y="146.29" font-size="13.5" text-anchor="middle" class="s">未通过</text><path d="M137 160L137 178" class="ln"/><path d="M137 184L132.0 176.0L142.0 176.0Z" class="hd"/><rect x="14" y="184" width="332" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="204.79" font-size="14" text-anchor="middle" class="b">做完一项先验证</text><text x="180" y="223.29" font-size="13.5" text-anchor="middle" class="s">跑测试或打开页面，通过才改状态</text><path d="M100 234L100 256" class="ln"/><path d="M100 262L95.0 254.0L105.0 254.0Z" class="hd"/><path d="M260 234L260 256" class="ln"/><path d="M260 262L255.0 254.0L265.0 254.0Z" class="hd"/><rect x="14" y="262" width="160" height="58" rx="12" class="mint" stroke-width="1.6"/><text x="94" y="286.79" font-size="14" text-anchor="middle" class="b">通过</text><text x="94" y="305.29" font-size="13.5" text-anchor="middle" class="s">提交，做下一项</text><rect x="186" y="262" width="160" height="58" rx="12" class="sun" stroke-width="1.6"/><text x="266" y="286.79" font-size="14" text-anchor="middle" class="b">发现计划不对</text><text x="266" y="305.29" font-size="13.5" text-anchor="middle" class="s">先改计划再动手</text></svg><figcaption>计划管方向，清单管进度。一次只有一项在进行，打勾之前先验证。</figcaption></figure>

日常跑起来就像图里这样转圈：读一眼计划和清单，挑一项动手，验过了改状态，再回头读。每转一圈，它都被提醒一次自己是来干嘛的。

## 反复重写 todo 有什么用

智能体跑久了会走神。前面几十步都在折腾一个依赖报错，它可能就忘了最初是来做导出功能的。

Manus 团队分享过一个[很朴素的招](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)：处理复杂任务时，让智能体建一个 `todo.md`，做一步更新一步。他们说自家一个典型任务平均要调用大约 50 次工具，链条很长。不停重写清单，等于把总目标一遍遍抄到上下文的最末尾，也就是模型当下最留意的位置。很像你出门前嘴里念叨“钥匙、钱包、手机”。

这招占的是上下文，清单要短。已完成的项留个勾就行，细节写进进度文件。上下文怎么省着用，见[压缩、清理和卸载怎么选](/wiki/harness-engineering/05-context-management-compaction)。

## 模型变强了，规划还要这么重吗

要定期复查。上面那篇设计文章里有个现成的例子。早先的版本用 Opus 4.5，需要把构建切成一段一段的冲刺（sprint），一段做一个功能，模型才不会散架。换到 Opus 4.6 后，作者把分段整个去掉了，规划和评审两个角色保留。

保留规划角色也有原因：没有它的时候，模型拿到一句话就开写，做出来的功能明显偏少。

你可以学这个拆法：一次只拿掉一样，跑同一批任务看结果。作者提到，一开始他大刀砍掉一堆，反而分不清到底哪个部件在起作用。

## 常见的几个误区

**计划写完就锁进抽屉。** 做着做着发现接口设计有问题，计划不改，下一个会话照着旧的做，白干。发现变了就改文件，顺手在决策记录里写一句为什么。

**清单项太大。** “完成订单模块”没法验收。一项应该小到一个会话能做完、能测完。

**卡住了还死守原计划。** LangChain 在[改进编码智能体的记录](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)里说，智能体认定一个方案后容易钻牛角尖，有些轨迹里对同一条走不通的路小修小改了 10 次以上。他们加了个机制，同一个文件改太多次就提醒它换思路。更多这类毛病放在[常见失败模式排查](/wiki/harness-engineering/25-agent-failure-modes)里。

**什么都要先规划。** 一行能改完的事，计划比改动还长，你审计划花的时间比审代码还多。

## 今天就能做的一件事

挑一个你本来打算直接丢给智能体的任务，先花五分钟写“不做什么”和“验收”两节，再让它动手。跑完看看它越界了没有，这两节下次直接复用。

想接着学的话，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F10-agent-planning-todo)匠人账号，保存学习进度，继续看免费的 AI 工程师学习内容。还不确定先学什么，翻一下 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：功能清单怎么写、为什么一次只做一项。
- [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)：规划角色的取舍，以及模型升级后怎么拆结构。
- [Harness engineering](https://openai.com/index/harness-engineering/)：执行计划和决策记录怎么进仓库。
- [Context Engineering for AI Agents](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)：反复重写 todo 的理由。
- [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes)：计划模式怎么开、拦得住什么。

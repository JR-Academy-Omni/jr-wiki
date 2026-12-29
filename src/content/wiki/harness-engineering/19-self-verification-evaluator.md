---
title: "智能体说“做完了”能信吗？自查和评审智能体"
wiki: "harness-engineering"
order: 19
description: "智能体给自己打分往往偏松。按收工清单、确定性验收、独立评审三档来设计验收，附评审提示词模板、硬门槛写法，以及什么时候评审纯属多余。"
---

智能体回你一句“功能已实现，测试通过”，语气很笃定。你点开页面，按钮按了没反应。它倒也没存心骗你，多半是把代码重读了一遍，觉得挺顺，就收工了。

所以答案是：可以当线索，别当结论。“做完了”要靠它以外的东西来确认。LangChain 在[改进自家编码智能体](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)时发现，最常见的失败正是这个：写完方案，重读自己的代码，觉得没问题，停了。Anthropic 在[长任务实验](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)里也观察到，没有明确要求时，Claude 容易在没做好端到端测试的情况下把功能标成完成。

## 为什么自己查自己会偏松

写代码的和验收的是同一个模型、同一段上下文。它刚花了半小时论证这样写是对的，回头审自己，自然看什么都合理。

Anthropic 的一篇[应用开发 harness 文章](https://www.anthropic.com/engineering/harness-design-long-running-apps)说得很直白：让智能体评价自己的成果，它们倾向于自信地夸，哪怕人一看就知道质量平平。设计这类主观任务尤其明显，可就算任务有明确对错，判断失误也还是会有。

按成本从低到高，验收可以分三档。

<!-- fig:19-verify -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-verify" id="hxf-verify-1" checked><label for="hxf-verify-1">自己检查</label><input type="radio" name="hxf-verify" id="hxf-verify-2"><label for="hxf-verify-2">程序验收</label><input type="radio" name="hxf-verify" id="hxf-verify-3"><label for="hxf-verify-3">别人评审</label><div class="hxf-p"><svg viewBox="0 0 360 196" role="img" aria-label="智能体对照清单自查"><rect x="14" y="8" width="332" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="27.79" font-size="14" text-anchor="middle" class="b">做完了</text><text x="180" y="46.29" font-size="13.5" text-anchor="middle" class="s">先别急着交</text><path d="M180 56L180 64" class="ln"/><path d="M180 70L175.0 62.0L185.0 62.0Z" class="hd"/><rect x="14" y="70" width="332" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="89.79" font-size="14" text-anchor="middle" class="b">对照原始要求过一遍</text><text x="180" y="108.29" font-size="13.5" text-anchor="middle" class="s">清单由 harness 塞给它</text><path d="M180 118L180 126" class="ln"/><path d="M180 132L175.0 124.0L185.0 124.0Z" class="hd"/><rect x="14" y="132" width="332" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="151.79" font-size="14" text-anchor="middle" class="b">还是它自己打分</text><text x="180" y="170.29" font-size="13.5" text-anchor="middle" class="s">容易觉得自己做得不错</text></svg><p class="n">成本最低，能抓到漏做的事。自己给自己打分会偏松，只适合小任务。</p></div><div class="hxf-p"><svg viewBox="0 0 360 196" role="img" aria-label="由测试决定能不能结束"><rect x="14" y="8" width="332" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="27.79" font-size="14" text-anchor="middle" class="b">做完了</text><text x="180" y="46.29" font-size="13.5" text-anchor="middle" class="s">先别急着交</text><path d="M180 56L180 64" class="ln"/><path d="M180 70L175.0 62.0L185.0 62.0Z" class="hd"/><rect x="14" y="70" width="332" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="89.79" font-size="14" text-anchor="middle" class="b">跑测试、类型检查、构建</text><text x="180" y="108.29" font-size="13.5" text-anchor="middle" class="s">由程序判断，不讲情面</text><path d="M180 118L180 126" class="ln"/><path d="M180 132L175.0 124.0L185.0 124.0Z" class="hd"/><rect x="14" y="132" width="332" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="151.79" font-size="14" text-anchor="middle" class="b">没过就带着报错重做</text><text x="180" y="170.29" font-size="13.5" text-anchor="middle" class="s">过了才结束</text></svg><p class="n">有明确对错的事都该走这条。测试得先靠得住，而且不能让它改测试。</p></div><div class="hxf-p"><svg viewBox="0 0 360 196" role="img" aria-label="另一个智能体拿证据评审"><rect x="14" y="8" width="332" height="48" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="27.79" font-size="14" text-anchor="middle" class="b">做完了</text><text x="180" y="46.29" font-size="13.5" text-anchor="middle" class="s">交给另一个智能体</text><path d="M180 56L180 64" class="ln"/><path d="M180 70L175.0 62.0L185.0 62.0Z" class="hd"/><rect x="14" y="70" width="332" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="89.79" font-size="14" text-anchor="middle" class="b">真的打开页面操作</text><text x="180" y="108.29" font-size="13.5" text-anchor="middle" class="s">每条标准都要给证据</text><path d="M180 118L180 126" class="ln"/><path d="M180 132L175.0 124.0L185.0 124.0Z" class="hd"/><rect x="14" y="132" width="332" height="48" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="151.79" font-size="14" text-anchor="middle" class="b">低于门槛就打回</text><text x="180" y="170.29" font-size="13.5" text-anchor="middle" class="s">说清哪里不行、怎么重现</text></svg><p class="n">适合没有标准答案的部分，比如设计和体验。更慢更贵，评审自己也要校准。</p></div></div><figcaption>三种验收，从便宜到贵。大部分任务用到第二种就够了。</figcaption></figure>

图里三个标签页对应三档：自查清单最便宜，但打分的还是它自己；程序验收靠测试和构建说话；独立评审交给另一个智能体，要它拿证据。大部分任务做到第二档就够了。

## 第一档：收工清单

在它想结束时，塞给它一张清单，逼它回头对照原始要求。LangChain 用一个中间件做这件事：智能体退出前拦一下，提醒它按任务要求跑一遍验证。他们强调对照的是题目要求，别对照自己刚写的代码。

清单可以放在项目说明里：

```markdown
交付前逐条回答，每条附证据：
1. 原始要求里的每一项，分别在哪里实现？
2. 跑了哪些命令？贴出最后几行输出。
3. 正常路径之外，试过哪些异常输入？
4. 有没有没做、做了一半、或用假数据顶着的部分？
```

第 4 条单独问很有用。没有这一问，半成品常常安静地混在“已完成”里。

清单写在说明里只是请求。想让它一定发生，用[钩子](/wiki/harness-engineering/17-agent-hooks)。截至 2026 年 12 月，Claude Code 支持让另一个模型来判断能不能收工，配置格式照[官方钩子指南](https://code.claude.com/docs/en/hooks-guide)：

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "还有活没干完就回 {\"ok\": false, \"reason\": \"差什么\"}"
          }
        ]
      }
    ]
  }
}
```

返回 `"ok": false` 时，理由会喂回给智能体让它继续干。提示语用自己的话写就行。注意这仍是模型判断，会有看走眼的时候。

## 第二档：让程序来判

有明确对错的事，交给测试、类型检查和构建。没过就带着报错重做，过了才算结束。程序没有情面，也不会被一段流畅的总结说服。测试怎么分层、怎么防止被改松，看[测试和反馈回路](/wiki/harness-engineering/18-feedback-loops-tests)。

长任务可以再加一张功能清单。Anthropic 让初始化智能体把需求拆成 JSON 列表，每项一开始都标记为未通过，后面的智能体只准改 `passes` 字段：

```json
{
  "category": "functional",
  "description": "New chat button creates a fresh conversation",
  "steps": [
    "Navigate to main interface",
    "Click the 'New Chat' button",
    "Verify a new conversation is created"
  ],
  "passes": false
}
```

这样“整个项目做完了没有”变成数一数还剩几个 `false`。清单的写法详见[计划和任务清单](/wiki/harness-engineering/10-agent-planning-todo)。

## 第三档：另一个智能体来评审

设计好不好看、流程顺不顺手，写不成断言。这时让一个没参与写代码的智能体来审。

分开的好处在于：把一个独立评审调得挑剔，比让作者对自己狠心容易得多。可评审也是大模型，对模型写的东西天然手软。Anthropic 那位作者看日志发现，早期的评审能找出真问题，接着说服自己“问题不大”，放行了；测试也浮于表面。他反复读评审日志、对照自己的判断改提示词，好几轮之后打分才像样。

能起作用的几个做法：

- **要能动手**。他们给评审接了浏览器自动化工具，像用户一样点页面、查接口和数据库
- **硬门槛**。每条标准设下限，任何一条不达标就整体打回，不让高分项拉平低分项
- **先谈好验收**。动手前，写代码的和评审的先约定这一块“做完”长什么样
- **给出口**。[Anthropic 的评测指南](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)建议允许评审回答 Unknown，信息不够时别硬编

评审提示词可以从这份模板改起：

```text
你在审别人写的改动。对照 SPEC.md，不看作者的总结。
逐条检查验收标准，每条输出：
- 结论：PASS / FAIL / UNKNOWN
- 证据：跑过的命令和输出、截图、或文件与行号
- FAIL 时写清复现步骤和预期结果
任何一条 FAIL，整体结论就是打回。
只报影响正确性和需求完整性的问题，不提风格偏好。
UNKNOWN 不算通过，写清缺什么信息。
```

在 Claude Code 里，可以把评审做成一个只读的子智能体，存为 `.claude/agents/reviewer.md`。开头几行按官方格式写，工具只给读和搜：

```markdown
---
name: reviewer
description: Reviews changed files against the spec. Use before a PR.
tools: Read, Grep, Glob
---
```

下面接上面那段提示词。只读版本跑不了命令、点不了页面，适合对照需求查遗漏；要实际操作验证，得另给它相应工具。子智能体的分工见[子智能体什么时候用](/wiki/harness-engineering/11-subagents)。

“只报影响正确性的问题”这句别删。[Claude Code 文档](https://code.claude.com/docs/en/best-practices)提醒过：被要求找问题的评审总能找出点什么，照单全收会堆出一堆多余的抽象和测试。

想知道评审靠不靠谱，抽十来条它的结论，自己也判一遍，对不上的地方就是提示词要改的地方。系统做法见[怎么评测 Agent Harness](/wiki/harness-engineering/21-harness-evals)。

## 评审值不值这个钱

Anthropic 拿“做一个复古游戏制作器”试过一次，模型是 Opus 4.5：单个智能体跑了 20 分钟、花费 9 美元，带规划和评审的全套跑了 6 小时、200 美元。单跑版本的游戏里角色对输入没反应，全套版本能玩。这只是那个任务、那个模型的一次对比，时间和钱的倍数别套到你头上。全套版本还多了规划环节，功劳也不全在评审。

换到 Opus 4.6 之后，同一位作者发现，模型单独就能做好的任务上，评审成了多余开销；卡在能力边缘的部分，它依然有用。

所以这些情况可以省掉独立评审：

- 测试已经能完整判断对错
- 改动很小，你扫一眼 diff 更快
- 模型单干这类任务一直很稳，评审连着很多次没挑出实质问题

评审是为了补模型当前的短板，模型换代后值得重新试一次：拿掉它，看结果变不变。

## 两个常见误区

一个是让评审只读代码和作者总结。它会被总结带着走，应该看运行结果。另一个是评审打回没有上限，两个智能体你来我往到天亮。定个轮数，超了交给人，这类空转在[常见失败模式](/wiki/harness-engineering/25-agent-failure-modes)里有排查办法。

## 今天就能做的一件事

下次它说做完了，先别点合并，只回一句：“把你跑过的命令和输出贴出来，再列一下没做完的部分。”看看第二次回答和第一次差多少，你就知道该上哪一档了。

想继续练的话，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F19-self-verification-evaluator)，看到哪一节会记下来，下回接着学免费的 AI 工程师内容。还没想好学什么顺序，先翻一下 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)：自评偏松、评审智能体怎么调、成本对比。
- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：功能清单和过早宣布完成。
- [Improving Deep Agents](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)：收工前强制验证的做法。
- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：模型评分器怎么校准。
- [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide)：收工钩子的配置格式。
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)：评审子智能体和证据要求。

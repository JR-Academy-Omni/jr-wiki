---
title: "智能体系统提示词怎么写？结构、模板和常见错误"
wiki: "harness-engineering"
order: 44
description: "按身份目标、规则和原因、工具用法、输出格式、停止条件五块写智能体系统提示词，附完整模板、缓存顺序和改动后的测试方法。"
---

你给智能体写了一段系统提示词（system prompt，每次请求都带在最前面的那段说明），跑起来它还是乱来：该查的不查，不该改的改了。于是你加一句“务必”，再加一句全大写的“绝对不要”。三周后这段话长得像租房合同，它照样乱来。

好用的写法其实不复杂：像给一位聪明但刚入职的同事交代工作。说清要做成什么、哪些事有讲究以及为什么、手上有什么工具、交什么东西、什么时候该停下来问人。

## 它和聊天提示词差在哪？

聊天里你问一句，看一眼回答，不满意就追问。智能体要自己连着走很多步，中间没人纠偏，系统提示词里漏掉的判断标准，它只能靠猜。

另外，这段话每一轮都会重新发给模型，和工具定义、对话历史一起挤在上下文里。所以它既要说全，又不能啰嗦。Anthropic 的原话是找[能完整描述期望行为的最少信息](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)，并且特意说明最少不等于短。提示词和上下文、harness（模型外面那一整层）的分工，可以看[几者的区别](/wiki/harness-engineering/02-harness-vs-prompt-context-engineering)。

## 写哪几块？

<!-- fig:44-prompt -->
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
</style><svg viewBox="0 0 360 396" role="img" aria-label="系统提示词五块：身份目标、规矩和原因、工具、结果、停止条件；会变的内容放最后"><rect x="14" y="8" width="332" height="52" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="29.79" font-size="14" text-anchor="middle" class="b">你是谁，要做成什么</text><text x="180" y="48.29" font-size="13.5" text-anchor="middle" class="s">怎样算完成</text><rect x="14" y="70" width="332" height="52" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="91.79" font-size="14" text-anchor="middle" class="b">规矩和原因</text><text x="180" y="110.29" font-size="13.5" text-anchor="middle" class="s">每条都带上为什么</text><rect x="14" y="132" width="332" height="52" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="153.79" font-size="14" text-anchor="middle" class="b">工具什么时候用</text><text x="180" y="172.29" font-size="13.5" text-anchor="middle" class="s">先查什么，再改什么</text><rect x="14" y="194" width="332" height="52" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="215.79" font-size="14" text-anchor="middle" class="b">交什么样的结果</text><text x="180" y="234.29" font-size="13.5" text-anchor="middle" class="s">给谁看，包含哪几项</text><rect x="14" y="256" width="332" height="52" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="277.79" font-size="14" text-anchor="middle" class="b">什么时候停，什么时候问人</text><text x="180" y="296.29" font-size="13.5" text-anchor="middle" class="s">缺信息、难撤回、反复出错</text><path d="M180 308L180 326" class="ln"/><path d="M180 332L175.0 324.0L185.0 324.0Z" class="hd"/><rect x="14" y="332" width="332" height="56" rx="12" class="dash" stroke-width="1.6"/><text x="180" y="355.79" font-size="14" text-anchor="middle" class="b">会变的放最后</text><text x="180" y="374.29" font-size="13.5" text-anchor="middle" class="s">今天日期、当前任务、用户信息</text></svg><figcaption>上面五块尽量不动，缓存才用得上。会变的内容放在它们后面。</figcaption></figure>

图里从上到下五块，最下面的虚线框放会变的内容。

**你是谁，要做成什么。** 一句角色就能让行为和语气聚焦，Claude 的[提示词最佳实践](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)也这么建议。比身份更要紧的是目标和验收：做到什么算完成。

**规矩和原因。** 只写“不要用省略号”，模型只能死记。写成“回复会被语音合成朗读，省略号读不出来，所以别用”，它能推到没列出的情况上。这个例子就来自上面那份官方文档。

**工具什么时候用。** 参数细节放进工具定义，系统提示词只讲选择和顺序：先查什么再改什么，哪两个工具容易混。如果人类工程师都说不清某个场景该用哪个，别指望模型说得清。工具本身怎么写，见[智能体工具设计](/wiki/harness-engineering/07-agent-tool-design)。

**交什么样的结果。** 给谁看、多长、包含哪几项。说“要什么”比说“别什么”管用。

**什么时候停，什么时候问人。** 完成、缺信息、要做难撤回的动作、同一个错反复出现，这四种情况分别怎么办，写明白。

## 写多细才合适？

Anthropic 把这个叫合适的“高度”。太低，是把 if-else 全搬进提示词，稍有意外就散架，维护起来也累；太高，是“请专业地处理用户问题”这种话，模型拿不到任何可执行的信号。

合适的高度是给判断原则，再配少量有代表性的例子。把所有边角情况列成长清单塞进去，Anthropic 明确不推荐。

语气也别太冲。官方文档提到，Claude Opus 4.5 和 4.6 对系统提示词更敏感，以前为了防止漏调工具写的 `CRITICAL: You MUST` 之类，现在可能让它过度调用，换成平常的“遇到某某情况用这个工具”就好。

## 一份可以照抄的模板

方括号里换成你自己的内容。用 Markdown 标题或 XML 标签分段都行，关键是分得清。

```markdown
# 角色和目标
你负责[某个系统]的[某类任务]。
完成的标准：[可以检查的结果，例如测试全部通过]。

# 规则和原因
- 只改和任务直接相关的文件。原因：改动越小越好审。
- 数据库结构不要动。原因：线上有别的服务在读。
- 缺信息时先用工具查，查不到就问。原因：猜错的代价高。

# 工具怎么用
- 改代码前先用 search 找到相关文件并读过。
- 改完运行 run_tests。失败就按报错修，再跑。
- send_message 会发给真实用户，发之前必须得到确认。

# 交付格式
用不超过 200 字说明：改了什么、怎么验证的、还有什么没做。
没跑过的检查写“没跑”，不要写通过。

# 什么时候停，什么时候问
- 验收标准全部满足：汇报并停止。
- 要删除、发布、付款或覆盖数据：停下来问。
- 同一个错误修了 3 次还在：停下来，说明试过什么。
```

这里的 200 字和 3 次是起点，按你的任务调。停下来问人别只靠提示词，危险动作最好在代码层拦住，见[沙箱和权限怎么设](/wiki/harness-engineering/15-sandbox-permissions)。

## 好坏对比长什么样？

拿客服智能体来说。差的写法是这样：

```text
你是一个专业的客服助手，请认真、准确地处理用户问题。
绝对不要出错。
```

读完还是不知道退款能不能直接办。改成这样就有东西可执行了：

```text
你处理订单问题。用户问题解决，或已转给人工，才算完成。
查订单后再回答金额和物流，记忆里的信息可能过期。
退款只生成申请单，由人审批。原因：钱退出去很难追回。
订单号查不到时向用户核对一次，还查不到就转人工。
```

每一行都在回答一个模型会遇到的岔路口。写的时候可以翻翻过去的失败记录，看它在哪个岔路口走错过。

## 为什么会变的东西要放最后？

因为缓存。模型服务商可以把请求开头相同的部分缓存起来，下次少算一遍。Claude 的缓存按 `tools`、`system`、`messages` 的[顺序匹配前缀](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)，前面某处变了，从那里往后就对不上了。

Manus 团队点名过一个[常见错误](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)：在系统提示词开头放精确到秒的时间戳。模型是能报时了，缓存命中率也没了。

所以今天日期、当前任务、用户信息这些，放到稳定内容之后，或者干脆放进消息里。对话进行中也尽量别改系统提示词和工具定义。想算这笔账，看[成本和延迟优化](/wiki/harness-engineering/23-agent-cost-latency)。

## 规则越攒越多怎么办？

每出一次错就往里加一行，是人之常情。过一阵子做一次大扫除：

- 代码能强制的（格式、禁改目录、必须跑测试），挪到钩子或检查里，提示词里删掉。
- 只在某类任务用到的长说明，挪到单独文件或技能里，用到再读。
- 互相打架的两条，想清楚要哪个，只留一条。
- 为旧模型打的补丁，拿掉试试。Cursor 提到，随着模型变强，他们[拆掉了不少护栏](https://cursor.com/blog/continually-improving-agent-harness)。

还有一个简单测试：把提示词给一个不了解项目的同事，让对方照着做。对方看不懂的地方，模型大概也看不懂。

## 改完怎么知道变好了？

别只试刚才失败的那一条。挑 20 个左右真实任务做成固定题集，改一处、跑一遍、对比通过率，再读几条失败的完整记录。Anthropic 做研究系统时就是[从大约 20 个问题开始](https://www.anthropic.com/engineering/multi-agent-research-system)的，因为早期改动的效果往往大到小样本就看得出来。

一次只改一处，不然好了也不知道是谁的功劳。换模型时整套重跑一遍。

题集里记得放几条“应该停下来问”和“应该拒绝动手”的任务。只测能做完的那些，你会把智能体越调越莽，直到它替你把不该删的东西删了。

## 什么时候不用写这么全？

一次性的小活，直接说清目标和限制就行。OpenAI 的[提示指南](https://learn.chatgpt.com/docs/prompting)也说短提示常常够用，大一点、要紧一点的任务再补目标、背景、输出和边界，而且只用得上哪项写哪项。

另外别指望提示词解决所有问题。模型拿不到数据、工具返回一团乱、没有任何检查，这些改措辞救不回来。

## 今天就能做的一件事

打开你现在的系统提示词，找出每一条“不要”和“必须”，后面补半句原因。补不出原因的那条，多半可以删。

想把提示词、工具和检查一起练起来，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F44-agent-system-prompt)，学到哪儿会帮你记着，免费的 AI 工程师内容也能接着看。整体顺序可参考[AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：系统提示词的“高度”和分段写法。
- [Claude 提示词最佳实践](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)：角色、原因、语气和确认动作的写法。
- [ChatGPT Learn：Prompting](https://learn.chatgpt.com/docs/prompting)：用目标、背景、输出、边界组织任务。
- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)：哪些改动会让缓存失效。
- [Manus 的上下文工程经验](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)：前缀稳定为什么重要。

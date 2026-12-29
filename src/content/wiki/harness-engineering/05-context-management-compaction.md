---
title: "智能体上下文管理：压缩、清理、卸载怎么选"
wiki: "harness-engineering"
order: 5
description: "讲清上下文腐化是什么，以及少放、清旧结果、压缩摘要、写进文件、整段重置这几招各适合什么场合，附可照抄的摘要模板。"
---

长任务跑到后半段，智能体像换了个人：开头说好不改接口，现在改了；看过的文件又读一遍；明明刚排除的原因，它又去查。别急着怪模型变笨，先看看它的桌面是不是堆满了。

上下文窗口就是那张桌面。管理它的手段主要有四招：一开始就少放，把旧的工具结果清掉，把历史压成摘要，把东西写进文件、要用再读。实在不行还有第五招，整个清空，带一份交接单重新开始。怎么选，看你丢得起什么。

## 什么是上下文腐化？

context rot（上下文腐化）指窗口里内容越多，模型用好这些内容的能力越差。Chroma 团队 2025 年 7 月的[测试报告](https://www.trychroma.com/research/context-rot)评了 18 个模型，做法是固定任务难度、只拉长输入。结果是表现随长度下降，而且下降得不均匀，各模型不一样。

注意条件：这是在刻意简化的任务上测的，它没法告诉你“用到百分之几就一定出事”。能带走的结论是，窗口装得下和模型用得好，是两回事。

<!-- fig:05-compact -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-compact" id="hxf-compact-1" checked><label for="hxf-compact-1">快满了</label><input type="radio" name="hxf-compact" id="hxf-compact-2"><label for="hxf-compact-2">清旧输出</label><input type="radio" name="hxf-compact" id="hxf-compact-3"><label for="hxf-compact-3">压缩</label><input type="radio" name="hxf-compact" id="hxf-compact-4"><label for="hxf-compact-4">重置交接</label><div class="hxf-p"><svg viewBox="0 0 360 150" role="img" aria-label="说明、对话和大量工具输出几乎占满窗口"><text x="20" y="24" font-size="13.5" text-anchor="start" class="s">上下文窗口</text><rect x="20" y="36" width="320.0" height="40" rx="4" class="f-line"/><rect x="20" y="36" width="32.0" height="40" rx="4" class="f-coral"/><rect x="54" y="36" width="74.0" height="40" rx="4" class="f-sky"/><rect x="130" y="36" width="194.0" height="40" rx="4" class="f-sun"/><rect x="20" y="96" width="14.0" height="14" rx="4" class="f-coral"/><text x="42" y="108" font-size="13.5" text-anchor="start">说明和规则</text><rect x="180" y="96" width="14.0" height="14" rx="4" class="f-sky"/><text x="202" y="108" font-size="13.5" text-anchor="start">对话和决定</text><rect x="20" y="122" width="14.0" height="14" rx="4" class="f-sun"/><text x="42" y="134" font-size="13.5" text-anchor="start">工具输出</text><rect x="180" y="122" width="14.0" height="14" rx="4" class="f-mint"/><text x="202" y="134" font-size="13.5" text-anchor="start">摘要</text><text x="340" y="24" font-size="13.5" text-anchor="end" class="b">快满了</text></svg><p class="n">占地方的多半是工具输出：读过的文件、测试日志、搜索结果，很多已经用不上了。</p></div><div class="hxf-p"><svg viewBox="0 0 360 150" role="img" aria-label="清掉旧的工具输出，窗口空出一大半"><text x="20" y="24" font-size="13.5" text-anchor="start" class="s">上下文窗口</text><rect x="20" y="36" width="320.0" height="40" rx="4" class="f-line"/><rect x="20" y="36" width="32.0" height="40" rx="4" class="f-coral"/><rect x="54" y="36" width="74.0" height="40" rx="4" class="f-sky"/><rect x="130" y="36" width="50.0" height="40" rx="4" class="f-sun"/><rect x="20" y="96" width="14.0" height="14" rx="4" class="f-coral"/><text x="42" y="108" font-size="13.5" text-anchor="start">说明和规则</text><rect x="180" y="96" width="14.0" height="14" rx="4" class="f-sky"/><text x="202" y="108" font-size="13.5" text-anchor="start">对话和决定</text><rect x="20" y="122" width="14.0" height="14" rx="4" class="f-sun"/><text x="42" y="134" font-size="13.5" text-anchor="start">工具输出</text><rect x="180" y="122" width="14.0" height="14" rx="4" class="f-mint"/><text x="202" y="134" font-size="13.5" text-anchor="start">摘要</text><text x="340" y="24" font-size="13.5" text-anchor="end" class="b">对话还在</text></svg><p class="n">把早先的工具输出换成一句“已清理，需要时重读”。对话和决定一个字不动，损失最小，先试这招。</p></div><div class="hxf-p"><svg viewBox="0 0 360 150" role="img" aria-label="把对话压成一段摘要，只留最近的内容"><text x="20" y="24" font-size="13.5" text-anchor="start" class="s">上下文窗口</text><rect x="20" y="36" width="320.0" height="40" rx="4" class="f-line"/><rect x="20" y="36" width="32.0" height="40" rx="4" class="f-coral"/><rect x="54" y="36" width="38.0" height="40" rx="4" class="f-mint"/><rect x="94" y="36" width="24.0" height="40" rx="4" class="f-sky"/><rect x="120" y="36" width="18.0" height="40" rx="4" class="f-sun"/><rect x="20" y="96" width="14.0" height="14" rx="4" class="f-coral"/><text x="42" y="108" font-size="13.5" text-anchor="start">说明和规则</text><rect x="180" y="96" width="14.0" height="14" rx="4" class="f-sky"/><text x="202" y="108" font-size="13.5" text-anchor="start">对话和决定</text><rect x="20" y="122" width="14.0" height="14" rx="4" class="f-sun"/><text x="42" y="134" font-size="13.5" text-anchor="start">工具输出</text><rect x="180" y="122" width="14.0" height="14" rx="4" class="f-mint"/><text x="202" y="134" font-size="13.5" text-anchor="start">摘要</text><text x="340" y="24" font-size="13.5" text-anchor="end" class="b">细节会丢</text></svg><p class="n">让模型把前面写成摘要，最近几轮原样保留。摘要漏掉的细节就真的没了，所以重要决定要另外写进文件。</p></div><div class="hxf-p"><svg viewBox="0 0 360 150" role="img" aria-label="开一个全新的窗口，只放说明和交接文件"><text x="20" y="24" font-size="13.5" text-anchor="start" class="s">上下文窗口</text><rect x="20" y="36" width="320.0" height="40" rx="4" class="f-line"/><rect x="20" y="36" width="32.0" height="40" rx="4" class="f-coral"/><rect x="54" y="36" width="42.0" height="40" rx="4" class="f-mint"/><rect x="20" y="96" width="14.0" height="14" rx="4" class="f-coral"/><text x="42" y="108" font-size="13.5" text-anchor="start">说明和规则</text><rect x="180" y="96" width="14.0" height="14" rx="4" class="f-sky"/><text x="202" y="108" font-size="13.5" text-anchor="start">对话和决定</text><rect x="20" y="122" width="14.0" height="14" rx="4" class="f-sun"/><text x="42" y="134" font-size="13.5" text-anchor="start">工具输出</text><rect x="180" y="122" width="14.0" height="14" rx="4" class="f-mint"/><text x="202" y="134" font-size="13.5" text-anchor="start">摘要</text><text x="340" y="24" font-size="13.5" text-anchor="end" class="b">从头开始</text></svg><p class="n">开新会话，只带规则和一份交接文件。最干净，也最考验交接文件写得好不好。</p></div></div><figcaption>四种状态下窗口里装了什么。长短是示意，实际比例看你的任务。</figcaption></figure>

看图时抓一个区别：有的招式丢掉就找不回来，有的只是把东西挪到外面。

## 第一招：少放

最便宜的清理是别弄脏。

- 工具默认只返回需要的部分。跑测试只给失败的那几条，完整日志存文件。
- 别开场就把整个代码库塞进去。给路径和索引，让它用到再读，Anthropic 把这叫 [just in time（即时取用）](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)。
- 工具定义也占地方，接了一堆用不上的 MCP（外部工具接入协议）服务就该拔掉，见 [MCP 接多了怎么办](/wiki/harness-engineering/08-mcp-tool-overload)。

代价是现读现找比提前塞好要慢，工具和查找线索也得设计好，不然它会到处乱翻。

## 第二招：清掉旧工具结果

二十步之前读过的文件全文，多半不用再摊着了。只清结果、保留“调用过什么”，是比较轻的一刀。

Claude API 的 [context editing（上下文编辑）](https://platform.claude.com/docs/en/build-with-claude/context-editing)提供了现成策略。截至 2026 年 12 月它还是 beta，需要带请求头 `context-management-2025-06-27`：

```json
{
  "context_management": {
    "edits": [{ "type": "clear_tool_uses_20250919" }]
  }
}
```

默认在输入超过 100,000 token 时启动，保留最近 3 组工具调用和结果。`exclude_tools` 可以指定哪些工具的结果永远不清。有个坑：清理会让提示词缓存失效，所以每次别只清一点点，`clear_at_least` 就是用来保证清得够本的。

## 第三招：压缩成摘要

compaction（压缩）是把较早的对话换成一份摘要，接着干。好处是连贯，坏处是摘要会漏，而你当时未必知道哪句以后要用。Claude API 也有[服务端压缩](https://platform.claude.com/docs/en/build-with-claude/compaction)（同样在 beta），也可以自己写。

在 Claude Code 里，压缩后什么还在、什么没了，[官方文档](https://code.claude.com/docs/en/context-window)列得很细。挑常用的：

| 内容 | 压缩之后 |
|---|---|
| 系统提示词 | 照常生效 |
| 根目录 CLAUDE.md | 从磁盘重新读 |
| 自动记忆 | 从磁盘重新读 |
| 子目录 CLAUDE.md、按路径的规则 | 用到时再加载 |
| 读过、改过的文件 | 给最近改过的几个路径 |
| 调用过的技能正文 | 按限额加回，超了会截断 |
| 钩子之前塞进的内容 | 并入摘要 |

所以压缩后还必须遵守的规则，写进根目录的 `CLAUDE.md`，别只在聊天里说一次。写法看 [AGENTS.md 和 CLAUDE.md 怎么写](/wiki/harness-engineering/06-agents-md-claude-md)。

你也可以抢在自动压缩前面，带着重点压：

```text
/compact focus on the auth bug fix
```

自己写压缩逻辑时，用这份模板让模型填：

```markdown
## 目标
（用户原话，含不许做的事）
## 验收标准
## 已完成（附文件路径）
## 做过的决定和理由
## 试过但失败的办法
## 当前状态（能否运行，哪些测试没过）
## 下一步
## 需要时再读的文件和链接
```

“试过但失败的办法”别省。Manus 团队分享过[他们的经验](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)：把走错的动作和报错留在上下文里，模型更不容易再踩一次。调模板时，Anthropic 建议先保证该留的都留下，再去删多余的。

## 第四招：写到文件里

让智能体把进度、发现、待办写进文件，窗口里只留路径。Manus 的原则是压缩要能还原：网页内容可以扔，网址留着；文档内容可以扔，路径留着。

这招配合前两招很好用。清掉的东西只要在磁盘上，就还找得回来。要跨会话保存的，再看[智能体记忆怎么做](/wiki/harness-engineering/14-agent-memory)。

顺带一提，Manus 的智能体做复杂任务时会不断重写一个 `todo.md`，等于把目标一遍遍抄到上下文末尾，提醒自己别跑偏。

## 第五招：整段重置加交接

reset（重置）是开一个全新的上下文，只把交接文件给它。和压缩相比，它给的是一张干净桌面，代价是交接单没写到的就没了，编排也更麻烦。

Anthropic 在[长任务 harness 的文章](https://www.anthropic.com/engineering/harness-design-long-running-apps)里讲过一个例子：他们观察到 Sonnet 4.5 快到上限时会急着收尾（他们叫 context anxiety），光压缩不够，只好加重置。到了 Opus 4.5，这个行为基本自己消失了，重置也就拆掉了。

这件事值得记住：harness（模型外面那一整层）里很多补丁是给某一代模型打的，会过期。换模型后，试着拿掉一个看看。交接单怎么写，见[智能体换班怎么交接](/wiki/harness-engineering/13-agent-handoff)。

## 拿一次长任务走一遍

比如让智能体把项目里的旧日志库换成新的，涉及几十个文件。开工时只给它目标、验收命令和“怎么搜到旧调用”，文件让它自己按需打开。

它会跑很多次搜索和测试。看过、改完的文件内容没必要一直留着，清掉旧结果就行。每改完一个目录，让它在进度文件里记一行：改了哪里、测试过没过、遇到什么怪情况。

改到一半快满了，压缩一次，摘要里要带上“公开接口不许改”这类约束。之后它如果拿不准某个文件改过没有，去读进度文件，别靠回忆。这样即使摘要漏了细节，磁盘上还有底账。

## 到底怎么选？

| 情况 | 优先用 |
|---|---|
| 日志、搜索结果很大 | 少放，全文存文件 |
| 工具调用多，旧结果没用了 | 清旧结果 |
| 来回讨论多，要保持连贯 | 压缩 |
| 有清楚里程碑的长开发 | 写文件记进度 |
| 换了个不相关的任务 | 直接清空 |
| 压缩后还是越干越乱 | 重置加交接 |

大块的调研还可以交给子智能体，让它在自己的窗口里翻，只带结论回来，见[子智能体什么时候用](/wiki/harness-engineering/11-subagents)。

什么时候不用折腾？任务几步就完、窗口远没用满时，加压缩只会添麻烦。常见误区是换个超大窗口就当解决了，桌子大了，乱堆照样找不着；另一个是摘要只写成果，不写约束和失败。

## 今天就能做的一件事

找一个跑得长的会话看看谁最占地方。用 Claude Code 的话，运行 `/context` 就能看到分类占用。挑最大的那一项，决定它该少放、清掉还是挪到文件里。

想把这些招式按顺序学下来，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F05-context-management-compaction)，学习进度会替你存着，回来接着看免费的 AI 工程师学习内容就行。想知道后面还要补什么，看看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：压缩、记笔记、子智能体三类办法的取舍。
- [Explore the context window](https://code.claude.com/docs/en/context-window)：看 Claude Code 里什么占地方、压缩后留下什么。
- [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)：按规则清理工具结果的参数说明。
- [Context Rot](https://www.trychroma.com/research/context-rot)：输入变长对表现影响的测试方法和结果。
- [Context Engineering for AI Agents: Lessons from Building Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)：可还原压缩、保留错误等一线做法。
- [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)：重置和压缩的差别，以及补丁过期的例子。

---
title: "智能体怎么找代码？grep、语义搜索和向量库怎么选"
wiki: "harness-engineering"
order: 46
description: "拿“退款超时在哪处理”这个问题，对比搜文字、按意思搜、顺着代码走三种找法，讲清论文和 Cursor 自测各说了什么，附一套可照抄的搜索命令和代码地图。"
---

你让智能体改一个退款超时的问题，它翻了十几个文件，上下文塞了一大堆，最后改在一个早就没人调用的旧函数里。这时候很容易冒出一个念头：是不是该给它上个向量库？

先别急着装。对大多数项目，我的建议是从 grep（按文字或正则匹配搜索）加读文件开始；仓库大到经常猜不中名字了，再加语义搜索（按意思找相近的代码片段），而且两个一起用。下面讲理由，两边的证据都摆出来。

## 三种找法分别在干什么？

拿同一个问题来说：“退款超时在哪处理？”

<!-- fig:46-search -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-search" id="hxf-search-1" checked><label for="hxf-search-1">搜文字</label><input type="radio" name="hxf-search" id="hxf-search-2"><label for="hxf-search-2">按意思搜</label><input type="radio" name="hxf-search" id="hxf-search-3"><label for="hxf-search-3">顺着代码走</label><div class="hxf-p"><svg viewBox="0 0 360 224" role="img" aria-label="搜文字：用确切的词搜，命中后打开文件"><rect x="14" y="8" width="332" height="40" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="33.4" font-size="15" text-anchor="middle" class="b">退款超时在哪处理？</text><path d="M180 48L180 60" class="ln"/><path d="M180 66L175.0 58.0L185.0 58.0Z" class="hd"/><rect x="14" y="66" width="332" height="40" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="91.04" font-size="14" text-anchor="middle" class="b">搜 refund 和 timeout</text><path d="M180 106L180 114" class="ln"/><path d="M180 120L175.0 112.0L185.0 112.0Z" class="hd"/><rect x="14" y="120" width="332" height="40" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="145.04" font-size="14" text-anchor="middle" class="b">列出含这些字的行</text><path d="M180 160L180 168" class="ln"/><path d="M180 174L175.0 166.0L185.0 166.0Z" class="hd"/><rect x="14" y="174" width="332" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="199.04" font-size="14" text-anchor="middle" class="b">名字猜对了，一步到位</text></svg><p class="n">不用建索引，永远是最新的。代码里要是写成 reversal，你就搜不到。</p></div><div class="hxf-p"><svg viewBox="0 0 360 224" role="img" aria-label="按意思搜：先建索引，再用自然语言找相近片段"><rect x="14" y="8" width="332" height="40" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="33.4" font-size="15" text-anchor="middle" class="b">退款超时在哪处理？</text><path d="M180 48L180 60" class="ln"/><path d="M180 66L175.0 58.0L185.0 58.0Z" class="hd"/><rect x="14" y="66" width="332" height="40" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="91.04" font-size="14" text-anchor="middle" class="b">提前把代码切块、建索引</text><path d="M180 106L180 114" class="ln"/><path d="M180 120L175.0 112.0L185.0 112.0Z" class="hd"/><rect x="14" y="120" width="332" height="40" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="145.04" font-size="14" text-anchor="middle" class="b">找意思最接近的几段</text><path d="M180 160L180 168" class="ln"/><path d="M180 174L175.0 166.0L185.0 166.0Z" class="hd"/><rect x="14" y="174" width="332" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="199.04" font-size="14" text-anchor="middle" class="b">不知道叫什么也能找到</text></svg><p class="n">索引会过期，找回来的也可能只是看着像。</p></div><div class="hxf-p"><svg viewBox="0 0 360 224" role="img" aria-label="顺着代码走：从入口文件沿引用一路找下去"><rect x="14" y="8" width="332" height="40" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="33.4" font-size="15" text-anchor="middle" class="b">退款超时在哪处理？</text><path d="M180 48L180 60" class="ln"/><path d="M180 66L175.0 58.0L185.0 58.0Z" class="hd"/><rect x="14" y="66" width="332" height="40" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="91.04" font-size="14" text-anchor="middle" class="b">从退款接口的入口打开</text><path d="M180 106L180 114" class="ln"/><path d="M180 120L175.0 112.0L185.0 112.0Z" class="hd"/><rect x="14" y="120" width="332" height="40" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="145.04" font-size="14" text-anchor="middle" class="b">看它调用了谁，再往下跟</text><path d="M180 160L180 168" class="ln"/><path d="M180 174L175.0 166.0L185.0 166.0Z" class="hd"/><rect x="14" y="174" width="332" height="40" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="199.04" font-size="14" text-anchor="middle" class="b">走到真正处理超时的地方</text></svg><p class="n">慢一点，但每一步都是真实的调用关系。</p></div></div><figcaption>三种找法常常接着用：先搜一个词，从引用里学到真名，再搜一次。</figcaption></figure>

**搜文字**。你知道确切的名字时，它最快。报错信息里有 `REFUND_TIMEOUT`，一搜就到。麻烦在于猜名字：代码里如果写的是 `reversalDeadline`，你搜 `refund` 和 `timeout` 就可能空手而归。

**按意思搜**。把代码切成小段，用嵌入模型（把文字变成一串数字，意思相近的数字也相近）建好索引，再用自然语言去问。不知道东西叫什么时它很有用。代价是要建索引，代码改了索引会过期，搜回来的东西也可能看着像、其实无关。

**顺着代码走**。从路由或入口文件出发，看它引用了谁，再看目录结构和调用方。慢一点，但每一步都踩在真实的调用关系上，不容易漏。装了代码智能插件的话，智能体还能直接跳到定义、查引用，比如 Claude Code 就[支持这类插件](https://code.claude.com/docs/en/how-claude-code-works)。

实际干活时，这三种常常接力：先搜一个词，打开命中的文件，从引用里学到真名，再搜一次。

## 为什么很多编码智能体不用向量库？

有一篇[拆解十一个编码 harness 源码的论文](https://arxiv.org/html/2609.00006)（harness 是模型外面那一整层代码），查了依赖和目录后发现：在代码检索这件事上，用向量嵌入的是零个。里面包括 Claude Code、Codex CLI、Gemini CLI、OpenHands、Aider 等。它们用的是 ripgrep、glob（按文件名模式找文件）、tree-sitter（解析代码结构的库）和项目说明文件。

读这个结论要带上条件：版本固定在 2026 年 7 月；Claude Code 看的是一份流传的源码快照；有些系统在聊天记忆上用了嵌入，只是不拿它读代码。它说明的是这批系统怎么做，没有证明向量检索对代码没用。想看这些项目的源码从哪读起，可以看[开源 harness 拆解](/wiki/harness-engineering/28-open-source-agent-harness)。

Anthropic 在讲[上下文工程的文章](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)里给过一个理由：智能体手里只拿文件路径这类轻量线索，需要时再去读，可以绕开索引过期和复杂语法树的问题。同一篇也老实承认，现场探索比查预先算好的数据慢，工具和指引没给好，智能体会钻死胡同、白白浪费上下文。

## 那语义搜索到底有没有用？

有厂商测出来是有用的。Cursor 发过一篇[语义搜索的自测报告](https://cursor.com/blog/semsearch)，用的是他们自己训练的嵌入模型。几个数字，连同条件一起看：

| 测法 | Cursor 报告的结果 |
|---|---|
| 离线问答集 | 准确率平均高 12.5% |
| 线上对照，全部仓库 | 代码留存高 0.3% |
| 线上对照，大仓库 | 代码留存高 2.6% |

离线那一行在不同模型上从 6.5% 到 23.5% 不等。大仓库指 1000 个文件以上。代码留存是指智能体写的代码后来还留在仓库里。另外，去掉语义搜索的那一组，用户不满意的追问多了 2.2%。

他们的结论是语义搜索和 grep 一起用效果最好，他们的智能体也大量使用 grep。

这和上面那篇论文打架吗？不算。一边在说“这些系统没这么做”，另一边在说“我们做了，用自己的模型、自己的题测出有提升”。你从里面能带走的是：仓库越大，越值得试；提升多少要在你的仓库上量，别直接套别人的数。

## 公司文档的知识库，能照搬到代码上吗？

很多人学过 RAG（先检索资料，再让模型回答），顺手就想把代码也切块塞进向量库。两样东西差别不小。

文档问答里，用户问法五花八门，资料相对稳定，按意思找很合适。代码里名字是精确的，文件天天改，而且函数之间有明确的调用关系。切成小块后，一段代码可能看不出自己属于哪个模块。

就算是文档库，也别只靠向量。Anthropic 的[上下文检索文章](https://www.anthropic.com/research/contextual-retrieval)举过例子：查某个错误代码时，嵌入模型可能只找到一堆泛泛讲错误代码的内容，漏掉那个精确编号，所以要配上 BM25（一种按关键词打分的方法）。同一篇还提到，知识库小于 20 万 token 时，可以整个放进提示词，不必做 RAG。

## 怎么让仓库更好搜？

比换检索方案更划算的，是让东西本来就好找。

- 业务叫“退款”，代码里就统一叫 `refund`，别一处 `refund` 一处 `reversal`。
- 文件名和目录名说人话，少来 `utils2`、`helper_new`。
- 报错信息写得独一无二，一搜就能落到抛出它的那一行。
- 废弃代码直接删掉，它会持续骗过搜索。
- 在项目说明里放一张代码地图。

代码地图可以照这个样子写，放进 [AGENTS.md 或 CLAUDE.md](/wiki/harness-engineering/06-agents-md-claude-md)：

```markdown
## 去哪找
- HTTP 入口：src/routes/
- 退款（业务里也叫“冲正”）：src/payments/refund/
- 超时和重试的默认值：src/config/timeouts.ts
- 旧支付代码在 src/legacy/，不要改，不要照抄

## 找代码的顺序
1. 先用 rg 搜业务词和报错原文
2. 搜不到就从 src/routes/ 顺着引用往下走
3. 动手前列出这个函数的所有调用方
```

智能体手动搜的时候，这几条命令够用：

```bash
# 按内容搜，带行号，忽略大小写
rg -n -i "refund|reversal" src

# 只按文件名找
rg --files src | rg -i "refund"

# 改函数前先看谁在调它
rg -n -w "handleRefund" src
```

结果太多时，先用 `rg -l` 只列文件名，再挑着读。整屏整屏的匹配行灌进去，会挤占[上下文窗口](/wiki/harness-engineering/05-context-management-compaction)。调研范围很大的话，可以交给[子智能体](/wiki/harness-engineering/11-subagents)去翻，只把结论带回来。

## 什么时候别加向量库？常见误区

这几种情况先别加：仓库小，看目录就能猜到位置；代码改得很勤，你又没人维护索引；代码不允许发给外部嵌入服务；你还说不出现在的搜索具体败在哪。

几个容易踩的坑：

- **以为装了语义搜索就能撤掉 grep**。查精确的标识符，文字匹配更可靠。
- **把搜到当成看懂**。命中只是线索，改之前要读上下文和调用方。
- **不记录失败**。没有失败样本，你分不清是搜索不行、命名太乱，还是任务没说清。

真要试语义搜索，先攒十到二十个“问题加正确文件”的对子，开和不开各跑一遍，看命中率、读了多少文件、花了多少 token。

## 今天就能做的一件事

挑一个你熟悉的功能，用业务上的说法（别用函数名）问你的智能体“它在哪处理”。看它搜了什么词、读了哪些文件、有没有走错。走错的那一步，就补进代码地图里。想让整个仓库更适合智能体干活，接着看[代码库该怎么改](/wiki/harness-engineering/20-agent-friendly-codebase)。

想边学边记进度的话，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F46-code-search-grep-vs-vector)，学习进度会存下来，免费的 AI 工程师学习内容也能接着看。还没想好学什么顺序，先翻翻 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Harness Engineering 源码研究论文](https://arxiv.org/html/2609.00006)：查十一个编码智能体各自用什么找代码。
- [Cursor：语义搜索的自测](https://cursor.com/blog/semsearch)：看语义搜索在什么条件下带来多少提升。
- [Anthropic：上下文工程](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：理解“需要时再读”的好处和代价。
- [Claude Code 工作原理](https://code.claude.com/docs/en/how-claude-code-works)：看它自带哪些搜索工具，代码智能插件能做什么。
- [Anthropic：上下文检索](https://www.anthropic.com/research/contextual-retrieval)：做文档知识库时，向量和关键词怎么配合。

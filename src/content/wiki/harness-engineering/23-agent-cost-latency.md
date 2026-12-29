---
title: "智能体太贵太慢怎么办？成本和延迟优化"
wiki: "harness-engineering"
order: 23
description: "算清一个 20 步任务的 token 账，弄懂提示词缓存的前缀规则和会打断它的操作，再从步数、工具输出、并行和推理强度上省钱省时间。附排查清单。"
---

智能体跑通了，演示也挺顺。然后你看了一眼用量，或者盯着转圈等了四分钟，笑不出来了。明明只是改个小功能，怎么吃掉这么多？

钱和时间大多花在一件事上：智能体每走一步，都要把越来越长的历史重新发给模型。想省，先让这段历史能走缓存，再让步数变少、每步塞进去的东西变小。

## 钱花在哪：算一笔 token 账

token 是模型读写文字的计量单位。假设一个任务开头有 8k（系统提示、工具定义、你的要求），每走一步历史增加 2k，一共 20 步。

第 1 步发 8k，第 2 步发 10k，到第 20 步发 46k。把 20 次加起来是 540k。最终那段历史只有 46k 长，你却为输入付了它的十几倍。

步数一拉长更明显。同样的假设跑 40 步，累计是 1880k，步数翻一倍，输入量变成三倍多。

<!-- fig:23-cost -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-cost" id="hxf-cost-1" checked><label for="hxf-cost-1">不用缓存</label><input type="radio" name="hxf-cost" id="hxf-cost-2"><label for="hxf-cost-2">前缀不变</label><div class="hxf-p"><svg viewBox="0 0 360 250" role="img" aria-label="每一步都把越来越长的历史重新算一遍"><rect x="30" y="152.8" width="40.0" height="27.2" rx="4" class="f-coral"/><text x="50" y="146.8" font-size="13" text-anchor="middle">8k</text><text x="50" y="198" font-size="13" text-anchor="middle" class="s">第 1 步</text><rect x="94" y="125.6" width="40.0" height="54.4" rx="4" class="f-coral"/><text x="114" y="119.6" font-size="13" text-anchor="middle">16k</text><text x="114" y="198" font-size="13" text-anchor="middle" class="s">第 5 步</text><rect x="158" y="91.6" width="40.0" height="88.4" rx="4" class="f-coral"/><text x="178" y="85.6" font-size="13" text-anchor="middle">26k</text><text x="178" y="198" font-size="13" text-anchor="middle" class="s">第 10 步</text><rect x="222" y="57.6" width="40.0" height="122.4" rx="4" class="f-coral"/><text x="242" y="51.6" font-size="13" text-anchor="middle">36k</text><text x="242" y="198" font-size="13" text-anchor="middle" class="s">第 15 步</text><rect x="286" y="23.6" width="40.0" height="156.4" rx="4" class="f-coral"/><text x="306" y="17.6" font-size="13" text-anchor="middle">46k</text><text x="306" y="198" font-size="13" text-anchor="middle" class="s">第 20 步</text><rect x="30" y="214" width="14.0" height="14" rx="4" class="f-coral"/><text x="52" y="226" font-size="13.5" text-anchor="start">重新计算的输入</text><text x="180" y="246" font-size="13" text-anchor="middle" class="b">20 步一共重算 540k</text></svg><p class="n">假设开头 8k，每步新增 2k。第 20 步光输入就 46k，20 步累计 540k。步数翻倍，累计不止翻倍。</p></div><div class="hxf-p"><svg viewBox="0 0 360 250" role="img" aria-label="历史前缀命中缓存，只有新增部分重新计算"><rect x="30" y="152.8" width="40.0" height="27.2" rx="4" class="f-coral"/><text x="50" y="146.8" font-size="13" text-anchor="middle">8k</text><text x="50" y="198" font-size="13" text-anchor="middle" class="s">第 1 步</text><rect x="94" y="125.6" width="40.0" height="47.6" rx="4" class="f-mint"/><rect x="94" y="173.2" width="40.0" height="6.8" rx="4" class="f-coral"/><text x="114" y="119.6" font-size="13" text-anchor="middle">16k</text><text x="114" y="198" font-size="13" text-anchor="middle" class="s">第 5 步</text><rect x="158" y="91.6" width="40.0" height="81.6" rx="4" class="f-mint"/><rect x="158" y="173.2" width="40.0" height="6.8" rx="4" class="f-coral"/><text x="178" y="85.6" font-size="13" text-anchor="middle">26k</text><text x="178" y="198" font-size="13" text-anchor="middle" class="s">第 10 步</text><rect x="222" y="57.6" width="40.0" height="115.6" rx="4" class="f-mint"/><rect x="222" y="173.2" width="40.0" height="6.8" rx="4" class="f-coral"/><text x="242" y="51.6" font-size="13" text-anchor="middle">36k</text><text x="242" y="198" font-size="13" text-anchor="middle" class="s">第 15 步</text><rect x="286" y="23.6" width="40.0" height="149.6" rx="4" class="f-mint"/><rect x="286" y="173.2" width="40.0" height="6.8" rx="4" class="f-coral"/><text x="306" y="17.6" font-size="13" text-anchor="middle">46k</text><text x="306" y="198" font-size="13" text-anchor="middle" class="s">第 20 步</text><rect x="30" y="214" width="14.0" height="14" rx="4" class="f-coral"/><text x="52" y="226" font-size="13.5" text-anchor="start">重新计算的输入</text><rect x="190" y="214" width="14.0" height="14" rx="4" class="f-mint"/><text x="212" y="226" font-size="13.5" text-anchor="start">命中缓存的输入</text><text x="180" y="246" font-size="13" text-anchor="middle" class="b">20 步重算 46k，其余走缓存</text></svg><p class="n">只要前面的内容一个字不改，就能走缓存，真正重算的只有 46k。中途改了工具清单或系统提示，就会退回“不用缓存”那种情况。</p></div></div><figcaption>k 是一千个 token。图里的步数和长度是为了算账假设的，换成你自己的轨迹再算一遍。</figcaption></figure>

图里先看“不用缓存”：每根柱子整根都要重新算。再点“前缀不变”，老内容走缓存，真正要重新计算的只有新增那一小截，20 步加起来 46k。

OpenAI 在[拆解 Codex 智能体循环](https://openai.com/index/unrolling-the-codex-agent-loop/)时说得很直白：缓存命中时，模型推理的开销随对话长度线性增长，否则是平方级。这套循环本身怎么转，见[智能体循环](/wiki/harness-engineering/04-agent-loop)。

走缓存的那部分也要花钱，只是便宜很多。截至 2026 年 12 月的 [Anthropic 缓存文档](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)里，5 分钟缓存写入按基础输入价的 1.25 倍算，读取大多数模型按 0.1 倍。套进上面的账：46k 写入加 494k 读取，折合大约 107k 的普通输入，原来是 540k。这个折算只看输入，假设缓存一直没过期。

## 提示词缓存认什么：前缀一个字都别动

缓存匹配的是开头那一段。从第一个字往后比，遇到不一样的地方，后面的就全部作废。

所以排顺序很简单：稳定的放前面（工具定义、系统提示、固定文档），会变的放后面（这次的问题、当前状态）。Anthropic 的层级是工具、系统提示、对话消息，改了前面一层，后面的跟着失效。

常见的打断动作：

| 做了什么 | 后果 |
|---|---|
| 系统提示开头放精确到秒的时间 | 每次都从头算 |
| 中途增删工具或改描述 | 整段缓存失效 |
| 工具列表顺序不固定 | 随机打不中 |
| 中途换模型 | 原缓存用不上 |
| 回头改旧消息 | 改动点之后失效 |

工具顺序这一条，Codex 团队自己踩过：早期接 MCP 工具时没有按固定顺序列出，结果缓存一直打不中。时间戳那条来自 [Manus 的经验](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)，他们还提醒 JSON 序列化时键的顺序要固定。

环境中途变了怎么办？Codex 的处理值得抄：权限模式或工作目录变了，就在末尾追加一条新消息说明，前面的原样不动。

还有过期时间。Anthropic 默认缓存 5 分钟，每次命中会续上。如果智能体经常停下来等人审批，回来时缓存可能已经没了。

## 步数和每步的分量怎么压

缓存解决“重复算”，这两招解决“算太多”。还是用上面的账：步数从 20 减到 10，累计从 540k 掉到 170k。每步新增从 2k 减到 1k，累计是 350k。

减步数：

- 任务说清楚，给出相关文件路径，省掉它到处翻找
- 经常连着做的几个操作，合成一个工具
- 重复失败要有上限，别让它原地转二十圈

截短输出：测试日志、搜索结果、网页正文最占地方。在进上下文之前就过滤掉。比如只留测试输出的尾部：

```bash
npm test 2>&1 | tail -n 100
```

跑全量测试时只看最后一百行，完整日志另存文件，需要再翻。用了管道要注意，`tail` 的退出码会盖住测试的退出码，脚本里要靠 `set -o pipefail` 保住它。[Claude Code 的省钱文档](https://code.claude.com/docs/en/costs)也建议用钩子做这类预处理，并且在换不相关任务时用 `/clear` 清掉旧上下文。

历史已经很长时可以压缩，但压缩会改写前面的内容，缓存要重建一次，还可能丢细节。取舍见[上下文管理](/wiki/harness-engineering/05-context-management-compaction)。

## 慢怎么办：并行、推理强度、按需启动

**只读操作并行。** 读三个文件、查两个接口，没有先后关系就一起发。写操作老老实实排队。Anthropic 的研究系统同时并行了子智能体和工具调用，复杂查询的研究时间最多缩短 90%。这是他们自己在研究检索场景里测的，写代码别照这个数预期。

注意并行子智能体省的是时间。他们同一篇文章里说，多智能体系统的 token 大约是普通聊天的 15 倍。什么时候值得开，见[子智能体](/wiki/harness-engineering/11-subagents)。

**推理强度分开给。** 不是每一步都要使劲想。[LangChain 的实验](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)里，全程用最高档在 Terminal Bench 2.0 上只得 53.9%，因为很多任务超时；全程用 high 是 63.6%；计划和验收用最高档、中间实现用 high，到了 66.5%。这是他们用特定模型在有时限的评测里测的，结论是“要分配”，具体档位得自己试。另外，有些模型中途改推理强度会让部分缓存失效，改之前查一下所用模型的说明。

**容器用到了再起。** 如果每个会话开头都先准备沙箱、拉仓库，用户就得干等。Anthropic 把模型循环和执行环境拆开、按需启动容器后，[自报](https://www.anthropic.com/engineering/managed-agents)首个 token 等待时间的中位数降了约 60%，95 分位（排在最慢那一头的请求）降了超过 90%。

## 先量再改，别省掉验收

动手前记下基线：每个任务的步数、总输入、缓存命中的比例、总耗时、是否做对。一次改一样，拿同一批任务再跑。要记哪些字段见[轨迹和可观测性](/wiki/harness-engineering/22-agent-observability-traces)。

照这张清单过一遍：

```text
[ ] 系统提示里没有时间戳、随机 ID
[ ] 工具清单固定，顺序固定
[ ] 会话中途不换模型、不增删工具
[ ] 历史只追加，不回改
[ ] 长输出进上下文前先过滤
[ ] 有步数上限和重复动作上限
[ ] 只读调用能并行的已经并行
[ ] 改动前后用同一批任务对比成功率
```

最后一条别省。砍掉跑测试那一步，账单会好看，然后你花三倍时间修它交上来的坏代码。省钱要看“做成一个任务花多少”，单次调用便宜说明不了什么。

什么时候别折腾：一天跑几次的内部小脚本，花半天做缓存优化不划算。先把步数上限设好就行。想让简单的活走便宜模型，那是另一门手艺，见[多模型路由](/wiki/harness-engineering/24-model-routing)。

## 今天就能做的一件事

打开你的系统提示，找找开头有没有日期、时间、会话号这类每次都变的东西。有就挪到末尾，然后对比一下接口返回的缓存命中用量。改一行，当场能看到效果。

算账这种手艺，跑过几次就熟了。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F23-agent-cost-latency)能把学习进度存下来，下次接着看，免费的 AI 工程师内容也一起打开了。想先看全局，翻翻 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)：为什么旧提示词要保持为新提示词的前缀。
- [Anthropic prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)：层级、失效条件和倍率。
- [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)：另一家的缓存规则和查命中的办法。
- [Context engineering for AI agents (Manus)](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)：保缓存的实战细节。
- [Claude Code costs](https://code.claude.com/docs/en/costs)：查用量和减少上下文的做法。

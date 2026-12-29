---
title: "智能体出错怎么查？轨迹、日志和可观测性"
wiki: "harness-engineering"
order: 22
description: "智能体每步该记哪些字段，怎么从轨迹里找到第一个错，错误怎么分类，提示词和隐私怎么处理，以及怎样把一次失败变成评测题。附一份 JSON 日志格式。"
---

智能体跑了二十分钟，最后告诉你“测试还是没过”。你往上翻聊天记录，满屏的工具输出，看得眼花，最后只好重开一局碰运气。下一次，同样的坑再掉一遍。

查智能体的错，靠的是轨迹（trace，一次任务里每一步做了什么、看到了什么的完整记录）。把轨迹记下来、找到第一个走歪的那一步，再决定改模型外面那一整层（也就是 harness）的哪个地方。这套看得见内部过程的能力，一般叫可观测性。

## 为什么光看最后的回答不够

智能体说的话和实际发生的事可能对不上。Anthropic 在一篇[讲评测的文章](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)里举过订机票的例子：对话末尾说“机票订好了”，真正的结果要看数据库里有没有那条订单。

所以你要分开看两样东西：过程（轨迹）和结果（环境最后变成什么样）。结果告诉你错没错，轨迹告诉你为什么错。

它还有个麻烦：同样的输入，两次走的路可能不一样。Anthropic 做[多智能体研究系统](https://www.anthropic.com/engineering/multi-agent-research-system)时就遇到过，用户反馈“明显的信息都找不到”，团队却看不出原因，是搜索词写得差、来源挑得差，还是工具坏了。加上完整的生产环境追踪之后，才能系统地定位。

## 每一步该记什么

自己写的智能体，一步记一行 JSON 就够起步了。格式长这样，实际写入时压成一行：

```json
{
  "run_id": "r-0412",
  "step": 3,
  "ts": "2026-03-01T10:22:07Z",
  "model": "<模型标识>",
  "harness_version": "<git 提交号>",
  "input_summary": "用户要求修折扣计算",
  "tool": "read_file",
  "args": {"path": "src/old_price.py"},
  "result_summary": "读到 120 行",
  "error_type": null,
  "duration_ms": 41,
  "input_tokens": 9800,
  "output_tokens": 160,
  "stop_reason": null
}
```

有几个字段最容易被省掉，出事那天又偏偏要用：

- `harness_version`：系统提示、工具描述、钩子一改，行为就变。没有版本号，你分不清是改好了还是运气好
- `args`：知道它“读了文件”没什么用，要知道读的是哪个
- `stop_reason`：是正常做完、撞到步数上限、超时，还是被人打断。停止条件怎么定见[智能体循环](/wiki/harness-engineering/04-agent-loop)
- `input_tokens`：某一步突然暴涨，多半是哪个工具吐了一大坨东西

摘要字段用来快速扫读。完整的工具返回另存一个文件，日志里放路径就行。

## 怎么读一条轨迹

打开一条失败的轨迹，从最后往前找。最后那个报错通常只是症状，你要找的是第一个让事情走歪的步骤。

<!-- fig:22-trace -->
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
</style><svg viewBox="0 0 360 316" role="img" aria-label="一条轨迹的七步时间线，第三步读错文件是第一个错误，后面的失败都由它引起"><text x="14" y="28" font-size="13" text-anchor="start">1 读任务</text><rect x="143.6" y="16" width="20.4" height="16" rx="4" class="f-sky"/><text x="14" y="62" font-size="13" text-anchor="start">2 搜 discount</text><rect x="165.36" y="50" width="16.3" height="16" rx="4" class="f-sky"/><text x="14" y="96" font-size="13" text-anchor="start" class="b">3 读 old_price.py</text><rect x="183.04" y="84" width="23.1" height="16" rx="4" class="f-coral"/><text x="14" y="130" font-size="13" text-anchor="start">4 改 old_price.py</text><rect x="207.52" y="118" width="27.2" height="16" rx="4" class="f-sun"/><text x="14" y="164" font-size="13" text-anchor="start">5 跑测试：没过</text><rect x="236.08" y="152" width="35.4" height="16" rx="4" class="f-sun"/><text x="14" y="198" font-size="13" text-anchor="start">6 又改一次</text><rect x="272.8" y="186" width="24.5" height="16" rx="4" class="f-sun"/><text x="14" y="232" font-size="13" text-anchor="start">7 跑测试：没过</text><rect x="298.64" y="220" width="42.2" height="16" rx="4" class="f-sun"/><path d="M330 236L344 236L344 92L226 92" class="ln" stroke-dasharray="5 5"/><path d="M220 92L228.0 87.0L228.0 97.0Z" class="hd"/><rect x="14" y="262" width="332" height="46" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="280.79" font-size="14" text-anchor="middle" class="b">从最后往前找第一个错</text><text x="180" y="299.29" font-size="13.5" text-anchor="middle" class="s">第 3 步读了废弃文件，后面全是它带出来的</text></svg><figcaption>最后一步报错的地方，往往只是症状。真正要修的是第 3 步：让旧文件别再被搜到。</figcaption></figure>

图里这条轨迹一共七步。测试在第 5 步和第 7 步挂了两次，智能体在中间又改了一遍代码。往回倒，问题出在第 3 步：它搜 `discount`，搜到一个废弃的 `old_price.py`，读了它、改了它。后面的修修补补全在错的文件上。

这时候在提示词里加一句“请认真修复”毫无用处。要修的是让它别再搜到那个文件：删掉、移走，或者在项目说明里写清楚现行代码在哪。

每一步问三个问题，能很快定位：

1. 这一步它看到的信息对不对？
2. 在只有这些信息的情况下，这个决定合理吗？
3. 工具返回有没有误导它？

信息错了改上下文，决定离谱改说明或换模型，返回误导改工具。

## 错误要分类，才数得清

一条一条读很累。给错误打个类型，就能看出哪类最多。[Cursor 的做法](https://cursor.com/blog/continually-improving-agent-harness)可以借鉴，他们把工具的预期错误按原因归类：

| 类型 | 指什么 |
|---|---|
| InvalidArguments | 模型给错了参数 |
| UnexpectedEnvironment | 上下文和现场对不上 |
| ProviderError | 外部供应商故障 |
| Timeout | 超时 |
| UserAborted | 用户中止 |

归不进任何一类的未知错误，他们一律当作 harness 的 bug 处理。预期错误则看有没有明显高出基线，基线按工具、按模型分别算，因为不同模型调错工具的频率不一样。

你的项目不用这么全。先分“参数错、环境错、外部错、超时、其他”五类，每周数一次。“其他”太多，说明该加新类了。

量大了以后，也可以让智能体帮你读。LangChain 在[改进 Deep Agents 的记录](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)里写过，他们并行派几个分析智能体看失败轨迹，再由主智能体汇总建议，然后做针对性修改。他们也提醒，只为某一道题打的补丁，可能让别的题退步。

## 隐私：默认少记，需要再开

轨迹里什么都有：用户的原话、文件内容、命令里带的密钥。先定规矩再开日志。

- 密钥、令牌、身份证号这类，写入前就替换掉
- 提示词和文件正文默认不记，排查时临时开
- 定好保存多久、谁能看

现成工具可以参考。截至 2026 年 12 月的 [Claude Code 监控文档](https://code.claude.com/docs/en/monitoring-usage)写明，它能通过 OpenTelemetry（一套通用的遥测数据标准）导出指标和事件；用户提示词内容默认不记录，工具参数细节默认也不记录，分别要设 `OTEL_LOG_USER_PROMPTS=1` 和 `OTEL_LOG_TOOL_DETAILS=1` 才会带上。

想先在终端里看看它会发出什么，按文档这样设：

```bash
export CLAUDE_CODE_ENABLE_TELEMETRY=1
export OTEL_METRICS_EXPORTER=console
export OTEL_LOGS_EXPORTER=console
claude
```

事件里带一个 `prompt.id`，用它过滤，能把一条提问引发的所有模型请求和工具结果串起来。跨步骤的链路追踪（traces）还是测试功能，默认关闭，要另外开。文档里也能看到一些字段沿用了 OpenTelemetry 的生成式 AI 命名，比如 `gen_ai.request.model`。

## 把失败变成评测题

查完一个错，别急着关掉。把它存成一道题：当时的仓库状态、任务原话、怎么判断做对了。下次改 harness，先跑这些题。

Anthropic 的建议是从真实失败里挑 20 到 50 个简单任务起步，不用等攒到几百个。用上面那条轨迹举例，这道题的判定可以是两条：折扣测试通过，并且 `old_price.py` 没被改动。怎么批量跑、怎么读分数，见[怎么评测 Agent Harness](/wiki/harness-engineering/21-harness-evals)。

## 什么时候不用搞这么多

你只是用现成的编码工具写代码，翻会话记录就够了，不用搭看板。一次性脚本也一样。

值得认真记日志的情况：智能体是你自己写的、有别人在用、会改真实数据，或者同一类错误你已经见了第二次。

常见的几个误区：

- 只记错误不记成功。没有成功轨迹做对照，你看不出失败那次多走了什么
- 只看通过率不读轨迹。分数掉了，可能是判分脚本自己错了
- 看到一次失败就改提示词。先确认它会不会复现，再动手

出错的样子来来回回就那么几种，对号入座可以看[常见失败模式排查](/wiki/harness-engineering/25-agent-failure-modes)。如果你发现轨迹里每一步都在重读大段历史，账单那头的事见[成本和延迟优化](/wiki/harness-engineering/23-agent-cost-latency)。

## 今天就能做的一件事

找出最近一次智能体搞砸的会话，从最后一步往前翻，停在第一个走歪的地方。写下三行：它当时看到了什么、做了什么、你打算改哪里。这就是你的第一条排错记录。

第一次翻会觉得慢，翻过几条就知道该往哪看了。想接着学的话，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F22-agent-observability-traces)后能保存学到哪一节，免费的 AI 工程师内容也能继续往下看。想知道可观测性在整条路上排第几，看看 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：轨迹、结果、评分器这些概念，以及怎么起步做评测。
- [Claude Code monitoring](https://code.claude.com/docs/en/monitoring-usage)：遥测开关、事件字段和默认脱敏项。
- [Continually improving our agent harness](https://cursor.com/blog/continually-improving-agent-harness)：工具错误分类和告警的做法。
- [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)：用轨迹分析反过来改 harness。
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)：非确定性系统怎么调试。

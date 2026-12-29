---
title: "智能体循环（Agent Loop）怎么工作？停止条件和出错处理"
wiki: "harness-engineering"
order: 4
description: "一轮里模型和工具各做什么、消息为什么越积越长、工具报错为何要喂回去、六种停止条件怎么设，附十几行伪代码。"
---

第一次写智能体，常见的剧情是这样的：调通了工具，看着它自己读文件、跑命令，很兴奋。过一会儿发现它对着同一个报错试了十几次，或者改了一半就宣布大功告成。问题多半出在循环上。

智能体循环说起来很朴素：问模型下一步干什么；模型要用工具就执行，把结果接到对话后面，再问一次；模型不再要工具、直接回话，这一轮就结束。难的是那些边角：出错了怎么办，什么时候必须喊停。这些归 harness（模型外面那一整层）管。

这个“想一步、做一步、看结果”的套路，学界常追到 2022 年的 [ReAct 论文](https://arxiv.org/abs/2210.03629)：让模型交替产出推理和动作，动作从外部拿回信息，推理再据此调整计划。

## 一轮里到底发生了什么？

拿“修好失败的测试”来说：

1. harness 把系统指令、工具清单和你的话拼好，发给模型。
2. 模型回复：我要执行 `pytest`。
3. harness 执行命令，把输出接到消息列表后面，再发一次。
4. 模型回复：我要读 `pricing.py`。执行，接上，再发。
5. 改文件、再跑测试。
6. 模型不再要工具，回一句“修好了，原因是……”。

从你开口到它回话，OpenAI 在[拆解 Codex 循环的文章](https://openai.com/index/unrolling-the-codex-agent-loop/)里叫一个 turn（回合），里面可以有很多次“推理加工具调用”。Claude Code 的官方文档则用[收集上下文、动手、验证结果](https://code.claude.com/docs/en/how-claude-code-works)三个阶段来描述同一件事，三者常常混在一起进行。

<!-- fig:04-loop -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-loop" id="hxf-loop-1" checked><label for="hxf-loop-1">想</label><input type="radio" name="hxf-loop" id="hxf-loop-2"><label for="hxf-loop-2">做</label><input type="radio" name="hxf-loop" id="hxf-loop-3"><label for="hxf-loop-3">看</label><input type="radio" name="hxf-loop" id="hxf-loop-4"><label for="hxf-loop-4">停</label><div class="hxf-p"><svg viewBox="0 0 360 292" role="img" aria-label="先拼好上下文再问模型"><rect x="90" y="8" width="180" height="50" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="28.79" font-size="14" text-anchor="middle" class="b">1 拼好上下文</text><text x="180" y="47.29" font-size="13.5" text-anchor="middle" class="s">说明、历史、工具清单</text><rect x="90" y="84" width="180" height="50" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="104.79" font-size="14" text-anchor="middle" class="b">2 问模型</text><text x="180" y="123.29" font-size="13.5" text-anchor="middle" class="s">下一步做什么？</text><rect x="8" y="160" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="88" y="180.79" font-size="14" text-anchor="middle" class="b">3 执行工具</text><text x="88" y="199.29" font-size="13.5" text-anchor="middle" class="s">读文件、跑测试</text><rect x="192" y="160" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="272" y="180.79" font-size="14" text-anchor="middle" class="b">5 停下交差</text><text x="272" y="199.29" font-size="13.5" text-anchor="middle" class="s">没有新的工具请求</text><rect x="8" y="236" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="88" y="256.79" font-size="14" text-anchor="middle" class="b">4 结果记进历史</text><text x="88" y="275.29" font-size="13.5" text-anchor="middle" class="s">报错也要记</text><path d="M180 58L180 78" class="ln"/><path d="M180 84L175.0 76.0L185.0 76.0Z" class="hd"/><path d="M130 134L104.534 156.07" class="ln"/><path d="M100 160L102.8 151.0L109.3 158.5Z" class="hd"/><path d="M230 134L257.343 156.216" class="ln"/><path d="M262 160L252.6 158.8L258.9 151.1Z" class="hd"/><path d="M88 210L88 230" class="ln"/><path d="M88 236L83.0 228.0L93.0 228.0Z" class="hd"/><path d="M168 262L180 262L180 222L356 222L356 33L276 33" class="ln"/><path d="M270 33L278.0 28.0L278.0 38.0Z" class="hd"/></svg><p class="n">harness 把说明、历史和工具清单拼在一起发给模型。模型只回一段文字，或者一个“我想调用某工具”的请求。</p></div><div class="hxf-p"><svg viewBox="0 0 360 292" role="img" aria-label="执行模型要求的工具"><rect x="90" y="8" width="180" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="28.79" font-size="14" text-anchor="middle" class="b">1 拼好上下文</text><text x="180" y="47.29" font-size="13.5" text-anchor="middle" class="s">说明、历史、工具清单</text><rect x="90" y="84" width="180" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="104.79" font-size="14" text-anchor="middle" class="b">2 问模型</text><text x="180" y="123.29" font-size="13.5" text-anchor="middle" class="s">下一步做什么？</text><rect x="8" y="160" width="160" height="50" rx="12" class="coral" stroke-width="1.6"/><text x="88" y="180.79" font-size="14" text-anchor="middle" class="b">3 执行工具</text><text x="88" y="199.29" font-size="13.5" text-anchor="middle" class="s">读文件、跑测试</text><rect x="192" y="160" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="272" y="180.79" font-size="14" text-anchor="middle" class="b">5 停下交差</text><text x="272" y="199.29" font-size="13.5" text-anchor="middle" class="s">没有新的工具请求</text><rect x="8" y="236" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="88" y="256.79" font-size="14" text-anchor="middle" class="b">4 结果记进历史</text><text x="88" y="275.29" font-size="13.5" text-anchor="middle" class="s">报错也要记</text><path d="M180 58L180 78" class="ln"/><path d="M180 84L175.0 76.0L185.0 76.0Z" class="hd"/><path d="M130 134L104.534 156.07" class="ln"/><path d="M100 160L102.8 151.0L109.3 158.5Z" class="hd"/><path d="M230 134L257.343 156.216" class="ln"/><path d="M262 160L252.6 158.8L258.9 151.1Z" class="hd"/><path d="M88 210L88 230" class="ln"/><path d="M88 236L83.0 228.0L93.0 228.0Z" class="hd"/><path d="M168 262L180 262L180 222L356 222L356 33L276 33" class="ln"/><path d="M270 33L278.0 28.0L278.0 38.0Z" class="hd"/></svg><p class="n">真正动手的是你的代码。要不要放行、超时多久、输出截多长，都在这一步决定。</p></div><div class="hxf-p"><svg viewBox="0 0 360 292" role="img" aria-label="把结果记进历史再回到第一步"><rect x="90" y="8" width="180" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="28.79" font-size="14" text-anchor="middle" class="b">1 拼好上下文</text><text x="180" y="47.29" font-size="13.5" text-anchor="middle" class="s">说明、历史、工具清单</text><rect x="90" y="84" width="180" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="104.79" font-size="14" text-anchor="middle" class="b">2 问模型</text><text x="180" y="123.29" font-size="13.5" text-anchor="middle" class="s">下一步做什么？</text><rect x="8" y="160" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="88" y="180.79" font-size="14" text-anchor="middle" class="b">3 执行工具</text><text x="88" y="199.29" font-size="13.5" text-anchor="middle" class="s">读文件、跑测试</text><rect x="192" y="160" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="272" y="180.79" font-size="14" text-anchor="middle" class="b">5 停下交差</text><text x="272" y="199.29" font-size="13.5" text-anchor="middle" class="s">没有新的工具请求</text><rect x="8" y="236" width="160" height="50" rx="12" class="coral" stroke-width="1.6"/><text x="88" y="256.79" font-size="14" text-anchor="middle" class="b">4 结果记进历史</text><text x="88" y="275.29" font-size="13.5" text-anchor="middle" class="s">报错也要记</text><path d="M180 58L180 78" class="ln"/><path d="M180 84L175.0 76.0L185.0 76.0Z" class="hd"/><path d="M130 134L104.534 156.07" class="ln"/><path d="M100 160L102.8 151.0L109.3 158.5Z" class="hd"/><path d="M230 134L257.343 156.216" class="ln"/><path d="M262 160L252.6 158.8L258.9 151.1Z" class="hd"/><path d="M88 210L88 230" class="ln"/><path d="M88 236L83.0 228.0L93.0 228.0Z" class="hd"/><path d="M168 262L180 262L180 222L356 222L356 33L276 33" class="ln"/><path d="M270 33L278.0 28.0L278.0 38.0Z" class="hd"/></svg><p class="n">成功和报错都写回历史，然后回到第一步。历史因此越来越长，这也是后面要压缩的原因。</p></div><div class="hxf-p"><svg viewBox="0 0 360 292" role="img" aria-label="没有新的工具请求时结束"><rect x="90" y="8" width="180" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="28.79" font-size="14" text-anchor="middle" class="b">1 拼好上下文</text><text x="180" y="47.29" font-size="13.5" text-anchor="middle" class="s">说明、历史、工具清单</text><rect x="90" y="84" width="180" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="104.79" font-size="14" text-anchor="middle" class="b">2 问模型</text><text x="180" y="123.29" font-size="13.5" text-anchor="middle" class="s">下一步做什么？</text><rect x="8" y="160" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="88" y="180.79" font-size="14" text-anchor="middle" class="b">3 执行工具</text><text x="88" y="199.29" font-size="13.5" text-anchor="middle" class="s">读文件、跑测试</text><rect x="192" y="160" width="160" height="50" rx="12" class="coral" stroke-width="1.6"/><text x="272" y="180.79" font-size="14" text-anchor="middle" class="b">5 停下交差</text><text x="272" y="199.29" font-size="13.5" text-anchor="middle" class="s">没有新的工具请求</text><rect x="8" y="236" width="160" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="88" y="256.79" font-size="14" text-anchor="middle" class="b">4 结果记进历史</text><text x="88" y="275.29" font-size="13.5" text-anchor="middle" class="s">报错也要记</text><path d="M180 58L180 78" class="ln"/><path d="M180 84L175.0 76.0L185.0 76.0Z" class="hd"/><path d="M130 134L104.534 156.07" class="ln"/><path d="M100 160L102.8 151.0L109.3 158.5Z" class="hd"/><path d="M230 134L257.343 156.216" class="ln"/><path d="M262 160L252.6 158.8L258.9 151.1Z" class="hd"/><path d="M88 210L88 230" class="ln"/><path d="M88 236L83.0 228.0L93.0 228.0Z" class="hd"/><path d="M168 262L180 262L180 222L356 222L356 33L276 33" class="ln"/><path d="M270 33L278.0 28.0L278.0 38.0Z" class="hd"/></svg><p class="n">模型不再要工具，循环就结束。步数、时间和花费的上限也会让它停，这些由你的代码说了算。</p></div></div><figcaption>一圈接一圈，直到该停。点按钮看每一步在干什么。</figcaption></figure>

图里要看的是回头那条箭头和几个出口：循环本身很短，出口才是设计的重点。

## 消息为什么越积越长？

调模型接口时，一般当它不记得上次聊过什么，历史要每次带上。第 5 次调用里，装着前 4 次的请求和结果。一个回合里调几百次工具，窗口是可能被撑满的。

这带来两个后果。一是花钱：重复发送的内容越来越长。二是省钱要靠缓存，而缓存很挑剔。提示词缓存只认一模一样的开头，所以 Codex 刻意让旧提示词成为新提示词的前缀，新内容只往后追加。中途改工具清单、换模型、改沙箱设置，都可能让缓存落空。沙箱或工作目录变了，Codex 会尽量追加一条新消息说明，避免回头改旧的。

所以你写循环时记一条：历史只追加，别随手改前面的内容。满了怎么办，看[压缩、清理和卸载怎么选](/wiki/harness-engineering/05-context-management-compaction)。

## 十几行伪代码长什么样？

```python
messages = [system_prompt, user_task]
for step in range(MAX_STEPS):
    if over_budget() or user_interrupted():
        return stop("limit")
    reply = model(messages, tools)
    messages.append(reply)
    if not reply.tool_calls:
        return verify_then_stop(reply)
    if repeated_3_times(reply.tool_calls):
        return ask_human(reply)
    for call in reply.tool_calls:
        ok, output = run_tool(call)
        messages.append(tool_result(call.id, output, is_error=not ok))
return stop("max_steps")
```

这是示意写法，函数要你自己实现。想要能直接跑的版本，看[从零写一个最小 Agent Harness](/wiki/harness-engineering/29-build-minimal-harness)。

注意一个细节：每个工具调用都要有一条对应的结果，失败了也要有。按 [Claude API 的工具调用文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)，结果消息要紧跟在请求后面，对不上号接口会报错。

## 工具报错为什么要喂回给模型？

因为报错往往就是下一步的线索。命令打错了、路径不存在、测试没过，人看到会改，模型看到也能改。你要是在 harness 里抛异常直接退出，等于学生刚做错一道题就把卷子收了。

做法是把错误内容当作工具结果发回去，在 Claude API 里再加上 `is_error: true`。报错写得越具体越好，比如“文件不存在，当前目录下有这几个文件”。

同时要设上限。模型可能换着花样重试，文档也提醒你限制重试次数。另外有一类错误不该甩给模型：密钥失效、磁盘满了、你自己代码的 bug。它改不了，应该停下来告诉人。

## 什么时候停？

最自然的停法是模型不再调用工具。Codex 的循环就是一直转到这时。可这只说明模型觉得可以了，和任务做没做完是两回事。

| 停止条件 | 防什么 | 触发后 |
|---|---|---|
| 没有工具调用 | 正常收尾 | 先验收再结束 |
| 步数上限 | 无限打转 | 停，交代进度 |
| 花费上限 | 账单失控 | 停，交代花费 |
| 时间上限 | 卡死、久等 | 停，保存状态 |
| 重复动作 | 原地踏步 | 问人 |
| 人打断 | 方向跑偏 | 听新指令 |

拿 [mini-swe-agent 的默认循环](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/agents/default.py)来说，它把步数、花费、墙钟时间都做成了配置项，连续 3 次回复格式不对也会退出。默认花费上限是 3.0，步数和时间默认是 0，也就是不限，用之前记得自己填。

重复动作检测不用做得很花。有篇论文读了 11 个编码智能体的源码，其中 OpenCode 的做法是[连续三次完全相同的工具调用就问用户](https://arxiv.org/html/2609.00006)，由人判断是不是 bug。论文还发现，当时的 Claude Code 和 Codex 并没有自动判断“是不是卡住了”的机制。它的建议是：复杂检测不急，便宜的上限一定要有。

人打断也得算在设计里。截至 2026 年 12 月的官方文档，Claude Code 里按 `Esc` 会立刻停下并取消正在跑的工具，直接打字回车则排队等当前工具跑完再读。

## 让模型说“我做完了”就收工，行不行？

小问答可以，改代码不行。这是最常见的误区：把停止条件整个交给模型一句话。它可能没跑测试，可能只修了一半。

稳妥的做法是在出口加一道确定性检查：测试过了吗，类型检查过了吗，要求的文件生成了吗。没过就把结果当新消息塞回去，让它接着干。这一步同样要有次数上限，否则一个永远过不了的测试能让它转到天荒地老。细讲见[智能体说做完了能信吗](/wiki/harness-engineering/19-self-verification-evaluator)。

另外两个误区：一是只设步数不设花费，几步超长上下文也能很贵；二是停下时只丢一句“超限”，不说做到哪了，下次只能从头来。

## 什么时候不需要循环？

步骤固定的事，用普通代码串起来就好。比如“读一封邮件、提取订单号、查库、回复”，顺序永远一样，让模型每次决定下一步只会多花钱、多出错。循环适合的是事先说不清要走几步的任务。零件层面的全貌可以回看 [harness 的七个子系统](/wiki/harness-engineering/03-agent-harness-components)。

## 今天就能做的一件事

打开你的循环代码（或常用工具的配置），找出它现在有几种停法。如果只有“模型不调工具了”这一种，先加一个步数上限，停下时打印最后三步做了什么。

跟着专题学的话，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F04-agent-loop)之后进度会保存下来，下次从断掉的地方接着看，免费的 AI 工程师学习内容也在里面。整体路线在 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)：看一个真实循环怎么拼提示词、怎么保住缓存。
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)：从使用者角度理解循环和打断。
- [Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)：工具结果和报错该按什么格式回传。
- [mini-swe-agent 默认智能体源码](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/agents/default.py)：很短的一份真实循环，上限和异常都看得见。
- [编码智能体 harness 解剖论文](https://arxiv.org/html/2609.00006)：对比各家循环和停止办法。
- [ReAct 论文](https://arxiv.org/abs/2210.03629)：推理和行动交替这个套路的出处之一。

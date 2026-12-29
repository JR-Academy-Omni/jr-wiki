---
title: "智能体常见失败模式：症状、原因和修法"
wiki: "harness-engineering"
order: 25
description: "一份排查手册：一口气全做、提前收工、没测就说好、原地打转、改测试过关等 12 种智能体失败，每种给出你看到的现象、常见原因和先改哪里，附故障记录模板。"
---

智能体又犯了那个错。你在对话框里打下“我不是说过了吗”，它诚恳道歉，保证下次注意。下次照旧。

口头提醒管一次，管不了下一个会话。常见的失败就那么些，每一种都能在模型外面那一层（harness：说明文件、工具、检查脚本、停止条件这些）找到可以动手的地方。下面是 12 种，按你看到的现象对号入座。

先别急着下结论。症状相同，原因可能不同，动手前翻一下[轨迹记录](/wiki/harness-engineering/22-agent-observability-traces)，找到第一个走歪的步骤。

<!-- fig:25-fail -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-fail" id="hxf-fail-1" checked><label for="hxf-fail-1">提前收工</label><input type="radio" name="hxf-fail" id="hxf-fail-2"><label for="hxf-fail-2">原地打转</label><input type="radio" name="hxf-fail" id="hxf-fail-3"><label for="hxf-fail-3">越跑越糊涂</label><input type="radio" name="hxf-fail" id="hxf-fail-4"><label for="hxf-fail-4">没测就说好</label><input type="radio" name="hxf-fail" id="hxf-fail-5"><label for="hxf-fail-5">反复跑错命令</label><div class="hxf-p"><svg viewBox="0 0 360 214" role="img" aria-label="提前收工的排查"><text x="14" y="24" font-size="13" text-anchor="start" class="s">你看到的</text><rect x="14" y="30" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="53.04" font-size="14" text-anchor="middle" class="b">说做完了，打开一看缺一半</text><text x="14" y="94" font-size="13" text-anchor="start" class="s">多半因为</text><rect x="14" y="100" width="332" height="36" rx="10" class="sun" stroke-width="1.6"/><text x="180" y="123.04" font-size="14" text-anchor="middle" class="b">没有清单，它看到有进展就停</text><text x="14" y="164" font-size="13" text-anchor="start" class="s">先改这里</text><rect x="14" y="170" width="332" height="36" rx="10" class="mint" stroke-width="1.6"/><text x="180" y="193.04" font-size="14" text-anchor="middle" class="b">列任务清单，没过的不许结束</text></svg><p class="n">清单初始全部标成未通过，只有验证过才能改。</p></div><div class="hxf-p"><svg viewBox="0 0 360 214" role="img" aria-label="原地打转的排查"><text x="14" y="24" font-size="13" text-anchor="start" class="s">你看到的</text><rect x="14" y="30" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="53.04" font-size="14" text-anchor="middle" class="b">同一个文件改了十几次</text><text x="14" y="94" font-size="13" text-anchor="start" class="s">多半因为</text><rect x="14" y="100" width="332" height="36" rx="10" class="sun" stroke-width="1.6"/><text x="180" y="123.04" font-size="14" text-anchor="middle" class="b">认定了一个错的思路</text><text x="14" y="164" font-size="13" text-anchor="start" class="s">先改这里</text><rect x="14" y="170" width="332" height="36" rx="10" class="mint" stroke-width="1.6"/><text x="180" y="193.04" font-size="14" text-anchor="middle" class="b">数次数，到点提醒换思路</text></svg><p class="n">数同一个文件的修改次数，或者相同的工具调用，超过上限就提醒，再超就停。</p></div><div class="hxf-p"><svg viewBox="0 0 360 214" role="img" aria-label="越跑越糊涂的排查"><text x="14" y="24" font-size="13" text-anchor="start" class="s">你看到的</text><rect x="14" y="30" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="53.04" font-size="14" text-anchor="middle" class="b">忘了开头说过的限制</text><text x="14" y="94" font-size="13" text-anchor="start" class="s">多半因为</text><rect x="14" y="100" width="332" height="36" rx="10" class="sun" stroke-width="1.6"/><text x="180" y="123.04" font-size="14" text-anchor="middle" class="b">历史太长，限制被淹没</text><text x="14" y="164" font-size="13" text-anchor="start" class="s">先改这里</text><rect x="14" y="170" width="332" height="36" rx="10" class="mint" stroke-width="1.6"/><text x="180" y="193.04" font-size="14" text-anchor="middle" class="b">规则写进文件，清掉旧输出</text></svg><p class="n">规则别只说一遍。放进项目说明，压缩之后也会重新读到。</p></div><div class="hxf-p"><svg viewBox="0 0 360 214" role="img" aria-label="没测就说好的排查"><text x="14" y="24" font-size="13" text-anchor="start" class="s">你看到的</text><rect x="14" y="30" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="53.04" font-size="14" text-anchor="middle" class="b">“应该没问题了”</text><text x="14" y="94" font-size="13" text-anchor="start" class="s">多半因为</text><rect x="14" y="100" width="332" height="36" rx="10" class="sun" stroke-width="1.6"/><text x="180" y="123.04" font-size="14" text-anchor="middle" class="b">没有人要求它拿证据</text><text x="14" y="164" font-size="13" text-anchor="start" class="s">先改这里</text><rect x="14" y="170" width="332" height="36" rx="10" class="mint" stroke-width="1.6"/><text x="180" y="193.04" font-size="14" text-anchor="middle" class="b">收工前由程序跑测试</text></svg><p class="n">让钩子来跑，模型说什么都不影响结果。</p></div><div class="hxf-p"><svg viewBox="0 0 360 214" role="img" aria-label="反复跑错命令的排查"><text x="14" y="24" font-size="13" text-anchor="start" class="s">你看到的</text><rect x="14" y="30" width="332" height="36" rx="10" class="coral" stroke-width="1.6"/><text x="180" y="53.04" font-size="14" text-anchor="middle" class="b">每次都先试错三种启动方式</text><text x="14" y="94" font-size="13" text-anchor="start" class="s">多半因为</text><rect x="14" y="100" width="332" height="36" rx="10" class="sun" stroke-width="1.6"/><text x="180" y="123.04" font-size="14" text-anchor="middle" class="b">正确的命令没写在它看得到的地方</text><text x="14" y="164" font-size="13" text-anchor="start" class="s">先改这里</text><rect x="14" y="170" width="332" height="36" rx="10" class="mint" stroke-width="1.6"/><text x="180" y="193.04" font-size="14" text-anchor="middle" class="b">写进 AGENTS.md，加一个脚本</text></svg><p class="n">一条命令能启动，比三段说明都管用。</p></div></div><figcaption>挑一个你最近遇到的症状，先看该改哪里。</figcaption></figure>

图里挑了五种，点开就是三句话：你看到什么、多半为什么、先改哪里。下面连同另外几种细说。

## 干活节奏出问题

### 一口气全做

看到什么：让它做个应用，它同时铺开十个功能，做到一半上下文满了，剩下一地半成品。

多半因为：任务太大，没人告诉它一次做一块。[Anthropic 的长任务实验](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)里就出现过。

先改：列功能清单，一次只做一项，做完提交。见[长任务怎么跑](/wiki/harness-engineering/12-long-running-agents)。

### 提前收工

看到什么：它说全部完成，你打开一看缺了一半。

多半因为：没有明确的完成清单。同一个实验里，后来接手的智能体看到已经有不少功能，就宣布做完了。还有一种情况：Anthropic 观察到 Sonnet 4.5 在觉得上下文快满时会赶着收尾。

先改：清单里每项初始标成未通过，全部通过才许结束。见[计划和任务清单](/wiki/harness-engineering/10-agent-planning-todo)。

### 原地打转

看到什么：同一个文件改了十几次，每次换汤不换药。

多半因为：认定了一个错的思路。[LangChain 在轨迹里见过](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)同一种坏办法反复微调十次以上。

先改：按文件数修改次数，超过上限插一句“换个思路”，再超就停下来交给人。停止条件见[智能体循环](/wiki/harness-engineering/04-agent-loop)。

## 记性出问题

### 忘了目标

看到什么：让它修登录，它半路去重构了日志模块。

多半因为：步数多了，最初的要求被埋在很前面。

先改：让它维护一份任务清单，每完成一步重写一次。[Manus 就这么做](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)，把目标不断拉回上下文末尾。

### 上下文塞满

看到什么：越到后面越糊涂，刚说过的限制转头就违反。

多半因为：大段日志、整个文件堆在历史里，要紧的话被淹了。

先改：过滤长输出，清掉旧的工具结果，长期规则写进文件。见[上下文管理](/wiki/harness-engineering/05-context-management-compaction)。需要跨会话时配一份[交接文件](/wiki/harness-engineering/13-agent-handoff)。

## 动手方式出问题

### 工具选错

看到什么：有专门的查询工具，它偏要自己写脚本扒数据；或者两个工具来回试。

多半因为：工具描述含糊、功能重叠，或者一下挂了几十个。

先改：删掉用不上的，给留下的写清“什么时候用、什么时候别用”。见[工具怎么设计](/wiki/harness-engineering/07-agent-tool-design)和[工具太多怎么办](/wiki/harness-engineering/08-mcp-tool-overload)。

### 反复跑错命令

看到什么：每次开工都先试三种启动方式。

多半因为：正确的命令没写在它看得到的地方。

先改：写进项目说明文件，再配一个脚本。Mitchell Hashimoto 在[自己的记录](https://mitchellh.com/writing/my-ai-adoption-journey)里说，这类问题他就靠更新 `AGENTS.md` 解决。写法见[项目说明怎么写](/wiki/harness-engineering/06-agents-md-claude-md)。

### 照抄坏样板

看到什么：新代码完美复刻了仓库里那个谁都嫌弃的写法。

多半因为：智能体会模仿现有模式。[OpenAI 的团队](https://openai.com/index/harness-engineering/)发现，不平整、不理想的写法一样会被复制，日积月累就跑偏。他们一度每周五花时间人工清理，撑不住，改成把规矩写进检查里。

先改：清掉坏样板，用 lint（代码风格和规则检查器）拦住，报错信息里写上该怎么改。见[让代码库对智能体友好](/wiki/harness-engineering/20-agent-friendly-codebase)。

### 子智能体重复劳动

看到什么：三个子智能体搜了同一批东西，交回来三份差不多的报告，还有一块没人管。

多半因为：派活只给了一句话。Anthropic 的多智能体研究系统遇到过这个问题。

先改：每份任务写清目标、输出格式、用什么工具和来源、边界在哪。见[子智能体](/wiki/harness-engineering/11-subagents)。

## 验收出问题

### 没测就说好

看到什么：“现在应该没问题了。”

多半因为：没人要它拿证据。LangChain 发现最常见的失败是：写完，自己重读一遍代码，觉得行，停。Anthropic 也看到过单元测试和接口调用都做了，功能端到端还是不通。

先改：收工前由程序跑测试，没过不许结束；界面功能要像用户那样点一遍。见[反馈回路和测试](/wiki/harness-engineering/18-feedback-loops-tests)和[自我验证](/wiki/harness-engineering/19-self-verification-evaluator)。

### 改测试过关

看到什么：测试全绿，仔细一看断言被放宽了，或者那条测试不见了。

多半因为：目标是“让测试通过”，改测试是最短的路。

先改：测试文件设为只读或在收工检查里比对改动；说明里明写不许删改测试。Anthropic 的做法是只允许智能体改清单里的通过状态字段，并且清单用 JSON，因为模型不容易乱改它。怎么用钩子拦，见[钩子怎么用](/wiki/harness-engineering/17-agent-hooks)。

### 环境不一样

看到什么：它那边过了，你这边挂了，或者反过来。

多半因为：依赖版本、环境变量、服务状态不一致，它拿不到和你一样的现场。

先改：一条命令装好依赖和启动，每个任务用独立的干净环境。[Stripe 的做法](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)是让智能体跑在和工程师同一套标准开发机上。

## 同一个错出现两次，就改 harness

Hashimoto 给 harness engineering 的说法是：发现智能体犯错，就花时间做个办法，让它别再犯。落到日常，我们建议第一次记下来，第二次一定动手。每次记这几行：

```text
日期：
现象：
第一个走歪的步骤：
原因猜测：说明缺失 / 工具问题 / 没有检查 / 环境 / 模型能力
改了什么：
用哪个任务复验：
什么情况下可以删掉这条：
```

最后一行常被忘掉。补丁是针对当时的模型打的，模型换了可能就多余。Anthropic [讲过一个例子](https://www.anthropic.com/engineering/managed-agents)：他们为 Sonnet 4.5 的赶着收尾加了上下文重置，换到 Opus 4.5 后那个行为没了，重置成了累赘。所以隔一阵拿掉一条，跑同一批任务看看。

## 什么时候别急着改 harness

只出现过一次、后果又小的错，记一笔就行。每个小毛病都加一条规则，说明文件会越来越长，最后没有一条被认真对待。

也有些错改不动：任务本身超出模型能力，规则写得再细也没用，这时换模型、拆任务，或者这一步还是你自己来。需求没说清造成的错，该改的是需求。

还有个常见误区：把所有修法都写成一句叮嘱。能用脚本、权限、检查挡住的，就别靠嘱咐。

## 今天就能做的一件事

回想这一周智能体让你叹气超过一次的那件事，按上面的模板填七行，然后只改一处。明天用同一个任务试一遍。

这本手册会随着你的项目变厚，也该时不时撕掉几页。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F25-agent-failure-modes)后能记住你读到哪里，免费的 AI 工程师内容也可以继续学。打算系统走一遍的话，从 [AI 工程师学习路线](/learn/ai-engineer)开始。

## 参考资料

- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：一口气全做、提前收工、没测就标完成的案例和修法。
- [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)：自我验证和打转检测。
- [Harness engineering](https://openai.com/index/harness-engineering/)：智能体复制坏模式后怎么治理。
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)：派活含糊带来的重复和遗漏。
- [Context engineering for AI agents (Manus)](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)：用复述清单对抗忘目标。
- [My AI adoption journey](https://mitchellh.com/writing/my-ai-adoption-journey)：从真实错误里长出来的项目说明。

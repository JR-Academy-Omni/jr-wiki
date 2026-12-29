---
title: "怎么评测 Agent Harness？任务集、指标和对比方法"
wiki: "harness-engineering"
order: 21
description: "固定模型只改 harness，从 20 到 50 个真实失败任务起步，每次干净环境、多跑几次，看通过率和轨迹。附任务模板、对比步骤和分数飘动的常见原因。"
---

你改了项目说明，加了个钩子，感觉智能体“好像聪明了一点”。过两天又觉得它变笨了。到底有没有用，你说不上来，同事问起来你也只能耸耸肩。

评测 harness（模型外面那一整层）的办法其实很朴素：固定模型，固定一批任务，只改 harness 里的一处，前后各跑多次，比结果。麻烦在细节上：任务怎么挑、跑几次、分数差多少才算数。

## 先把几个词对齐

Anthropic 的[评测指南](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)给了一套用法，很多工具也这么叫：

| 词 | 意思 | 拿修 bug 来说 |
|---|---|---|
| 任务 task | 一道题，带验收标准 | 修好折扣算错 |
| 试次 trial | 做一次这道题 | 第 3 次尝试 |
| 评分器 grader | 打分的逻辑 | 跑测试 |
| 轨迹 transcript | 全过程记录 | 每次工具调用 |
| 结果 outcome | 环境最后的状态 | 代码是否真改对 |

轨迹和结果要分清。智能体说“订好票了”是轨迹里的一句话，数据库里有没有那条订单才是结果。评分尽量盯结果。

<!-- fig:21-eval -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-eval" id="hxf-eval-1" checked><label for="hxf-eval-1">单次 90%</label><input type="radio" name="hxf-eval" id="hxf-eval-2"><label for="hxf-eval-2">单次 70%</label><input type="radio" name="hxf-eval" id="hxf-eval-3"><label for="hxf-eval-3">单次 50%</label><div class="hxf-p"><svg viewBox="0 0 360 262" role="img" aria-label="单次成功率 90% 时，重复次数越多，至少成功一次的概率上升，次次成功的概率下降"><rect x="26" y="55" width="22.0" height="135" rx="4" class="f-sky"/><text x="37" y="50" font-size="13" text-anchor="middle">90</text><rect x="52" y="55" width="22.0" height="135" rx="4" class="f-coral"/><text x="63" y="50" font-size="13" text-anchor="middle">90</text><text x="50" y="208" font-size="13" text-anchor="middle" class="s">1 次</text><rect x="91" y="41.5" width="22.0" height="148.5" rx="4" class="f-sky"/><text x="102" y="36.5" font-size="13" text-anchor="middle">99</text><rect x="117" y="68.5" width="22.0" height="121.5" rx="4" class="f-coral"/><text x="128" y="63.5" font-size="13" text-anchor="middle">81</text><text x="115" y="208" font-size="13" text-anchor="middle" class="s">2 次</text><rect x="156" y="40.15" width="22.0" height="149.85" rx="4" class="f-sky"/><text x="167" y="35.15" font-size="13" text-anchor="middle">100</text><rect x="182" y="80.65" width="22.0" height="109.35" rx="4" class="f-coral"/><text x="193" y="75.65" font-size="13" text-anchor="middle">73</text><text x="180" y="208" font-size="13" text-anchor="middle" class="s">3 次</text><rect x="221" y="40.0015" width="22.0" height="149.999" rx="4" class="f-sky"/><text x="232" y="35.0015" font-size="13" text-anchor="middle">100</text><rect x="247" y="101.426" width="22.0" height="88.5735" rx="4" class="f-coral"/><text x="258" y="96.4265" font-size="13" text-anchor="middle">59</text><text x="245" y="208" font-size="13" text-anchor="middle" class="s">5 次</text><rect x="286" y="40" width="22.0" height="150" rx="4" class="f-sky"/><text x="297" y="35" font-size="13" text-anchor="middle">100</text><rect x="312" y="125.43" width="22.0" height="64.5701" rx="4" class="f-coral"/><text x="323" y="120.43" font-size="13" text-anchor="middle">43</text><text x="310" y="208" font-size="13" text-anchor="middle" class="s">8 次</text><rect x="24" y="226" width="14.0" height="14" rx="4" class="f-sky"/><text x="46" y="238" font-size="13.5" text-anchor="start">至少成功一次</text><rect x="184" y="226" width="14.0" height="14" rx="4" class="f-coral"/><text x="206" y="238" font-size="13.5" text-anchor="start">次次都成功</text></svg><p class="n">看着很稳。真要连续跑 8 次都不出错，只剩四成多。无人值守的任务要看红色这根。</p></div><div class="hxf-p"><svg viewBox="0 0 360 262" role="img" aria-label="单次成功率 70% 时，重复次数越多，至少成功一次的概率上升，次次成功的概率下降"><rect x="26" y="85" width="22.0" height="105" rx="4" class="f-sky"/><text x="37" y="80" font-size="13" text-anchor="middle">70</text><rect x="52" y="85" width="22.0" height="105" rx="4" class="f-coral"/><text x="63" y="80" font-size="13" text-anchor="middle">70</text><text x="50" y="208" font-size="13" text-anchor="middle" class="s">1 次</text><rect x="91" y="53.5" width="22.0" height="136.5" rx="4" class="f-sky"/><text x="102" y="48.5" font-size="13" text-anchor="middle">91</text><rect x="117" y="116.5" width="22.0" height="73.5" rx="4" class="f-coral"/><text x="128" y="111.5" font-size="13" text-anchor="middle">49</text><text x="115" y="208" font-size="13" text-anchor="middle" class="s">2 次</text><rect x="156" y="44.05" width="22.0" height="145.95" rx="4" class="f-sky"/><text x="167" y="39.05" font-size="13" text-anchor="middle">97</text><rect x="182" y="138.55" width="22.0" height="51.45" rx="4" class="f-coral"/><text x="193" y="133.55" font-size="13" text-anchor="middle">34</text><text x="180" y="208" font-size="13" text-anchor="middle" class="s">3 次</text><rect x="221" y="40.3645" width="22.0" height="149.636" rx="4" class="f-sky"/><text x="232" y="35.3645" font-size="13" text-anchor="middle">100</text><rect x="247" y="164.79" width="22.0" height="25.2105" rx="4" class="f-coral"/><text x="258" y="159.79" font-size="13" text-anchor="middle">17</text><text x="245" y="208" font-size="13" text-anchor="middle" class="s">5 次</text><rect x="286" y="40.0098" width="22.0" height="149.99" rx="4" class="f-sky"/><text x="297" y="35.0098" font-size="13" text-anchor="middle">100</text><rect x="312" y="181.353" width="22.0" height="8.6472" rx="4" class="f-coral"/><text x="323" y="176.353" font-size="13" text-anchor="middle">6</text><text x="310" y="208" font-size="13" text-anchor="middle" class="s">8 次</text><rect x="24" y="226" width="14.0" height="14" rx="4" class="f-sky"/><text x="46" y="238" font-size="13.5" text-anchor="start">至少成功一次</text><rect x="184" y="226" width="14.0" height="14" rx="4" class="f-coral"/><text x="206" y="238" font-size="13.5" text-anchor="start">次次都成功</text></svg><p class="n">多试几次几乎总能成，可每次都成很难。人盯着用没问题，放手让它跑就不行。</p></div><div class="hxf-p"><svg viewBox="0 0 360 262" role="img" aria-label="单次成功率 50% 时，重复次数越多，至少成功一次的概率上升，次次成功的概率下降"><rect x="26" y="115" width="22.0" height="75" rx="4" class="f-sky"/><text x="37" y="110" font-size="13" text-anchor="middle">50</text><rect x="52" y="115" width="22.0" height="75" rx="4" class="f-coral"/><text x="63" y="110" font-size="13" text-anchor="middle">50</text><text x="50" y="208" font-size="13" text-anchor="middle" class="s">1 次</text><rect x="91" y="77.5" width="22.0" height="112.5" rx="4" class="f-sky"/><text x="102" y="72.5" font-size="13" text-anchor="middle">75</text><rect x="117" y="152.5" width="22.0" height="37.5" rx="4" class="f-coral"/><text x="128" y="147.5" font-size="13" text-anchor="middle">25</text><text x="115" y="208" font-size="13" text-anchor="middle" class="s">2 次</text><rect x="156" y="58.75" width="22.0" height="131.25" rx="4" class="f-sky"/><text x="167" y="53.75" font-size="13" text-anchor="middle">88</text><rect x="182" y="171.25" width="22.0" height="18.75" rx="4" class="f-coral"/><text x="193" y="166.25" font-size="13" text-anchor="middle">12</text><text x="180" y="208" font-size="13" text-anchor="middle" class="s">3 次</text><rect x="221" y="44.6875" width="22.0" height="145.312" rx="4" class="f-sky"/><text x="232" y="39.6875" font-size="13" text-anchor="middle">97</text><rect x="247" y="185.312" width="22.0" height="4.6875" rx="4" class="f-coral"/><text x="258" y="180.312" font-size="13" text-anchor="middle">3</text><text x="245" y="208" font-size="13" text-anchor="middle" class="s">5 次</text><rect x="286" y="40.5859" width="22.0" height="149.414" rx="4" class="f-sky"/><text x="297" y="35.5859" font-size="13" text-anchor="middle">100</text><rect x="312" y="189.414" width="22.0" height="0.585938" rx="4" class="f-coral"/><text x="323" y="184.414" font-size="13" text-anchor="middle">&lt;1</text><text x="310" y="208" font-size="13" text-anchor="middle" class="s">8 次</text><rect x="24" y="226" width="14.0" height="14" rx="4" class="f-sky"/><text x="46" y="238" font-size="13.5" text-anchor="start">至少成功一次</text><rect x="184" y="226" width="14.0" height="14" rx="4" class="f-coral"/><text x="206" y="238" font-size="13.5" text-anchor="start">次次都成功</text></svg><p class="n">抛硬币的水平。跑一次就下结论，结论本身也是抛硬币。</p></div></div><figcaption>数字是百分比，按每次互相独立直接算出来。同一个成功率，看你要“能成”还是“次次成”。</figcaption></figure>

图里三个标签页是单次成功率 90%、70%、50% 三种情况。蓝色是重复几次里至少成一次的概率，红色是次次都成的概率，次数越多两根分得越开。图按每次互相独立直接算出来，用来看趋势。

这就是两个常见指标。pass@k 问 k 次里能不能至少成一次，适合有人挑结果的场景。pass^k 问 k 次是不是全成，适合放手让它跑的场景。单次 75% 的智能体，连做 3 次全对只有大约 42%。

## 任务集从真实失败里来

不用等攒够几百题。指南的建议是 20 到 50 个从真实失败里提炼的简单任务就是很好的开头：早期改动效果往往明显，小样本也看得出来。

来源现成：你手动验证过的场景、缺陷记录、上周让你叹气的那几次会话。每个任务写成一个小文件，下面这个格式是给你起步用的，字段随便改：

```yaml
id: discount-rounding
repo_commit: <固定的提交号>
prompt: |
  订单满减后金额偶尔差一分钱，修好它。
check: pnpm vitest run tests/acceptance/discount.test.ts
limits:
  max_turns: 30
  timeout_minutes: 15
source: 某次会话里只改了显示，没改计算
```

两个检验标准。两个懂行的人看结果，判通过还是失败应该一致。再给每题备一份参考解法，让它过一遍评分器，证明题是可解的、评分器没配错。

也要放反例。只考“该搜索时有没有搜”，你会调出一个什么都搜的智能体。

能用程序判的就用程序判。非要让模型打分，评分标准写清楚、和人工结果对一对，做法见[自查和评审智能体](/wiki/harness-engineering/19-self-verification-evaluator)。

## 对比怎么跑

1. 记下基线：模型名、harness 的提交号、任务集版本
2. 每次试次从干净环境开始
3. 每题跑多次，比如 5 次
4. 只改一处，其余原样
5. 新旧两版同一时段、同样的机器配置下跑
6. 比通过率，再比轮数、token、耗时
7. 挑几条轨迹读

干净环境这条常被忽略。上一次留下的文件和缓存会让失败扎堆，也可能让分数虚高。Anthropic 内部就见过 Claude 靠翻上一次试次留下的 git 历史占到便宜。

容器化批量跑可以看 [Harbor](https://github.com/laude-institute/harbor)，它是 Terminal-Bench 作者做的框架，Terminal-Bench 2.0 的官方运行器。自己写脚本也行，[动手比较两套 Harness](/wiki/harness-engineering/32-harness-eval-tutorial) 从零带你写一个。

## 分数差几分，可能只是机器不一样

Anthropic 做过一个[实验](https://www.anthropic.com/engineering/infrastructure-noise)：Terminal-Bench 2.0，同一个 Claude 模型、同一套 harness、同一批任务，只改容器的资源配置，最宽和最严之间差了 6 个百分点。他们还提到观察到通过率随一天里的时间波动，但没有正式量化。他们的建议是，配置没对齐时，榜单上 3 个百分点以内的差距要打问号。

小任务集抖得更厉害。20 题各跑 5 次一共 100 个试次，就算假设彼此独立，通过率 60% 时的误差范围也有正负 10 个点左右。从 60% 涨到 65%，先别庆祝。

一个省事的自检：同一套配置原样跑两遍。两遍之间差多少，就是你现在的噪声底线。

## 别只看总分

总分告诉你好了还是坏了，轨迹告诉你为什么。失败时读一读：是智能体真做错了，还是评分器冤枉了它？Anthropic 举过例子，一个模型在某评测上最初只有 42%，有研究员发现评分过死、题目含糊等问题，修掉并放宽脚手架后到了 95%。

轨迹怎么记、怎么读，见[轨迹和可观测性](/wiki/harness-engineering/22-agent-observability-traces)。

LangChain 的做法可以参考：固定模型 `gpt-5.2-codex`，只改系统提示、工具和中间件，用轨迹分析找失败原因。他们[自报](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) Terminal-Bench 2.0 从 52.8% 升到 66.5%。他们也提醒，针对某一道题过拟合的改动，会让别的题退步。

防过拟合，就把任务分两堆。一堆平时调，另一堆留着，改完一轮才跑一次。调的那堆涨了、留的那堆没动，多半是在背题。

另外分清两类集合：能力题考“能不能做到”，通过率低才有爬升空间；回归题考“以前会的还会不会”，应该接近全过。

## 上线之后看什么

离线题再好也只是近似。Cursor 还在线上做 A/B，看延迟、token 效率、工具调用次数，也看[保留率](https://cursor.com/blog/continually-improving-agent-harness)：智能体写的代码过一段时间还有多少留在用户仓库里。

小团队可以用土办法：合并前人改了多少行、多少任务中途被接手、同类错误这周出现几次。

## 几个容易踩的坑

**只跑一次就下结论。** 模型每次输出都有波动，一次成功可能是运气，一次失败也一样。

**一口气改五处。** 分数涨了，你不知道功劳是谁的，说不定其中两处在帮倒忙。

**要求固定的工具调用顺序。** 指南提醒这样太死，智能体常能找到你没想到的可行路径。评产出，少管它走哪条路。

**全对了还守着同一批题。** 任务集接近满分后，只能帮你发现退步，看不出进步。从新的失败里补难一点的题。

## 什么时候不用正经评测

一个人用、改的只是说明里的一句话，跑两三个熟悉的任务看看就行。多试次很烧 token，规模要配得上决定的分量。但只要改动会影响一群人，或者你要换模型，任务集就值得建。

## 今天就能做的一件事

建一个 `evals/` 目录，把最近三次智能体翻车写成三个任务文件，各配一条检查命令。三题不够下结论，可它让下一次“好像变好了”有地方验证。

打算系统练评测的话，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F21-harness-evals)，学习记录会保留，也能继续学免费的 AI 工程师内容。想看评测在整条路线里的位置，去 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：术语、评分器和从零起步的步骤。
- [Infrastructure noise in agentic coding evals](https://www.anthropic.com/engineering/infrastructure-noise)：资源配置怎么让分数漂移。
- [Improving Deep Agents](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)：固定模型改 harness 的完整例子。
- [Continually improving our agent harness](https://cursor.com/blog/continually-improving-agent-harness)：离线评测加线上指标。
- [Harbor](https://github.com/laude-institute/harbor)：在容器里批量跑任务的工具。

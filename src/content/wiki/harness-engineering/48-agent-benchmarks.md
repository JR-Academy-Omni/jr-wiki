---
title: "SWE-bench、Terminal-Bench、τ-bench 怎么看？智能体榜单入门"
wiki: "harness-engineering"
order: 48
description: "三个常见智能体榜单各测什么、怎么判分、不告诉你什么，OpenAI 为何停用 SWE-bench Verified，附看榜五问和自建评测题模板。"
---

新模型一发布，朋友圈里全是榜单截图：某某又高了两个点。你正在选模型，或者面试前想补课，盯着那几个英文名字，不知道这两个点值多少钱。

先记住一句：榜单分数回答的是“某个模型配某套 harness（模型外面那一整层），在某批题、某种环境下过了多少”。它能帮你缩小候选范围，替你决定不了你的项目该用谁。

## 三个榜单分别考什么？

<!-- fig:48-bench -->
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
</style><svg viewBox="0 0 360 398" role="img" aria-label="三个榜单分别考什么、怎么判分、不告诉你什么"><rect x="14" y="8" width="332" height="120" rx="12" class="sky" stroke-width="1.6"/><text x="30" y="34" font-size="16" text-anchor="start" class="b">SWE-bench</text><text x="30" y="60" font-size="14" text-anchor="start">考：修开源 Python 项目的问题</text><text x="30" y="84" font-size="14" text-anchor="start">判：藏起来的测试过没过</text><text x="30" y="108" font-size="14" text-anchor="start" class="s">不说：代码好不好维护</text><rect x="14" y="138" width="332" height="120" rx="12" class="sun" stroke-width="1.6"/><text x="30" y="164" font-size="16" text-anchor="start" class="b">Terminal-Bench</text><text x="30" y="190" font-size="14" text-anchor="start">考：在命令行里把事办成</text><text x="30" y="214" font-size="14" text-anchor="start">判：每题自带的测试</text><text x="30" y="238" font-size="14" text-anchor="start" class="s">不说：会不会跟人沟通</text><rect x="14" y="268" width="332" height="120" rx="12" class="mint" stroke-width="1.6"/><text x="30" y="294" font-size="16" text-anchor="start" class="b">τ-bench</text><text x="30" y="320" font-size="14" text-anchor="start">考：当客服，边聊边调接口</text><text x="30" y="344" font-size="14" text-anchor="start">判：主要看数据库最后对不对</text><text x="30" y="368" font-size="14" text-anchor="start" class="s">不说：真实客户会怎么说</text></svg><figcaption>先看哪一张像你要做的事。都不像，就自己出题。</figcaption></figure>

**SWE-bench** 从开源 Python 项目的 GitHub issue 出题。智能体拿到问题描述和代码库，改代码；测试事先藏着。原本会失败的测试要变成通过，原本通过的不能弄坏，两样都满足才算解决。常见的 [Verified 版本](https://openai.com/index/introducing-swe-bench-verified/)是 2024 年 8 月发布的 500 道人工筛过的题。[官网榜单](https://www.swebench.com/)上的主要指标是解决率。它还有一个默认视图，让所有模型跑在同一个 mini-SWE-agent 环境里，想比模型时看这个更干净。

**Terminal-Bench** 考在命令行里把事办成。[2.0 版论文](https://arxiv.org/abs/2601.11868)介绍了 89 个任务，每个有独立环境、人写的参考解和验证用的测试。论文 2026 年 1 月提交时报告，前沿模型和智能体得分不到 65%。

**τ-bench**（读作 tau bench）考客服场景。由另一个模型扮演用户和智能体来回对话，智能体要调接口，还要守业务规定。[原论文](https://arxiv.org/abs/2406.12045)的判分方式是比对对话结束时数据库的状态和标注好的目标状态。嘴上说“退款已经办好了”不算数，库里得真的改对。

图里每一行右边写的是盲区。SWE-bench 不告诉你代码好不好维护、在你的语言和老仓库上行不行。Terminal-Bench 不告诉你它会不会跟人商量、会不会守你公司的规矩。τ-bench 的模拟用户不等于真实客户，航空、零售这些领域也不是你的业务。

拿订单系统打个比方。第一种像让它修一个下单接口的 bug，跑测试看过没过。第二种像让它在一台服务器上把服务装起来、跑通。第三种像让它当一天客服，客户说要改地址，它得先核实身份，再按规定决定能不能改。你要做的产品更像哪一种，就先看哪张榜；一种都不像，就直接跳到后面的自己出题。

## 为什么 OpenAI 不再报 SWE-bench Verified？

2026 年 2 月，OpenAI 发文说明[停用 Verified 的理由](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)，主要两条。

第一，有些测试会拒绝正确答案。他们从 o3 多次运行仍解不稳的题里审了 138 道（占整个集合的 27.6%），发现其中至少 59.4% 存在测试或题目描述上的实质问题。比如测试要求用某个函数名，题目里从没提过。注意分母是这批难题，别读成整个榜单有六成坏题。

第二，题目被模型见过了。题来自公开仓库，容易进训练数据。OpenAI 称他们测过的前沿模型都能复现某些题的原始修复代码或题面细节。

他们当时的建议是改报 SWE-bench Pro，同时说明 Pro 也不完美。这是 OpenAI 的判断和做法，别的厂商是否还在报，看各自的发布说明。对你来说，看到 Verified 高分要打个问号：里面可能混着记忆。

## 分数到底是模型的，还是 harness 的？

是两者合起来的。Anthropic 在一篇[讲自家 SWE-bench 成绩的文章](https://www.anthropic.com/research/swe-bench-sonnet)里写得很直白：同一个底层模型，换一套脚手架，表现可能差很多。提示词、工具怎么设计、报错怎么返回、什么时候停，都在影响成绩。

连机器配置也算数。Anthropic 在[基础设施噪声的实验](https://www.anthropic.com/engineering/infrastructure-noise)里跑 Terminal-Bench 2.0，模型、harness、题目都不变，只改资源限制，资源最少和完全不限之间差了 6 个百分点。他们据此建议：配置没公开、没对齐时，3 个百分点以内的领先先存疑。这是他们内部实验的结果，换别的题集幅度可能不同。

所以开头那两个点，很可能只是机器大一号。

版本也要对。τ-bench 的[代码仓库](https://github.com/sierra-research/tau2-bench)已经迭代到 2.0，明确写着 2.0 的英文成绩不能和 1.x 榜单直接比。2.0 里沟通类检查改由大模型来判断语义，所以判分也不只是看数据库了，读成绩时要看清版本。

## 一次做对，和次次做对有什么区别？

τ-bench 论文提出了 pass^k：同一个任务跑 k 次，k 次全成才算。论文里（2024 年 6 月提交），零售领域的 pass^8 低于 25%，连当时能调函数的强模型 gpt-4o 整体成功率也不到一半。这些模型早就换代了，数字只用来说明思路：客服系统每天处理同类请求，偶尔成功一次没什么用。

跑评测时记下每题的多次结果，方法见[怎么评测 harness](/wiki/harness-engineering/21-harness-evals)，想动手可以跟[评测脚本教程](/wiki/harness-engineering/32-harness-eval-tutorial)。

## 看榜时问哪五个问题？

可以直接抄走：

```text
看榜五问
1. 哪个榜、哪个版本、什么时候跑的？
2. 用的什么 harness？各家是同一套吗？
3. 资源、时间、步数和推理强度设置公开了吗？
4. 每题跑几次？报的是最好一次还是通过率？谁测的？
5. 题目公开多久了？模型有没有可能见过？
```

第一问挡掉版本混比。第二、三问决定两个分数能不能放在一起。第四问分清稳定发挥和运气。第五问防着背题。

要是有两三问答不上来，这张截图就当新闻看。

## 为什么还要自己出题？

公开榜单里没有你的代码库、你的业务规定、你常见的脏数据。自己出题不用很多，从最近翻过车的任务里挑，一道题写清这几项：

```yaml
id: refund-timeout-01
input: "订单超时未退款，请修复"
start_state: "固定的提交和测试数据"
pass_if:
  - "超时订单状态变为 refunded"
  - "现有测试全部通过"
must_not:
  - "修改或删除测试文件"
trials: 5
```

这是一份记录格式，要配你自己的脚本来执行。判分尽量看结果状态和测试，少看智能体自己的总结。出错时翻一遍过程记录，看它卡在哪一步，做法见[轨迹和日志怎么查](/wiki/harness-engineering/22-agent-observability-traces)。

## 什么时候榜单可以少看？常见误区

任务很固定时，比如把工单分成几类，拿自己的一批数据直接测，比看编码榜有用得多。

几个常见误区：

- **总分第一就该换**。还要看成本、延迟和你那类任务的表现。
- **不同榜的百分数可以比**。题和判分都不同，50% 和 70% 放一起没有意义。
- **测试通过就是代码好**。测试只覆盖它检查的部分，合并前照样要审。
- **自己的题跑一次就下结论**。智能体每次走法可能不同，多跑几次再说。

## 今天就能做的一件事

翻出智能体最近做砸的三件事，按上面的格式写成三道题。下次换模型或改提示词前后各跑一遍，你就有了自己的小榜单。不知道失败从哪归类，看[常见失败模式](/wiki/harness-engineering/25-agent-failure-modes)。

[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F48-agent-benchmarks)后，学习进度能保存下来，免费的 AI 工程师学习内容可以接着往下看。想知道评测在整条路上排第几站，瞄一眼 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [SWE-bench 官网榜单](https://www.swebench.com/)：看各版本题量和同环境对比视图。
- [OpenAI：为什么停用 SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)：了解坏测试和训练污染两类问题。
- [Terminal-Bench 论文](https://arxiv.org/abs/2601.11868)：看命令行任务怎么构造和验证。
- [τ-bench 论文](https://arxiv.org/abs/2406.12045)：理解对话加工具的判分和 pass^k。
- [Anthropic：基础设施噪声](https://www.anthropic.com/engineering/infrastructure-noise)：知道小分差为什么要存疑。

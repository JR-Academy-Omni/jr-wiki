---
title: "METR 时间跨度是什么：AI 能独立做完多长的任务，这个数怎么读"
wiki: "ai-evals-safety-guide"
order: 3
description: "METR 时间跨度是用人类专家做完要多久来衡量 AI 能啃下多难的任务。50% 表示预计成功一半，它不是 AI 连续运行的时长，也不代表能替代同样时长的工作。"
---

**快速回答**

METR 时间跨度（time horizon）说的是：按人类专家做完要花多久来排任务难度，AI 在多长的任务上还能有一定的成功把握。“50% 时间跨度 2 小时”指的是任务长度，不是 AI 干了 2 小时。

- 时间的尺子是人类专家的用时，不是 AI 的运行时间
- 常见的有 50% 和 80% 两档成功率
- 任务以软件工程、机器学习、网络安全为主
- 误差范围很宽，长任务那一头尤其要小心
- 基准分高，不等于你的工作能快同样多

## METR 时间跨度到底量的是什么？

METR 是一家研究 AI 能力的非营利机构。它提的这个指标，官方定义是：在给定的可靠度下，预计 AI 智能体能做成功的任务有多长，长度按人类专家的完成时间算。

打个比方，这像健身房的杠铃片。“能举 80 公斤”说的是重量有多大，不是你举了多久。时间跨度里的“2 小时”也一样，它是任务的“分量”。

那 AI 做 2 小时的任务要跑多久？METR 说因模型和配置而异，但在做成功的任务上，AI 通常比人快好几倍。官方页面没有给出一个固定用时。

这里的“智能体”（agent）指能自己调用工具、一步步把事情做完的 AI，不只是聊天回一句话。

## 这个数是怎么算出来的？

分三步走，不难懂。

<!-- figure:how-it-works -->
<div class="jrf" role="group" aria-label="尺子是人的用时，不是 AI 的用时"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">尺子是人的用时，不是 AI 的用时</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>给任务称重</b><span>量出人类专家做完要多久</span></li><li class="t-sky"><span class="jrf-n">2</span><b>AI 做同批题</b><span>每题独立跑多次并查钻空子</span></li><li class="t-mint"><span class="jrf-n">3</span><b>拟合曲线</b><span>任务越长，成功概率越低</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>读出跨度</b><span>曲线与 50% 或 80% 相交处</span></li></ol><p class="jrf-c">从左到右看：先量任务，再测 AI，最后在曲线上读数。依据 METR 时间跨度页面。</p></div>
<!-- /figure -->

第一步是给任务“称重”。多数任务会请人类专业人士来做，取成功者用时的几何平均（一种不容易被个别超长用时带偏的平均法）。部分任务没有可靠的实测，就用专家估计等办法。

这些参与者多数读过全球排名前 100 的大学，平均约有 5 年相关经验。

这把尺子本身也有偏差。METR 说人类用时很可能被高估了，因为参与者对任务背景的了解，远不如天天干这活的专业人士。熟手做起来，多半用不了那么久。

第二步让 AI 做同一批任务。METR 介绍，每个任务独立跑 6 次，还会检查有没有“钻空子”拿分的情况。

第三步拟合一条逻辑曲线（一条 S 形的线）：任务越长，成功概率越低。曲线跟 50% 那条水平线相交的位置，就是 50% 时间跨度。

## 50% 和 80% 时间跨度有什么区别？

换的只是“要多有把握”。80% 时间跨度，是曲线跟 80% 相交的位置。要求越严，对应的任务就越短。

50% 听着像抛硬币，也确实不够你放心交活。但要注意，它不等于“每个 2 小时任务都有一半机会成功”。

METR 举过 GPT-5 智能体的例子，时间跨度约 2 小时 17 分。在人类要花 90 分钟到 3 小时的任务里，约三分之一它次次成功，约三分之一次次失败，剩下三分之一时成时败。

所以别把 50% 理解成均匀的运气。更像考试偏科：有的题型稳过，有的题型怎么考都挂。

那为什么不报 99%？METR 的解释是要测准它得有多得多的短任务，结果也更容易被方法选择或坏掉的题目影响。

## “2 小时时间跨度”能推出什么，不能推出什么？

假设你要让智能体修一个项目里的 bug。一位刚接手、不熟代码的工程师大概要 2 小时，手上的模型时间跨度也在 2 小时左右。

能推的是：这类写得清楚、能自动验收的软件任务，它有机会做成，值得一试。METR 的任务正是这种自成一体、成功标准明确的题。

不能推的东西多得多。先看下面这张清单，拿你手上的活对一对。

<!-- figure:can-infer -->
<div class="jrf" role="group" aria-label="勾得越多，时间跨度对你的活越有参考价值"><p class="jrf-t">勾得越多，时间跨度对你的活越有参考价值 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-aesg03-can-infer-1"><label for="jrf-aesg03-can-infer-1">属于软件工程、机器学习或网络安全类</label></div><div><input type="checkbox" id="jrf-aesg03-can-infer-2"><label for="jrf-aesg03-can-infer-2">要求写得清楚，一件事自成一体</label></div><div><input type="checkbox" id="jrf-aesg03-can-infer-3"><label for="jrf-aesg03-can-infer-3">做得对不对可以自动检查</label></div><div><input type="checkbox" id="jrf-aesg03-can-infer-4"><label for="jrf-aesg03-can-infer-4">不靠之前的对话和团队默契</label></div><div><input type="checkbox" id="jrf-aesg03-can-infer-5"><label for="jrf-aesg03-can-infer-5">新人或临时外包也能接手</label></div><div><input type="checkbox" id="jrf-aesg03-can-infer-6"><label for="jrf-aesg03-can-infer-6">失败了可以重来，有人复核结果</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">点一点，对照你手上的任务。条件依据 METR 对任务集的说明。</p></div>
<!-- /figure -->

其中最容易踩的是“背景”。METR 建议把 2 小时任务想成新人或临时外包 2 小时能做完的活，而不是熟悉项目的老员工的 2 小时。

真实工作里有之前的对话、没写下来的默契、老代码的脾气。METR 在最初的论文里也发现，越“杂乱”的任务，智能体表现越差。

同理，1000 道各需 1 小时的数学题，不算一个 1000 小时的任务。METR 只把它看成 1 小时任务做了 1000 次。

## 为什么误差范围这么大？

因为长任务太少，而指标恰恰要靠长任务来定位。

METR 在 2026 年 1 月发布了 1.1 版（TH1.1）。任务从 170 个增加到 228 个，8 小时以上的从 14 个增加到 31 个。可这 31 个长任务里，只有 5 个是真人实测过用时的，其余用估计值。

下面是同一个模型 Claude Opus 4.5 在两个版本里的结果，单位是分钟，方括号是置信区间（大意是“真实值很可能落在这一段”）。

| 版本 | 点估计 | 置信区间 |
|---|---|---|
| TH1 | 289 | 110 到 1268 |
| TH1.1 | 320 | 170 到 729 |

区间上限从点估计的 4.4 倍收窄到 2.3 倍，进步明显，但 METR 自己说这仍然很宽。

任务组成一换，旧模型的估计也会动。METR 页面还写着，2026 年 5 月加的提示是：超过 16 小时的测量在当时的任务集上不可靠。

另外留意一点：METR 在 2026 年 9 月注明，时间跨度页面不再积极更新。它也没有测遍所有模型，所以页面上没有某个模型，不代表那个模型弱。

## “每几个月翻一倍”该怎么看？

2025 年 3 月的研究给出的结论是：过去 6 年时间跨度呈指数增长，大约每 7 个月翻一倍。

TH1.1 重新算了 2023 年以后的数据，翻倍时间是 131 天，旧版是 165 天。换任务、换方法，斜率就会变，所以它是趋势参考，不是时刻表。

还有个范围问题。这些任务以软件类为主，METR 后续研究发现别的领域也有类似的指数趋势，但绝对数值不同。AI 的能力是参差不齐的，会写代码不代表样样行。

评测本身怎么看，可以接着读[智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。

## 时间跨度高，干活就一定更快吗？

不一定。METR 自己做过实验，结果挺打脸直觉。

2025 年的那次，16 位有经验的开源开发者在自己熟悉的项目上处理 246 个真实问题，随机决定能不能用 AI。用 AI 的任务反而多花了 19% 的时间。

更有意思的是，他们事前预期提速 24%，做完后仍觉得快了 20%。体感和秒表，各说各的。

到 2026 年 2 月，METR 发了更新：原班人马中参加新实验的那部分，估计用时变化是 -18%（负数表示更快），区间 -38% 到 +9%；新招募的开发者是 -4%，区间 -15% 到 +9%。两个区间都跨过了 0。

METR 认为这批数据信号不可靠：很多开发者不愿意在没有 AI 的情况下干活，有人干脆不提交某些任务，报酬也从每小时 150 美元降到了 50 美元。它判断 2026 年初的提速很可能比 2025 年初大，但幅度只有很弱的证据。

<!-- figure:two-rulers -->
<div class="jrf" role="group" aria-label="基准分和真实提效是两把尺子"><p class="jrf-t">基准分和真实提效是两把尺子</p><div class="jrf-cards"><div class="t-coral"><b>时间跨度</b><span>AI 独立完成任务</span><ul><li>任务自成一体</li><li>自动判分</li><li>报告成功概率</li></ul></div><div class="t-sky"><b>开发者实验</b><span>人带着 AI 干活</span><ul><li>自己熟悉的项目</li><li>比较实际用时</li><li>受参与者选择影响</li></ul></div></div><p class="jrf-c">左边是任务集上的能力，右边是真人干活的用时。依据 METR 页面和开发者实验。</p></div>
<!-- /figure -->

实用的做法是：挑几件你常做的小事，记下用和不用 AI 的实际时间，连返工一起算。比看任何榜单都贴近你。

## 常见误区

- **“2 小时跨度就是 AI 能连续干 2 小时。”** 不是，它量的是任务难度。
- **“8 小时跨度就能顶一个员工一天。”** METR 明确说不行：背景少、任务偏软件、真实工作很难自动打分。
- **“数字精确到分钟，所以很准。”** 看区间，别只看点估计。
- **“2025 年实验证明 AI 拖慢开发者。”** 那是特定人群、特定时期的结果，METR 也说不能推广到所有开发者。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-evals-safety-guide-03-metr-time-horizon)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 报告里的其他数字怎么读：[大模型的系统卡怎么读](https://jracademy.ai/wiki/ai-evals-safety-guide/01-how-to-read-system-card)
- 另一个容易看错的指标：[大模型的幻觉率怎么测](https://jracademy.ai/wiki/ai-evals-safety-guide/04-llm-hallucination-tests)

## 资料来源

- METR 时间跨度页面：https://metr.org/time-horizons/
- METR 2025 年研究介绍：https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/
- Time Horizon 1.1：https://metr.org/blog/2026-1-29-time-horizon-1-1/
- 开发者效率实验（2025）：https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
- 实验设计更新（2026）：https://metr.org/blog/2026-02-24-uplift-update/

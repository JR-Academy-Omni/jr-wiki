---
title: "AI 模型的风险评级是什么意思：High、Critical、ASL 各代表什么"
wiki: "ai-evals-safety-guide"
order: 2
description: "这些评级是各家公司按自己定的框架给的。OpenAI 用 High 和 Critical 两道门槛，Google DeepMind 用关键能力等级，Anthropic 的 ASL 指保护标准档位，彼此不能互相换算。"
---

**快速回答**

High、Critical、ASL 都是公司自己定的尺子，回答的是“能力到了这一步，得加什么防护”。OpenAI 用 High 和 Critical 两道门槛；Anthropic 的 ASL（AI Safety Level）指保护标准的档位；Google DeepMind 用 CCL，也就是关键能力等级。

- 评级看的是严重风险，不是模型好不好用
- 同一个模型在不同领域可以是不同档
- 到了某一档，对应的是公司承诺要做的保护措施
- 三家的等级没有换算表
- Anthropic 近期公开的风险结论，用的是 low、uncertain 这类词

## 风险评级到底在评什么？

想象大楼里的消防分级。它不关心这栋楼装修得好不好，只关心着火了会有多严重、该配几道防火门。模型的风险评级差不多是这个思路。

框架（framework）就是公司事先写好的规则：盯哪几类能力，门槛怎么划，越线了做什么。这类规则是公司自己定、自己执行的。Anthropic 在政策页上直接写着，它是一个自愿框架。

所以读评级时先问两件事：这是谁家的尺子，评的是哪个领域。

还有一点容易混：评级说的常常是“能力到哪了”，风险结论说的是“出事的可能和后果现在怎样”。前者主要看模型本身，后者还要把防护措施、谁能接触模型这些算进来。新闻标题里两种都可能叫“评级”，读原文时分开看。

## 三家分别盯哪些类别？

点开对照一下。名字不同，关心的事有不少重叠。

<!-- figure:three-frameworks -->
<div class="jrf" role="group" aria-label="三家各用各的尺子，不能换算"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">三家各用各的尺子，不能换算 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-aesg02-three-frameworks" id="jrf-aesg02-three-frameworks-1" checked><label for="jrf-aesg02-three-frameworks-1">OpenAI</label><input type="radio" name="jrf-aesg02-three-frameworks" id="jrf-aesg02-three-frameworks-2"><label for="jrf-aesg02-three-frameworks-2">Anthropic</label><input type="radio" name="jrf-aesg02-three-frameworks" id="jrf-aesg02-three-frameworks-3"><label for="jrf-aesg02-three-frameworks-3">DeepMind</label><div class="t-coral"><b>Preparedness Framework</b><span>两道门槛：High 和 Critical。</span><ul><li>生物与化学</li><li>网络安全</li><li>AI 自我提升</li></ul><em>越线要有足够的防护</em></div><div class="t-sky"><b>Responsible Scaling Policy</b><span>能力门槛配保护措施，ASL 指保护标准档位；风险报告给 low、uncertain 等评级。</span><ul><li>新型化学与生物武器</li><li>自动化 AI 研发</li><li>对齐风险（风险报告）</li></ul><em>类别按本章引用的页面内容列出，不是完整清单</em></div><div class="t-mint"><b>Frontier Safety Framework</b><span>关键能力等级 CCL，另有预警线。</span><ul><li>CBRN</li><li>网络安全</li><li>机器学习研发</li><li>有害操纵</li><li>对齐风险（探索性）</li></ul><em>以 Gemini 3 Pro 报告列出的领域为准</em></div></div><p class="jrf-c">点标签看各家的叫法、盯的领域和越线后的动作。</p></div>
<!-- /figure -->

OpenAI 除了三个重点跟踪类别，还有一组“研究类别”，比如长时间自主行动、故意考砸（sandbagging）。这些暂时没达到重点跟踪的标准。关于考砸这件事，可以看 [AI 会故意考砸吗](https://jracademy.ai/wiki/ai-evals-safety-guide/07-ai-sandbagging)。

对照着看，三家都在盯 AI 参与 AI 研发这件事，只是叫法和切法不同。比如 Google DeepMind 单列了有害操纵，OpenAI 则在改版时把说服类风险放到框架之外，用别的办法管。

## OpenAI 的 High 和 Critical 差在哪？

OpenAI 的 Preparedness Framework 现在引用的这版是第 2 版，写着 2025 年 4 月 15 日更新。它把档位收成两道门槛。

High 指能力会明显放大已经存在的严重伤害途径。Critical 指能力可能带来前所未有的新途径。两者最大的区别在“什么时候必须有防护”。

<!-- figure:high-critical -->
<div class="jrf" role="group" aria-label="OpenAI 两档的关键差别：防护要多早到位"><p class="jrf-t">OpenAI 两档的关键差别：防护要多早到位</p><div class="jrf-cards"><div class="t-coral"><b>High</b><span>放大已有的严重伤害途径</span><ul><li>部署前要有足够防护</li><li>开发阶段配相应安全控制</li></ul></div><div class="t-sky"><b>Critical</b><span>可能带来全新的严重伤害途径</span><ul><li>开发阶段就要有防护</li><li>不管打不打算发布</li><li>达标措施没定出来前暂停开发</li></ul></div></div><p class="jrf-c">据 Preparedness Framework 第 2 版。</p></div>
<!-- /figure -->

框架里还有一层审查：内部的 Safety Advisory Group（安全顾问组）看防护够不够、提建议，最后由公司领导层决定，董事会的安全委员会做监督。

说白了，High 是“上线前把门装好”，Critical 是“还在屋里造的时候就得上锁”。哪怕公司压根没打算对外发布，后者也要管。

GPT-6.3 Astra 的系统卡里能看到这条规则的样子：它写明因为能力和长时间自主行动，内部使用也要加防护。

## GPT-6 Cyber 的评级怎么读？

这是个很好的例子。GPT-6 Cyber 是面向授权安全工作的专门版本，系统卡日期是 2026-11-05，给出的评级和 GPT-6 Astra 相同：

| 领域 | 评级 |
|---|---|
| 网络安全 | Critical |
| 生物与化学 | High |
| AI 自我提升 | 低于 High |

看到网络安全是 Critical，先别急着想“那怎么还能发布”。这份卡写的是限制访问：走 Daybreak Red 通道，要身份核验、使用限制，还有单点登录、多因素认证、API IP 白名单这些组织安全要求。另外有新的防护，用来拦针对关键系统的高风险行为。

这个版本还专门训练得更少拒绝授权范围内的安全任务。也就是说，评级高不等于一律锁死，而是决定谁能用、在什么条件下用、旁边放多少监控。

顺带一提，框架第 2 版写作时说过，当时还没有任何模型达到 Critical。尺子先画好，模型后来才走到那条线。

## ASL 是什么，现在还在用吗？

ASL 是 Anthropic 用的说法。它更像“防护装备的档位”，比如 ASL-3 安全标准、ASL-3 部署标准：能力跨过某个门槛，保护措施就要升级到对应档。

Claude Opus 4.5 的系统卡（2025 年 11 月）是个清楚的例子：按 ASL-3 标准发布，同时判断它没有跨过 AI R&D-4 和 CBRN-4 这两个能力门槛。CBRN 是化学、生物、放射和核的缩写。

现行政策页面有个变化值得留意。第 3.0 版（2026 年 2 月 24 日生效）是一次全面重写，加入了公开的安全路线图和风险报告。页面列出的最新版本是 3.4（2026 年 7 月 8 日生效）。

页面近期的更新，说风险时用的是 low、uncertain 这类评级，说门槛时用的是“自动化研发”这样的名字。ASL 出现在较早版本的说明和 ASL-3 保护措施部分。我们没在页面上看到“ASL 已废止”的说法，但只盯着 ASL 几级，会错过现在的重点。

## Anthropic 把研发风险改成 uncertain 是什么意思？

2026 年 12 月 10 日，Anthropic 更新了 8 月那份风险报告里的两项评估。

自动化 AI 研发（用 AI 训练下一代模型）的灾难性风险，原来评 low，现在评 uncertain。原文的意思是：已经没法有把握地说风险低，但说成 medium 或 high 又过头了。它给的一个核心原因是安全防护：模型权重（模型本体的参数文件）一旦被偷，后果随能力变大而变重。

另一项是对齐风险，也就是模型行为偏离人的本意带来的风险。评级仍是 low，但 Anthropic 认为比 8 月高了，自己的把握也小了。

<!-- figure:anthropic-ratings -->
<div class="jrf" role="group" aria-label="Anthropic 2026 年 12 月下调了把握度"><p class="jrf-t">Anthropic 2026 年 12 月下调了把握度</p><ol class="jrf-time"><li><b>8 月</b><span>风险报告：自动化研发风险 low；对齐风险 low</span></li><li><b>12 月 10 日</b><span>自动化研发改为 uncertain</span></li><li><b>12 月 10 日</b><span>对齐仍是 low，但认为风险上升、把握变小</span></li></ol><p class="jrf-c">据 Anthropic 风险报告更新与政策页。</p></div>
<!-- /figure -->

所以 uncertain 不是“中等”的客气说法。它说的是证据撑不起原来那个结论了。

## Google DeepMind 的 CCL 怎么用？

Google DeepMind 的 Frontier Safety Framework 用 CCL（Critical Capability Level，关键能力等级）划线：没有缓解措施时，模型到这个能力就可能带来更高的严重伤害风险。相关 CCL 达到时，对外发布前要做安全论证审查。

它还有“预警线”（alert threshold），提醒快接近了。Gemini 3 Pro 的报告（2025 年 11 月）写的结论是：没有达到任何 CCL；网络安全方向触到了预警线，会继续部署缓解措施。

2026 年 4 月，框架又加了 Tracked Capability Levels，用来更早发现没那么极端的风险。

注意这里的 Critical 和 OpenAI 的 Critical 只是单词相同。一个在 CCL 这个名字里，一个是两道门槛中较高的那道。

## 我做开发，需要拿评级做什么？

拿它当提醒，别当验收章。假设你要让模型在公司仓库里自动修漏洞：看到网络安全评级高，就该想到权限收窄、操作留日志、关键动作要人点头。这些做法见 [智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security)。

只是做问答、写文案，评级对你日常影响很小，不用拿它挑模型。想知道评级背后的测试数字怎么读，看 [系统卡怎么读](https://jracademy.ai/wiki/ai-evals-safety-guide/01-how-to-read-system-card)。

再给一个读新闻的小办法。比如你看到一句“某模型被评为 High”，回到原文找四样东西：是哪家的框架，哪个能力领域，测试时有没有带护栏，发布时配了什么措施。四样齐了，这句话才算读完。

评级也会变。模型换代、测试换题、公司改框架，结论都可能跟着动。引用时记下框架版本和报告月份，以后对得上号。

下面三道题，先想再点开。

<!-- figure:rating-quiz -->
<div class="jrf" role="group" aria-label="三道题：评级读对了吗"><p class="jrf-t">三道题：评级读对了吗 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>网络安全评了 Critical，是不是就不能发布？</summary><div>不一定。GPT-6 Cyber 就是带访问限制和防护发布的。</div></details><details><summary>uncertain 是不是等于 medium？</summary><div>不是。Anthropic 说没法再有把握地称风险低，但称 medium 或 high 会过头。</div></details><details><summary>ASL-3 是不是说模型的危险分是 3？</summary><div>不是这个意思。它指一档保护标准。</div></details></div><p class="jrf-c">先自己答，再点开。</p></div>
<!-- /figure -->

## 常见误区

**Critical 就是马上会出大事。** 它说的是能力过了某条线，需要更强防护。实际风险还取决于谁能用、有什么监控。

**A 家 High，比 B 家 low 危险。** 两套尺子，评的对象和定义都不一样，没法这样比。

**评级是监管机构发的。** 这里讲的三套都是公司自己的框架。法律要求是另一回事。

**没达到门槛就不用防护。** Google DeepMind 的框架说明里写着，达到 CCL 之前也会采取缓解措施。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-evals-safety-guide-02-ai-risk-levels)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 回头补一课：[系统卡怎么读](https://jracademy.ai/wiki/ai-evals-safety-guide/01-how-to-read-system-card)
- 看另一把常被引用的尺子：[METR 时间跨度是什么](https://jracademy.ai/wiki/ai-evals-safety-guide/03-metr-time-horizon)
- 现在就能做的事：下次看到“某模型达到 High”，先补上三个词，哪家、哪个领域、有什么防护。

## 资料来源

- OpenAI Our updated Preparedness Framework：https://openai.com/index/updating-our-preparedness-framework/
- OpenAI Preparedness Framework 第 2 版：https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf
- GPT-6 Cyber System Card：https://deploymentsafety.openai.com/gpt-6-cyber
- Anthropic Responsible Scaling Policy：https://www.anthropic.com/responsible-scaling-policy
- Anthropic 风险报告更新：https://www.anthropic.com/news/risk-report-updates
- Claude Opus 4.5 System Card：https://assets.claude.com/bf10f64990cfda0ba858290be7b8cc6317685f47.pdf
- Google DeepMind 加强 Frontier Safety Framework：https://deepmind.google/blog/strengthening-our-frontier-safety-framework/
- Gemini 3 Pro Frontier Safety Framework Report：https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf

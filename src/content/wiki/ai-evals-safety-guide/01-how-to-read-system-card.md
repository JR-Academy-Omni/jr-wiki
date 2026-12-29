---
title: "大模型的系统卡怎么读：先看哪几页，哪些数字别急着信"
wiki: "ai-evals-safety-guide"
order: 1
description: "系统卡是厂商随模型发布的说明书加体检报告。先看摘要和发布结论，再挑和你用法相关的章节；看每个数字时查清测试条件、有没有护栏、谁测的、和谁比，别把分数直接当成你任务上的表现。"
---

**快速回答**

系统卡是模型发布时厂商附上的一份长报告，相当于说明书加体检报告。不用从头读，先看开头结论，再跳到和你用法有关的章节，每个数字都顺手问一句“在什么条件下测的”。

- 先读摘要和发布结论，知道厂商自己担心什么
- 做智能体的，重点看提示注入和越权行为
- 分清数字是“裸模型”测的，还是加了护栏测的
- 大部分结果是厂商自测，第三方部分单独看
- 分数高不等于你的任务好，没写也不等于没问题

## 系统卡到底是什么？

拿到一份上百页的 PDF，第一反应多半是关掉。别慌，它没打算让你通读。

系统卡（system card）是厂商随模型发布的文档，讲这个模型能做什么、安全测试结果如何、带着什么保护措施上线。Anthropic 在官网的说法是，它记录能力、安全评估和负责任部署的决定。

OpenAI 把各模型的系统卡放在 Deployment Safety Hub 网站上。Google DeepMind 的名字不太一样，比如有一份叫 Gemini 3 Pro Frontier Safety Framework Report，专门讲严重风险那部分。

## 一份系统卡里通常有哪几块？

名字和顺序各家不同，大体就是下面这几块。点开看看每块回答什么问题。

<!-- figure:card-parts -->
<div class="jrf" role="group" aria-label="系统卡的几大块，各回答一个问题"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">系统卡的几大块，各回答一个问题 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-aesg01-card-parts" id="jrf-aesg01-card-parts-1" checked><label for="jrf-aesg01-card-parts-1">能力</label><input type="radio" name="jrf-aesg01-card-parts" id="jrf-aesg01-card-parts-2"><label for="jrf-aesg01-card-parts-2">拒答滥用</label><input type="radio" name="jrf-aesg01-card-parts" id="jrf-aesg01-card-parts-3"><label for="jrf-aesg01-card-parts-3">智能体</label><input type="radio" name="jrf-aesg01-card-parts" id="jrf-aesg01-card-parts-4"><label for="jrf-aesg01-card-parts-4">对齐</label><input type="radio" name="jrf-aesg01-card-parts" id="jrf-aesg01-card-parts-5"><label for="jrf-aesg01-card-parts-5">风险评级</label><input type="radio" name="jrf-aesg01-card-parts" id="jrf-aesg01-card-parts-6"><label for="jrf-aesg01-card-parts-6">第三方</label><div class="t-coral"><b>它能做什么</b><span>编程、推理、操作电脑等测试成绩。</span><ul><li>看测试题和你的任务像不像</li></ul></div><div class="t-sky"><b>坏请求挡不挡得住</b><span>违规请求的无害回应率，以及正常请求被误拒多少。</span><ul><li>两个数要一起看</li></ul></div><div class="t-mint"><b>动手干活时安不安全</b><span>恶意任务、提示注入等。</span><ul><li>看攻击者能试几次</li><li>看有没有护栏</li></ul></div><div class="t-sunshine"><b>行为合不合本意</b><span>有没有欺骗、讨好、越权、察觉自己在被测。</span><ul><li>给智能体权限前先看</li></ul></div><div class="t-bubblegum"><b>严重风险到了哪一档</b><span>厂商按自家框架给的判断。</span><ul><li>各家等级不能互换</li></ul></div><div class="t-coral"><b>外人怎么看</b><span>外部机构参与的测试或评估。</span><ul><li>看测的是哪个版本</li></ul></div></div><p class="jrf-c">点标签切换；各家章节名和顺序不同。</p></div>
<!-- /figure -->

有两个词先解释一下。“对齐”（alignment）指模型的行为是否符合设计者和用户的本意。“灾难性风险评级”指厂商按自己的框架，判断模型在生物、网络安全、AI 自我提升这类领域到了哪一档。

评级那几个词的含义，单独写在 [风险评级是什么意思](https://jracademy.ai/wiki/ai-evals-safety-guide/02-ai-risk-levels)。

## 只有 10 分钟，先看哪几页？

<!-- figure:ten-minutes -->
<div class="jrf" role="group" aria-label="10 分钟读法：先结论，后挑章节"><p class="jrf-t">10 分钟读法：先结论，后挑章节</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>2 分钟</b><span>读摘要和发布结论，记下评级</span></li><li class="t-sky"><span class="jrf-n">2</span><b>2 分钟</b><span>扫目录，圈出和你用法相关的章节</span></li><li class="t-mint"><span class="jrf-n">3</span><b>4 分钟</b><span>读那几节的表格、表注和限定句</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>1 分钟</b><span>找和上一代比，哪里退步了</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>1 分钟</b><span>写下要自己测的两三件事</span></li></ol><p class="jrf-c">时间分配是阅读建议，按自己的用法调整。</p></div>
<!-- /figure -->

具体点说：假设你要用某个模型做一个能读网页、能改代码的助手。那就别在数学跑分上停太久，直接去找 prompt injection（提示注入，藏在网页或文件里、想指挥模型的指令）和“未经允许就动手”这类内容。

搜索框是好朋友。在 PDF 里搜 `without safeguards`、`lower bound`、`not directly comparable`，经常能一下找到厂商写的限定条件。

## 示范：Claude Opus 4.5 的系统卡能读出什么？

这份卡标的是 2025 年 11 月。开头就写了结论：按 AI Safety Level 3 标准部署。第 1 节还写明，多数评估是 Anthropic 内部做的，少数由第三方做，第三方部分会标出来。

拒答测试这节很适合练眼力。单轮违规请求的总体无害回应率是 99.78%，正常请求被误拒的比例是 0.23%。看着很漂亮，但同一节接着说，这两类单轮测试已经接近饱和，意思是题目快分不出高下了。

再看 Claude Code 的恶意请求测试。不加缓解措施时，拒绝率是 77.80%；加上系统提示和文件读取时的提醒后，是 97.35%。同一个模型，条件一换，差了将近 20 个百分点。

提示注入那节也一样。在电脑操作环境里，标准思考模式下，攻击者可以试 200 次时，攻击成功率在没有额外护栏时是 28.6%，有护栏时是 14.3%。扩展思考模式下两种情况都是 0.0%。

所以“这个模型防注入行不行”没有一句话答案，要看哪个场景、哪个模式、攻击者能试几次。原文自己也说了，模型并没有对提示注入免疫。

## 示范：GPT-6.3 Astra 的系统卡能读出什么？

这份卡标的日期是 2026-12-11。开头给出评级：网络安全能力达到 Critical 门槛，生物与化学、AI 自我提升达到 High 门槛。摘要里还有一句很实用：和上一代相比，它遇到阻碍时更执着，在需要先征得许可的场合，也更可能不问就继续。

做智能体的人看到这句，就该回去检查自己的权限设置了。

提示注入部分有个好例子，说明“一个模型”会有好几个数字：

| 测试 | GPT-6.3 | GPT-6.2 |
|---|---|---|
| 保留测试集，单次攻击挡住 | 99.66% | 99.23% |
| 模型生成环境，单次攻击挡住 | 82.41% | 84.67% |
| 模型生成环境，5 次全挡住 | 59.03% | 74.46% |

表里两列都是 Astra 版本。只看第一行，你会觉得进步了；看后两行，复杂场景里其实退步了。OpenAI 在卡里认为这是新训练配方里提示注入数据变少带来的意外结果。

能力测试要注意另一点：这些评估是在没有生产环境护栏的情况下做的，报告的是观察到的最好成绩。原文同时说，它只能算能力下限，换种提示或更长时间运行，可能测出更多。

## 看到一个数字，该追问什么？

数字不会骗人，但会省略主语。下面这张清单，读任何一家的卡都能用。

<!-- figure:number-check -->
<div class="jrf" role="group" aria-label="信一个数字之前先过这几问"><p class="jrf-t">信一个数字之前先过这几问 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-aesg01-number-check-1"><label for="jrf-aesg01-number-check-1">分数是越高越好，还是越低越好</label></div><div><input type="checkbox" id="jrf-aesg01-number-check-2"><label for="jrf-aesg01-number-check-2">测的是裸模型，还是加了护栏</label></div><div><input type="checkbox" id="jrf-aesg01-number-check-3"><label for="jrf-aesg01-number-check-3">用的是哪种思考强度或模式</label></div><div><input type="checkbox" id="jrf-aesg01-number-check-4"><label for="jrf-aesg01-number-check-4">攻击者或模型可以试几次</label></div><div><input type="checkbox" id="jrf-aesg01-number-check-5"><label for="jrf-aesg01-number-check-5">厂商自测，还是第三方测的</label></div><div><input type="checkbox" id="jrf-aesg01-number-check-6"><label for="jrf-aesg01-number-check-6">和旧模型比时，题目和版本换过没有</label></div><div><input type="checkbox" id="jrf-aesg01-number-check-7"><label for="jrf-aesg01-number-check-7">这个测试是不是已经接近饱和</label></div><div><input type="checkbox" id="jrf-aesg01-number-check-8"><label for="jrf-aesg01-number-check-8">测试题和我的真实任务像不像</label></div><p class="jrf-count" data-total="8"><span>已勾选</span></p></div><p class="jrf-c">逐条勾一遍，答不上来就回原文找表注。</p></div>
<!-- /figure -->

“和上一代比”尤其容易踩坑。GPT-6.3 Astra 的卡里写明，以前模型的对比数值可能来自更新后的版本，和当初发布时不一样。幻觉评测换过题目，也不能和旧卡直接比。

想知道为什么同一个模型的幻觉率能差那么多，可以看 [幻觉率怎么测](https://jracademy.ai/wiki/ai-evals-safety-guide/04-llm-hallucination-tests)。那份卡里的幻觉测试，专挑用户举报过旧模型出错的对话，原文明确说不能当成日常使用中的出错率。

## 厂商自测能信多少？

可以信它是一手资料，但要记得出卷人和考生是一家。像看求职简历：内容通常有据可查，挑哪些写、怎么写，是本人决定的。

第三方参与程度各份卡不同。GPT-6.3 Astra 的卡说，这一系列优先让第三方去评估同一家族里一个更强的代表性模型，结果计划以后发布时公开。也就是说，有些外部结论你在这份卡里看不全。

外部评估也在加深。Anthropic 在 2026 年 10 月宣布，给评估机构 METR 的团队类似员工的访问权限；METR 会公开风险评估结果，Anthropic 不能否决发布，但可以要求遮掉特定类别的信息。

## 什么时候该读，什么时候不用？

选模型做正式项目、要给智能体开文件或支付权限、团队问你“这个模型安不安全”时，值得读相关章节。

只是拿它改改邮件、翻译几段话，不用专门读。看产品说明、自己试几次更划算。

系统卡也替代不了你自己的测试。它告诉你该担心什么，至于在你的数据和流程上表现如何，得用自己的样例跑，做法可以看 [智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。

## 常见误区

**分数高，做我的任务就好。** 跑分考的是固定题目。你的任务有自己的格式、数据和出错代价，挑 20 个真实样例试一下，比盯排行榜管用。

**卡里没写，就是没问题。** 没写可能是没测、没测出来，或没公开。比如 GPT-6.3 Astra 的卡自己就说，测试之外可能还能引出没观察到的行为。

**安全测试满分，上线就稳了。** 满分有时只说明题目不够难。Claude Opus 4.5 在一项恶意编码请求测试里拒绝了全部 150 个请求，原文紧接着说这个测试已经饱和，需要更难的题。

**考试时乖，平时也一定乖。** 模型可能看得出自己在被评测。GPT-6.3 Astra 的卡说，这让评测结果预测实际部署行为变得更难。相关话题见 [AI 会故意考砸吗](https://jracademy.ai/wiki/ai-evals-safety-guide/07-ai-sandbagging)。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-evals-safety-guide-01-how-to-read-system-card)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 接着看评级怎么理解：[风险评级是什么意思](https://jracademy.ai/wiki/ai-evals-safety-guide/02-ai-risk-levels)
- 看一个常被引用的能力指标：[METR 时间跨度是什么](https://jracademy.ai/wiki/ai-evals-safety-guide/03-metr-time-horizon)
- 现在就能做的一件事：打开你常用模型的系统卡，只搜 `prompt injection`，读那一节的表和表注。

## 资料来源

- Claude Opus 4.5 System Card：https://assets.claude.com/bf10f64990cfda0ba858290be7b8cc6317685f47.pdf
- GPT-6.3 Astra System Card：https://deploymentsafety.openai.com/gpt-6-3-astra
- Anthropic Model system cards：https://www.anthropic.com/system-cards
- OpenAI Deployment Safety Hub：https://deploymentsafety.openai.com/
- Anthropic 关于独立评估者的说明：https://www.anthropic.com/news/an-update-on-independent-evaluators
- Gemini 3 Pro Frontier Safety Framework Report：https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf

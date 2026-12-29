---
title: "AI 搜索怎么选网站来引用：Google、ChatGPT 看什么"
wiki: "ai-search-guide"
order: 1
description: "AI 搜索先从索引里检索网页，再挑出能支撑回答的内容并附上链接。想被引用，先让页面能被抓取和收录，再写别处没有的信息。没有专门写给 AI 的捷径。"
---

**快速回答**

AI 搜索大体是先找网页，再读内容，然后生成回答并附上来源链接。Google 官方的说法是，它的 AI 功能建立在原有的排名和质量系统上，做好 SEO（让网页更容易被搜索找到）依然有用。

- 进门条件：页面能被抓取、被收录，搜索里能显示摘要
- ChatGPT、Perplexity、Claude 各有自己的搜索爬虫，拦了会影响露出
- 内容上最值钱的是别处抄不到的东西：亲手测的数据、独到的判断
- 不需要为 AI 另写一套文章，也不用把内容切成碎块
- 谁都没法保证你一定被引用

## AI 搜索是怎么给出带链接的回答的？

你问一个问题，看到的是一段整理好的话，旁边挂着几个链接。背后大致有几步，Google 讲得比较清楚。

第一步是检索。Google 用的做法叫 RAG（检索增强生成，说白了就是先翻资料再回答），靠核心搜索排名系统从索引里取出相关的新网页。

第二步是读和挑。系统查看这些网页里的具体信息，生成回答，并把支撑这些说法的网页做成可点的链接。

所以它更像开卷考试：先翻书，再作答，最后注明看了哪本。你的网页要先在那个书架上，才有被翻到的机会。

<!-- figure:answer-pipeline -->
<div class="jrf" role="group" aria-label="先进得了索引，才轮得到被引用"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">先进得了索引，才轮得到被引用</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>收录</b><span>页面被抓取并进入索引</span></li><li class="t-sky"><span class="jrf-n">2</span><b>检索</b><span>按问题和相关小查询找网页</span></li><li class="t-mint"><span class="jrf-n">3</span><b>挑内容</b><span>查看网页里的具体信息</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>附链接</b><span>生成回答，链接到支撑它的网页</span></li></ol><p class="jrf-c">按 Google 官方对 AI 功能的描述整理成的简化流程</p></div>
<!-- /figure -->

### 为什么我没搜的词，也会影响能不能被引用？

因为 Google 还有一招叫 query fan-out（查询扇出）：模型会围着你的问题，同时发出一组相关的小查询。

官方举的例子是：有人问怎么修一块长满杂草的草坪，系统可能顺手去查最好的除草剂、不用化学品怎么除草、怎么预防杂草。

放到我们身上。比如你有个技术博客，写了一篇“在自己电脑上跑开放模型”。读者问的是能不能跑，系统可能还会去查内存要多少、速度如何、怎么装。

你的文章如果把这些追问老老实实讲清楚，能对上的小查询自然更多。

但别走火入魔。为每一种问法单开一页、目的是操纵排名或 AI 回答，违反 Google 的大规模内容滥用垃圾政策。

## 想被 Google 的 AI 功能引用，要过哪些门槛？

Google 列得很明确：页面要被收录，并且有资格在 Google 搜索里带摘要显示，也就是满足搜索的技术要求。

另外，网站还要在 Search Console 里处于“纳入搜索生成式 AI 功能”的状态。Search Console 是 Google 给站长的后台，看收录和流量用的。

过了门槛也只是有资格。官方原话的意思是：符合所有要求，也不保证会抓取、收录或展示。

回到那篇博客。比如你发现它从没在 AI 回答里出现，别急着改文风，先查它有没有被收录。门都没进，装修再好也没人看见。

<!-- figure:self-check -->
<div class="jrf" role="group" aria-label="改文风之前，先确认门槛过了"><p class="jrf-t">改文风之前，先确认门槛过了 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-asg01-self-check-1"><label for="jrf-asg01-self-check-1">页面已被 Google 收录</label></div><div><input type="checkbox" id="jrf-asg01-self-check-2"><label for="jrf-asg01-self-check-2">搜索结果里可以显示摘要</label></div><div><input type="checkbox" id="jrf-asg01-self-check-3"><label for="jrf-asg01-self-check-3">Search Console 里网站处于纳入 AI 功能的状态</label></div><div><input type="checkbox" id="jrf-asg01-self-check-4"><label for="jrf-asg01-self-check-4">搜索类爬虫没有被 robots.txt 拦住</label></div><div><input type="checkbox" id="jrf-asg01-self-check-5"><label for="jrf-asg01-self-check-5">防火墙没有挡掉要放行的机器人</label></div><div><input type="checkbox" id="jrf-asg01-self-check-6"><label for="jrf-asg01-self-check-6">页面里有别处找不到的信息</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">逐项打勾，前几项没过就先别改内容</p></div>
<!-- /figure -->

## ChatGPT、Perplexity、Claude 看什么？

它们各自用爬虫（自动访问网页的程序）来搜集内容。你在网站的 robots.txt 文件里写规则，告诉爬虫能不能进。

<!-- figure:engines -->
<div class="jrf" role="group" aria-label="每家有自己的搜索爬虫"><p class="jrf-t">每家有自己的搜索爬虫 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg01-engines" id="jrf-asg01-engines-1" checked><label for="jrf-asg01-engines-1">Google</label><input type="radio" name="jrf-asg01-engines" id="jrf-asg01-engines-2"><label for="jrf-asg01-engines-2">ChatGPT</label><input type="radio" name="jrf-asg01-engines" id="jrf-asg01-engines-3"><label for="jrf-asg01-engines-3">Perplexity</label><input type="radio" name="jrf-asg01-engines" id="jrf-asg01-engines-4"><label for="jrf-asg01-engines-4">Claude</label><div class="t-coral"><b>靠搜索索引</b><span>AI 功能建立在核心排名和质量系统上。</span><ul><li>页面要被收录</li><li>要能带摘要显示</li></ul></div><div class="t-sky"><b>OAI-SearchBot</b><span>屏蔽它就不会出现在 ChatGPT 搜索回答里。</span><ul><li>仍可能以导航链接出现</li><li>训练另由 GPTBot 控制</li></ul></div><div class="t-mint"><b>PerplexityBot</b><span>用来在搜索结果里呈现并链接网站。</span><ul><li>官方建议放行</li><li>用了防火墙要检查</li></ul></div><div class="t-sunshine"><b>Claude-SearchBot</b><span>用来改善搜索结果质量。</span><ul><li>屏蔽后可能降低可见度</li><li>训练另由 ClaudeBot 控制</li></ul></div></div><p class="jrf-c">点不同产品，看官方页面怎么说</p></div>
<!-- /figure -->

OpenAI 写得最直白：屏蔽了 OAI-SearchBot 的网站，不会出现在 ChatGPT 的搜索回答里，不过仍可能以导航链接的形式出现。它和管训练的 GPTBot 是两个独立开关。

也就是说，你可以放行搜索、拒绝训练。要是一气之下把带 AI 字样的全拦了，自己也可能从答案里消失。

还有一个容易漏的地方：防火墙。Perplexity 的文档提醒，用了 WAF（网站应用防火墙）的话，可能要专门放行它的机器人。具体写法看 [AI 爬虫怎么放行和拦截](https://jracademy.ai/wiki/ai-search-guide/04-ai-crawler-control)。

至于这几家拿到网页后怎么排先后，我们查到的爬虫说明页里没写。

## 什么样的内容更容易被引用？

Google 的指南里说，做出独特、有用、让人想看的内容，长期来看可能比指南里其他建议都更影响你在 AI 搜索里的露出。

它管这种叫“非大路货”内容。“首次购房 7 个建议”这种人人能写的，属于大路货；讲自己为什么放弃验房、后来下水道出了什么情况，才有别人给不了的东西。

换到那篇博客：复述安装命令是大路货。写清你用什么机器、跑哪个模型、测出什么结果、卡在哪一步，这才是一手资料。没测过的就别写成测过。

结构也要顾。分好段落和小节，用清楚的标题，是为了让人读得顺。微软的 Bing 也建议用清晰的标题、表格和常见问题区，并用例子和数据支撑说法。

最后是保鲜。事实变了就更新页面，这样 AI 回答链接到你时，转述得更准。

### 怎么知道自己有没有被引用？

别靠感觉。Google 在 Search Console 里有生成式 AI 表现报告，看法在 [Search Console 里的 AI 搜索数据](https://jracademy.ai/wiki/ai-search-guide/02-search-console-ai-data)这一章。

微软的 Bing Webmaster Tools 在 2026 年 2 月发布了 AI Performance 公开预览版，能看到哪些网址在 AI 回答里被当作来源、引用次数怎么变化。

读的时候别读过头。Bing 写明，引用次数不代表页面在某个回答里的位置，也不代表页面的重要性或排名。

比如你那篇博客被引用变多了，只能说明它被当作来源的次数变多，还要结合点击看有没有人真的过来。

## GEO 论文说的提升 40%，能信吗？

GEO 是“生成式引擎优化”的缩写。有一篇同名论文，2023 年 11 月首次提交到 arXiv，2024 年 6 月更新到第三版。

摘要里说，他们建了一个叫 GEO-bench 的测试集，评估显示这类优化最多能把内容在生成式回答里的可见度提高 40%。

读这个数字要留意三点：

- “最多”是上限，不是你改完就能拿到的平均值
- “可见度”是论文自己定义的指标，不等于点击或访问量
- 摘要同时写明，不同领域效果不一样

另外，它是在研究用的测试集上评估的，AI 搜索产品之后又一直在变。把它当研究线索挺好，当效果承诺就危险了。

## 哪些事可以不做？

针对 Google 搜索，官方直接点名了几样可以忽略的：

| 做法 | Google 的说法 |
|---|---|
| llms.txt 等专门文件 | 搜索不使用它们 |
| 把内容切成小块 | 没有这个要求 |
| 为 AI 重写文章 | 不需要 |
| 到处刷虚假提及 | 没想象中有用 |
| 加专门的结构化数据 | 不是必需 |

结构化数据（给网页内容打的机器可读标签）仍建议作为常规 SEO 的一部分保留。llms.txt 对别的系统有没有用，是另一个问题，见 [llms.txt 有用吗](https://jracademy.ai/wiki/ai-search-guide/03-llms-txt)。

什么时候值得投入？你的内容本来就靠搜索带读者，比如文档、教程、评测，那就值得检查抓取和内容质量。

什么时候不用折腾？页面只给登录用户看、本来就不想被公开检索，那追求引用就没意义。

## 常见误区

**“要写给 AI 看。”** Google 明说不需要用特殊写法。AI 能理解同义词和大意。为机器堆出来的文章，人读着别扭，对你也没好处。

**“交钱买个 GEO 秘籍就行。”** Google 认为针对 AI 搜索做优化仍然是 SEO，并提醒谨慎评估第三方建议。听到“保证被引用”，可以礼貌地捂紧钱包。

**“拦了训练爬虫就等于退出 AI 搜索。”** 在 OpenAI 那里这是两回事，训练和搜索分开设置。

**“改完 robots.txt 马上见效。”** OpenAI 说搜索结果大约要 24 小时调整，Perplexity 说最多可能 24 小时。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-search-guide-01-how-ai-search-cites-websites)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [Search Console 里的 AI 搜索数据怎么看](https://jracademy.ai/wiki/ai-search-guide/02-search-console-ai-data)
- [网站怎么给 AI 智能体用](https://jracademy.ai/wiki/agent-protocols-guide/09-agent-ready-website)

今天就能做的一件事：打开自己网站的 robots.txt，看看有没有把搜索类爬虫误拦了。

## 资料来源

- Google 生成式 AI 搜索优化指南：https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- OpenAI 爬虫说明：https://developers.openai.com/api/docs/bots
- Perplexity 爬虫说明：https://docs.perplexity.ai/guides/bots
- Anthropic 爬虫说明：https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Bing AI Performance 发布文章：https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview
- GEO: Generative Engine Optimization 论文：https://arxiv.org/abs/2311.09735

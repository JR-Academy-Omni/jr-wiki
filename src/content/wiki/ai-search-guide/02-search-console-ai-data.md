---
title: "Search Console 里的 AI 搜索数据怎么看：点击、展示和常见误读"
wiki: "ai-search-guide"
order: 2
description: "Search Console 的生成式 AI 表现报告给出点击、展示和点击率，可按页面、国家、设备和日期拆开看。它不含查询词和平均排名，数据也已算在总效果报告里。"
---

**快速回答**

打开 Search Console 里的生成式 AI 表现报告，看三个数：点击、展示和点击率。它回答的是“哪些页面在 Google 的 AI 功能里露了脸、有没有人点”。

- 能按页面、国家、设备、日期拆分
- 没有查询词明细，也没有平均排名
- 这些数据已经包含在总效果报告里，别再加一次
- 接口里的历史数据从 2026 年 5 月 18 日起
- 看不到报告，通常是 AI 功能里的展示量还不够

## 生成式 AI 报告在哪，能看到什么？

Search Console 是 Google 给站长的后台。里面的“Generative AI performance report”，专门看你的网站在 Google 搜索 AI 功能里的表现，比如 AI Overviews 和 AI Mode。

Discover（Google 的信息流推荐）另有一份单独的报告，别找混了。

打开后没有数据先别慌。帮助页说，这通常是因为网站在 AI 功能里的展示次数还不够。

### 这份数据从哪天开始？

时间线有点绕，按顺序看就清楚了。

<!-- figure:rollout -->
<div class="jrf" role="group" aria-label="AI 数据是分批开放的"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">AI 数据是分批开放的</p><ol class="jrf-time"><li><b>2026-05-18</b><span>接口和 Analytics 里可查历史数据的起点</span></li><li><b>2026-06-03</b><span>发布报告，先给部分网站，以展示数据为主</span></li><li><b>2026-08-31</b><span>扩大到全球所有网站</span></li><li><b>2026-12-01</b><span>宣布全球可看点击和点击率</span></li><li><b>2026-12-09</b><span>Search Console API 支持读取</span></li></ol><p class="jrf-c">日期来自 Google 的公告和帮助页</p></div>
<!-- /figure -->

所以你翻到更早的日期是空的，不代表那时候你没露过脸，只是这里没有记录可查。

## 点击、展示、点击率分别怎么算？

用大白话说：

| 指标 | 意思 |
|---|---|
| 展示 | 你网站的链接在 AI 功能里给用户看到的次数 |
| 点击 | 用户从 AI 功能点进你网站的次数 |
| 点击率 CTR | 点击除以展示 |

数据能按四个维度分组：页面、国家、设备（电脑、平板、手机）和日期。日期按太平洋时间算，人在悉尼或北京，对日子时记得有时差。

页面维度记的是跳转之后的最终网址，而且多数数据归到规范网址上（同一内容有多个网址时，Google 认定的那个代表）。

搜索类型还能过滤：普通文字搜索，或者用图片搜的多模态搜索。

## 这份报告里没有什么？

你多半会想找的两样，恰好都没有。

- **查询词明细：** 接口公告写明，查询级别的拆分不包含在内
- **平均排名：** 同样不包含，总效果报告里才有这一项
- **别家 AI：** 它只讲 Google，ChatGPT 之类的要另外看

想知道大家在搜什么，可以看 Insights 报告里的查询分组（把相近的搜索归成话题）。Google 在 2026 年 12 月 1 日宣布时说，会在之后几周陆续上线，同时还有 AI 展示份额。

展示份额是指：某个话题下的 AI 回答里，有多少带了你网站的链接。

## 它和总效果报告是什么关系？

一句话：AI 报告是从总盘子里单独切出来看的一块。

Google 在发布时写明，这部分数据仍然计入总的效果报告（Performance report）。所以把两份报告的数字相加，就重复算了。

比如你维护一个教程站，总报告里某页本周的点击，已经把从 AI 功能来的那部分算进去了。AI 报告只是告诉你，其中有多少是这么来的。

<!-- figure:two-reports -->
<div class="jrf" role="group" aria-label="AI 报告是总报告里的一部分"><p class="jrf-t">AI 报告是总报告里的一部分</p><ol class="jrf-layers"><li class="t-coral"><b>总效果报告</b><span>Google 搜索结果的整体表现，含 AI 功能部分；有查询词和平均排名</span><em>全部</em></li><li class="t-sky"><b>生成式 AI 报告</b><span>只看 AI 功能的点击、展示、点击率；没有查询词和平均排名</span><em>其中一块</em></li></ol><p class="jrf-c">两份数字不要相加</p></div>
<!-- /figure -->

你还可能发现图表总数和表格总数对不上。这往往是汇总方式不同：图表按整个网站算，按页面分组的表格按页面算。

同一次回答里出现你网站的两个链接，图表总数只记一次展示。

用 Google Analytics 的话，关联 Search Console 后也有一份 Generative AI 报告，指标定义一致。它和用户数、会话数分开显示，不合并。

## 接口怎么取这份数据？

Google 在 2026 年 12 月 9 日宣布，Search Analytics API 增加了可选参数 `scope`。把它设成 `generativeAi`，就返回 AI 功能的点击、展示和点击率。

下面是公告里的请求示例，取一个月内按页面排的前 10 行：

```json
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "type": "web",
  "scope": "generativeAi",
  "dimensions": ["page"],
  "rowLimit": 10
}
```

返回的 `ctr` 是小数，比如公告示例里的 0.0336，就是 3.36%。

如果这段时间没有任何 AI 展示，返回里不会有数据行。写脚本时要处理空结果，别让它一跑就崩。

原有的接口调用不用改。只有几十个页面、一周看一次的小站，在网页上点点就够了。站点多、要做看板或告警，再上接口。

## 每周花十几分钟，应该怎么看？

固定一个流程，比天天刷曲线强。泡杯咖啡的工夫就能走完一遍。

<!-- figure:weekly -->
<div class="jrf" role="group" aria-label="每周按四步看一遍"><p class="jrf-t">每周按四步看一遍 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg02-weekly" id="jrf-asg02-weekly-1" checked><label for="jrf-asg02-weekly-1">看总量</label><input type="radio" name="jrf-asg02-weekly" id="jrf-asg02-weekly-2"><label for="jrf-asg02-weekly-2">看页面</label><input type="radio" name="jrf-asg02-weekly" id="jrf-asg02-weekly-3"><label for="jrf-asg02-weekly-3">看点击</label><input type="radio" name="jrf-asg02-weekly" id="jrf-asg02-weekly-4"><label for="jrf-asg02-weekly-4">记一笔</label><div class="t-coral"><b>先看走势</b><span>对比前后两个时段的点击和展示。</span><ul><li>虚线部分是初步数据</li></ul></div><div class="t-sky"><b>找稳定和异常</b><span>哪些页面持续有展示，哪些突然掉了。</span><ul><li>新闻和季节内容起伏大</li></ul></div><div class="t-mint"><b>高展示低点击</b><span>挑出展示多、点击率低的页面。</span><ul><li>检查标题和内容是否对得上问题</li></ul></div><div class="t-sunshine"><b>改了什么就记下</b><span>只改少数页面，下周对照。</span><ul><li>数字变化不一定是你的改动造成的</li></ul></div></div><p class="jrf-c">点开每一步，看要做什么</p></div>
<!-- /figure -->

点击率偏高的页面值得拆开看：它回答了什么追问，有什么别处没有的内容。Google 也建议用对比模式比较前后两个时段，分清哪些页面稳定、哪些只是冲一下就没了。

图上最新一段如果是虚线，那是初步数据，还可能变。别急着下结论。

内容该怎么改，回到 [AI 搜索怎么选网站来引用](https://jracademy.ai/wiki/ai-search-guide/01-how-ai-search-cites-websites)。

### 拿一个页面走一遍是什么样？

假设你的教程站有一页讲“怎么在自己电脑上跑开放模型”。先在页面维度找到它，看展示和点击。

展示多、点击少，说明链接常被看到，但读者没觉得非点不可。可能回答本身已经够用，也可能你的页面看不出多给了什么。

这时去读读那一页：有没有别处没有的实测、步骤和坑？事实有没有过期？改完记下日期，过几周用对比模式看。

展示很少呢？先别改标题，去查页面有没有被收录、能不能带摘要显示。

注意，报告只能告诉你发生了什么，回答不了为什么。涨跌可能来自你的改动，也可能是季节、热点或搜索功能本身在变。

还有，表格沿用效果报告的数据限制，包括 1000 行上限。页面很多的站点，别把表格当成全量清单。

### 什么时候不用太上心？

网站展示量很低时，点击率会因为一两次点击大起大落，看个大概就行。这个阶段把内容写扎实，比盯曲线划算。

反过来，如果读者主要靠搜索找到你，比如文档站和教程站，就值得每周固定看一次。

### Bing 那边有什么可看？

Bing Webmaster Tools 在 2026 年 2 月发布了 AI Performance 公开预览版，覆盖 Microsoft Copilot、Bing 的 AI 摘要和部分合作方。

它给的是引用视角：总引用次数、日均被引用页面数、各网址的引用次数，还有 grounding queries（AI 找资料时用的关键短语，只是抽样）。

两边的指标不是一回事。引用次数和展示次数别放在一起加减。

## 常见误区

**误读一：AI 流量是总流量之外多出来的。** 它已经在总效果报告里。汇报时写“其中来自 AI 功能的部分”，就不会算重。

**误读二：展示涨了等于访问涨了。** 展示只说明链接给人看到了。访问要看点击，两个数一起读。

**误读三：没数据就是被惩罚了。** 帮助页说看不到报告通常是展示量不够；日期早于数据起点也会是空的。另外，导出时显示为 `~` 或 `-` 的值在下载文件里会变成 0，别当成真的零。

还有一个开关要知道：Search Console 里可以选择退出搜索的生成式 AI 功能。退出后，这些功能不再给你带来流量和展示；Google 说它不会作为其他搜索结果的排名信号。

Google 还公布过一个数字：在 AI 功能里每天有展示的网站中，50% 在那里的点击率高于整体搜索。这是 Google 自己的统计，也意味着不能默认你属于那一半。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-search-guide-02-search-console-ai-data)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [AI 搜索怎么选网站来引用](https://jracademy.ai/wiki/ai-search-guide/01-how-ai-search-cites-websites)
- [llms.txt 有用吗](https://jracademy.ai/wiki/ai-search-guide/03-llms-txt)

今天就能做的一件事：打开报告，记下展示最高的 5 个页面和它们的点击率，下周拿来对比。

## 资料来源

- Search Console 帮助：生成式 AI 表现报告：https://support.google.com/webmasters/answer/16984139
- Search Console 帮助：效果报告：https://support.google.com/webmasters/answer/7576553
- Google 发布公告（2026 年 6 月）：https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports
- Google 博客：新的搜索数据与功能：https://blog.google/products-and-platforms/products/search/discovery-updates-insights/
- Search Console API 公告：https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms
- Google Analytics 帮助：Generative AI 报告：https://support.google.com/analytics/answer/19061024?hl=en
- Google 博客：给站长的新控制项：https://blog.google/products-and-platforms/products/search/new-controls-website-owners/
- Bing AI Performance 发布文章：https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview

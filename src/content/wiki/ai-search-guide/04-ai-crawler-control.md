---
title: "AI 爬虫怎么放行和拦截：robots.txt、Google-Extended 和付费抓取"
wiki: "ai-search-guide"
order: 4
description: "先分清训练、搜索索引和用户临时访问三类爬虫，再在 robots.txt 里分别设置。它只是约定，真要拦得在 CDN 或防火墙层做验证。拦错搜索类会从 AI 搜索里消失。"
---

**快速回答**

按用途分开管：训练类可以拒绝，搜索类想要露出就放行，用户临时访问类要知道有些不一定听 robots.txt。规则写在网站根目录的 robots.txt 里，真正强制拦截要靠 CDN 或防火墙。

- 一刀切屏蔽“AI 爬虫”，很可能把自己从 AI 搜索里删掉
- 机器人名字照官方页面写
- Google-Extended 是一个控制用的名字，没有单独的访问标识
- User-Agent 可以伪造，验证要结合官方 IP 段
- IETF 的 AI 使用偏好目前还是草案

## AI 爬虫分哪几类？

爬虫就是自动访问网页的程序。和 AI 有关的访问，大致干三种活。

<!-- figure:three-kinds -->
<div class="jrf" role="group" aria-label="先看用途，再决定放不放"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">先看用途，再决定放不放</p><div class="jrf-cards"><div class="t-coral"><b>训练</b><span>收集内容，可能用于训练模型</span><ul><li>如 GPTBot、ClaudeBot</li><li>可单独拒绝</li></ul></div><div class="t-sky"><b>搜索索引</b><span>让网页能出现在搜索答案里</span><ul><li>如 OAI-SearchBot</li><li>拦了会少露出</li></ul></div><div class="t-mint"><b>用户临时访问</b><span>有人提问时现场打开网页</span><ul><li>如 Claude-User</li><li>部分可能不按 robots.txt</li></ul></div></div><p class="jrf-c">三类访问分开设置</p></div>
<!-- /figure -->

打个比方：训练像是把你的书收进教材编写资料库，搜索像是图书馆编目录，用户访问像是有人托朋友来翻某一页。

你可能乐意被编进目录，但不想进教材。分开管就是为了这个。

## 各家的机器人叫什么？

下面按各家官方页面整理。名字要照抄，拼错一个字母规则就落空了。

| 公司 | 训练 | 搜索 | 用户触发 |
|---|---|---|---|
| OpenAI | GPTBot | OAI-SearchBot | ChatGPT-User |
| Anthropic | ClaudeBot | Claude-SearchBot | Claude-User |
| Perplexity | 见下文 | PerplexityBot | Perplexity-User |

Perplexity 写明，PerplexityBot 和 Perplexity-User 都不用于为基础模型训练抓内容。

OpenAI 还有一个 OAI-AdsBot，只访问被提交做广告的页面。Google 的情况特殊，后面单独说。

用户触发这一列要特别留意：

<!-- figure:user-fetch -->
<div class="jrf" role="group" aria-label="用户触发的访问，各家说法不同"><p class="jrf-t">用户触发的访问，各家说法不同 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg04-user-fetch" id="jrf-asg04-user-fetch-1" checked><label for="jrf-asg04-user-fetch-1">OpenAI</label><input type="radio" name="jrf-asg04-user-fetch" id="jrf-asg04-user-fetch-2"><label for="jrf-asg04-user-fetch-2">Claude</label><input type="radio" name="jrf-asg04-user-fetch" id="jrf-asg04-user-fetch-3"><label for="jrf-asg04-user-fetch-3">Perplexity</label><div class="t-coral"><b>ChatGPT-User</b><span>由用户动作发起。</span><ul><li>robots.txt 规则可能不适用</li><li>不决定能否出现在搜索</li></ul></div><div class="t-sky"><b>Claude-User</b><span>用户向 Claude 提问时访问网站。</span><ul><li>可以用 robots.txt 控制</li><li>屏蔽后可能降低可见度</li></ul></div><div class="t-mint"><b>Perplexity-User</b><span>回答提问时可能访问并附链接。</span><ul><li>一般忽略 robots.txt</li><li>要强制拦需在防火墙做</li></ul></div></div><p class="jrf-c">点开看官方怎么写</p></div>
<!-- /figure -->

名单会变，隔一阵回官方页面核一遍，比收藏别人整理的“屏蔽大全”靠谱。

## robots.txt 要怎么写？

robots.txt 放在网站根目录，按“叫谁的名字，给谁定规矩”来写。比如你有个教程站，想出现在 AI 搜索里，但不想内容被拿去训练：

```text
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /
```

几个容易踩的坑：

- 爬虫匹配到点自己名字的分组后，就按那一组走；没匹配到才看 `*` 那组。所以 `*` 里的禁止目录，要在点名分组里再写一遍
- 同一组里规则打架时，匹配路径最长、最具体的那条生效
- 每个子域名要各放一份，Anthropic 特别提醒了这一点
- 改完别急着验收，OpenAI 和 Perplexity 都提到大约需要 24 小时

还有一个隐蔽的：按 RFC 9309（这个协议的正式标准），robots.txt 因服务器错误拿不到时，爬虫要当成全站禁止。文件本身挂了，可能让搜索类爬虫也进不来。

### 到底该拦还是该放？

按你靠什么吃饭来选，没有标准答案。

- **教程、文档、评测站：** 读者靠搜索找来，搜索类一般放行；训练类看你的意愿
- **付费内容：** 别指望 robots.txt 守住，先用登录把内容护好
- **抓得太猛、服务器吃不消：** 先看日志是谁，再决定限速还是拦截

Anthropic 说它支持非标准的 `Crawl-delay` 写法来放慢抓取，比如给 ClaudeBot 设 `Crawl-delay: 1`。它不在通用标准里，别默认每家都认。

如果只想拦一部分目录，也可以把 `Disallow: /` 换成具体路径，比如只拦付费教程所在的目录。记住路径是公开可见的。

## Google-Extended 到底管什么？

它和别的名字不太一样：Google-Extended 没有自己的 User-Agent（访问时自报的身份），抓取用的还是 Google 现有的爬虫，这个词只在 robots.txt 里起控制作用。

所以你在访问日志里找不到它，这很正常。

2023 年 9 月发布时，Google 说它用来让站长决定，网站内容是否帮助改进 Bard 和 Vertex AI 生成式接口背后的模型。

搜索是另一条线。写给 Googlebot 的规则会影响 Google 搜索和它的所有搜索功能，所以别为了躲训练把 Googlebot 拦了。

如果你想退出的是 AI Overviews、AI Mode 这类搜索 AI 功能，Search Console 里另有开关。Google 说退出的网站不会从这些功能拿到流量和展示，相关数据怎么看见 [Search Console 里的 AI 搜索数据](https://jracademy.ai/wiki/ai-search-guide/02-search-console-ai-data)。

## robots.txt 拦得住吗？

拦得住守规矩的。RFC 9309 写得很清楚：这些规则不是访问授权，也不能代替内容安全措施。

说白了，它是门口的告示牌，不是门锁。而且你写进去的路径人人看得到，别拿它藏后台地址。真正私密的内容要加登录验证。

<!-- figure:layers -->
<div class="jrf" role="group" aria-label="三层防线，强度不一样"><p class="jrf-t">三层防线，强度不一样</p><ol class="jrf-layers"><li class="t-coral"><b>robots.txt</b><span>声明哪些可以抓，靠对方遵守</span><em>约定</em></li><li class="t-sky"><b>CDN 或 WAF</b><span>按身份和 IP 段放行或拦截</span><em>强制</em></li><li class="t-mint"><b>登录验证</b><span>私密内容不公开给任何匿名访问</span><em>最稳</em></li></ol><p class="jrf-c">从表达意愿到真正强制</p></div>
<!-- /figure -->

边缘层指请求到达你服务器之前经过的那一层，比如 CDN 或 WAF（网站应用防火墙）。在这里拦，不靠对方自觉。

只看 User-Agent 不够，因为它可以伪造。Google 公布了常用爬虫的 IP 段和反向域名格式，Perplexity 建议把 User-Agent 和它公布的 IP 段一起匹配。

反过来，想放行搜索爬虫时也要查防火墙，别让它被误当成恶意流量挡掉。

Anthropic 提醒，靠封它的 IP 来退出未必可靠，因为这样它连 robots.txt 都读不到。表达意愿还是先写 robots.txt。

还有一个方向叫 Web Bot Auth：让机器人给请求做数字签名，网站就能核对身份。我们看到的是一份 IETF 个人草案（05 版，页面标注有效期到 2026 年 9 月 3 日），别当成已经通行的标准。

### 怎么确认设置生效了？

改完规则别只看文件，要看实际访问。

1. 在浏览器打开 `/robots.txt`，确认返回的是你刚改的内容，不是报错页
2. 等缓存过去。Google 一般把 robots.txt 缓存最多 24 小时，有时更久
3. 翻服务器或 CDN 日志，按机器人名字搜，看它访问了哪些路径
4. 对可疑请求核对 IP 段，名字对、来源不对的当冒充处理

文件也别写成长篇大论。Google 对 robots.txt 有 500 KiB 的大小上限。

假设日志里有个自称 GPTBot 的访问还在读全站，先别急着说 OpenAI 不守规矩。查一下它的 IP 在不在 OpenAI 公布的列表里，再看改规则过了多久。

### 能让 AI 爬虫付费吗？

Cloudflare 的 AI Crawl Control 能让你按爬虫选择放行、收费或拦截，还能看到哪些爬虫违反了 robots.txt。

其中按次收费的 pay per crawl 仍是内测（private beta），不是开个开关人人可用。拦截时也可以返回 402（需要付款）状态码，表明想收费。

返回 402 只是发出信号，对方付不付是另一回事。什么时候值得研究？内容量大、有明显训练价值的出版类网站。个人小站先把放行和拦截理清就够了。

## “不许拿去训练”有通用写法吗？

正在形成，还没定。IETF 的 aipref 工作组在起草一套词汇，比如用 `train-ai` 表示训练、`search` 表示搜索。

到 2026 年 12 月 14 日的 09 版仍是草案，文内写明内容不代表工作组共识。

厂商这边，Anthropic 说自 2026 年 10 月 30 日起开始识别一个机器可读的训练偏好信号；如果你的 robots.txt 点名了 ClaudeBot，以点名规则为准。

Google 的爬虫页面写着，计划在 2027 年初支持一个共享的训练偏好信号。计划就是计划，现在想拦，还是老老实实点名写。

另外，这些设置表达的是意愿，不是法律结论。版权问题见 [AI 训练数据和版权](https://jracademy.ai/wiki/ai-rules-for-developers/05-copyright-and-training-data)。

## 常见误区

**“屏蔽所有带 AI 的爬虫最安全。”** 屏蔽 OAI-SearchBot 的网站不会出现在 ChatGPT 搜索回答里。先想清楚你要不要这份露出。

**“拦了 GPTBot，ChatGPT 就打不开我的页面。”** 训练和用户访问是两回事，ChatGPT-User 另算，而且 robots.txt 可能对它不适用。

**“写进 llms.txt 也能拦。”** 不能，控制访问的是 robots.txt，详见 [llms.txt 有用吗](https://jracademy.ai/wiki/ai-search-guide/03-llms-txt)。

**“拦了以后，以前抓走的内容就撤回了。”** 别这么指望。Anthropic 对 ClaudeBot 的说法针对的是网站今后的内容。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-search-guide-04-ai-crawler-control)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [AI 搜索怎么选网站来引用](https://jracademy.ai/wiki/ai-search-guide/01-how-ai-search-cites-websites)
- [llms.txt 有用吗](https://jracademy.ai/wiki/ai-search-guide/03-llms-txt)

现在就能做：打开你网站的 `/robots.txt`，把每条规则对应到训练、搜索、用户访问三类，对不上的逐条查官方页面。

## 资料来源

- OpenAI 爬虫说明：https://developers.openai.com/api/docs/bots
- Anthropic 爬虫说明：https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Perplexity 爬虫说明：https://docs.perplexity.ai/guides/bots
- Google 常用爬虫列表：https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers
- Google-Extended 发布文章：https://blog.google/technology/ai/an-update-on-web-publisher-controls/
- Google 给站长的新控制项：https://blog.google/products-and-platforms/products/search/new-controls-website-owners/
- RFC 9309：https://www.rfc-editor.org/rfc/rfc9309.txt
- Google 的 robots.txt 解析说明：https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- Cloudflare AI Crawl Control：https://developers.cloudflare.com/ai-crawl-control/
- Cloudflare 管理 AI 爬虫：https://developers.cloudflare.com/ai-crawl-control/features/manage-ai-crawlers/
- IETF AI 使用偏好词汇草案：https://datatracker.ietf.org/doc/draft-ietf-aipref-vocab/
- Web Bot Auth 架构草案：https://datatracker.ietf.org/doc/html/draft-meunier-web-bot-auth-architecture

---
title: "llms.txt 有用吗：它是什么、谁会读、要不要做"
wiki: "ai-search-guide"
order: 3
description: "llms.txt 是一份给 AI 智能体看的网站导读提案。没有证据表明它能提升搜索排名，Google 明说搜索不用它。开发文档站值得做，多数普通网站不用急。"
---

**快速回答**

llms.txt 是放在网站上的一个 Markdown 文件，给 AI 智能体指路用的。想靠它提升搜索排名，目前没有证据说它有用，Google 明说自己的搜索忽略它。

- 它是一份提案，爬虫没有义务读
- 它不能拦任何人，拦爬虫要靠 robots.txt
- Ahrefs 的统计里，97% 的 llms.txt 在一个月内没被请求过
- 提案方说它用得最多的场景是软件文档
- 做的话保持短、准、有人维护

## llms.txt 到底是什么？

网页是做给人看的：导航、广告、脚本一大堆。AI 智能体（能自己查资料、干活的 AI 程序）想从里面扒出正文，又费劲又容易出错。

llms.txt 的提案思路很朴素：在网站上放一个简短的 Markdown 文件，写清这个站是干什么的，再列出重要资料的链接。

打个比方，它像商场一楼的导览牌。不管你进哪家店，只告诉你该往哪走。

提案由 Jeremy Howard 在 2024 年提出，现在页面上是 v2.1。智能体读到它后，按需要顺着链接去取细节，文件本身保持小巧，塞得进模型的上下文（一次能读进去的内容量）。

<!-- figure:how-used -->
<div class="jrf" role="group" aria-label="智能体先看导览，再按需取页面"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">智能体先看导览，再按需取页面</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">用户</i><u aria-label="发给">→</u><i class="t-sky">智能体</i></span><span>帮我查这个库怎么用</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-mint">网站</i></span><span>读取 llms.txt</span></li><li><span class="jrf-who"><i class="t-mint">网站</i><u aria-label="发给">→</u><i class="t-sky">智能体</i></span><span>简介和链接清单</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-mint">网站</i></span><span>取相关的那一页</span></li><li><span class="jrf-who"><i class="t-sky">智能体</i><u aria-label="发给">→</u><i class="t-coral">用户</i></span><span>根据页面内容作答</span></li></ol><p class="jrf-c">按 llms.txt 提案描述的预期用法画的</p></div>
<!-- /figure -->

## 这个文件长什么样？

格式是普通的 Markdown，顺序有规定。唯一必须有的是一个一级标题，写项目或网站名。

比如你在做一个开源小工具的文档站，最小版本可以是这样：

```markdown
# MyTool

> MyTool is a command line tool that renames photo files.

## Docs

- [Quick start](https://example.com/docs/quickstart.md): install and first run
- [Command reference](https://example.com/docs/commands.md): all options
```

标题下面那段引用是简短摘要，二级标题下面是链接清单，每条链接后面可以用冒号加一句说明。摘要和清单都是可选项，但没有链接的导览牌，挂了也指不了路。

文件可以放在根目录的 `/llms.txt`，也可以放在子路径，比如 `/docs/llms.txt`，只覆盖那个路径下的页面。

提案还建议给重要页面另备一份干净的 Markdown 版本，让链接指过去。比如网页是 `/docs/page.html`，就另外提供 `/docs/page.md`。

这两件事要分开看，别做了一半就以为齐活了。llms.txt 是那份目录，Markdown 版页面是目录指向的内容。只做目录、链接全指向复杂的网页，智能体还是得自己从一堆导航和脚本里找正文。

提案页面还提到，OpenAI、Anthropic 和 Gemini 都给自家开发者文档放了 llms.txt。这说明它在文档场景里有人用，但不能推出“这些公司的搜索会因此照顾你”。

## Google 搜索会看它吗？

不会。Google 的生成式 AI 优化指南说得很直接：要出现在搜索里（包括 AI 功能），不需要新建任何机器可读文件，搜索本身不使用它们。

指南还补了一句：你为别的系统维护它完全可以，对 Google 搜索的可见度和排名既没坏处也没好处。

容易让人糊涂的是，Chrome 团队的检测工具 Lighthouse 里又有一项实验性的 llms.txt 检查，属于“智能体浏览”类审计。

据 Ahrefs 报道，Google 的 John Mueller 解释过：它不是为搜索做的，更像给 AI 编程工具解析开发文档时省点 token 的权宜办法。token 就是模型计费和处理文字的小单位。

所以两件事别混：搜索排名是一回事，智能体干活方不方便是另一回事。

## 实际上谁在读？

Ahrefs 在 2026 年 6 月发布了一份统计：样本是 2026 年 5 月有流量、装了它家网站分析工具的 137,210 个域名。

<!-- figure:ahrefs-bots -->
<div class="jrf" role="group" aria-label="取 llms.txt 的请求里，AI 检索爬虫很少"><p class="jrf-t">取 llms.txt 的请求里，AI 检索爬虫很少</p><div class="jrf-bars"><div><span>SEO 审计工具</span><b>21.7%</b><i><s style="width:86.8%"></s></i></div><div><span>AI 智能体</span><b>10.5%</b><i><s style="width:42.0%"></s></i></div><div><span>AI 训练爬虫</span><b>5.3%</b><i><s style="width:21.2%"></s></i></div><div><span>AI 助手</span><b>2.5%</b><i><s style="width:10.0%"></s></i></div><div><span>AI 检索爬虫</span><b>1.1%</b><i><s style="width:4.4%"></s></i></div></div><p class="jrf-c">Ahrefs 2026 年 5 月数据，占请求总数的份额，仅列部分类别</p></div>
<!-- /figure -->

几个关键发现：

- 28% 的域名放了 llms.txt；Ahrefs 自己提醒这群用户偏技术，应当看作上限
- 放了文件的站里，97% 整个 5 月没收到任何请求
- 收到的请求里 96% 来自机器人
- 图里的比例是占这些请求的份额，样本只剩约 1.1K 个域名

在点得出名字的 AI 类里，替用户办事的智能体占 10.5%，是最大的一块。回答实时提问的 AI 检索爬虫只有 1.1%。

另外，没放文件的网站，没有 AI 机器人主动来找过。还有，抓走了不等于读了、用了。

这是一家公司基于自家用户的观察，只看一个月。拿它当参考很好，别当成全网定律。

### 大家放的文件质量怎么样？

非营利的网页存档项目 Common Crawl 分析了 2026 年 7 月那次抓取。在抽样的主机里，11.72% 的 `/llms.txt` 网址返回了文本内容。

他们研究的是文件里写了什么，发现 68.27% 是模板生成的，比如建站平台和插件自动写的。

链接按规范附了说明的只有 32.94%，还有 22.56% 的文件一个链接都没有。架子搭得像样，货架是空的。

## 它和 robots.txt、sitemap 有什么区别？

名字长得像，又都放在网站上，很容易被当成一家人。其实干的活完全不同，不能互相顶替。

<!-- figure:three-files -->
<div class="jrf" role="group" aria-label="三个文件各管一件事"><p class="jrf-t">三个文件各管一件事</p><div class="jrf-cards"><div class="t-coral"><b>robots.txt</b><span>告诉爬虫哪些访问可以接受</span><ul><li>管放行和拦截</li><li>靠爬虫自觉遵守</li></ul></div><div class="t-sky"><b>sitemap.xml</b><span>列出站内可收录的页面</span><ul><li>面向搜索引擎</li><li>通常是全量清单</li></ul></div><div class="t-mint"><b>llms.txt</b><span>给智能体的精选导览</span><ul><li>按需读取</li><li>不控制访问</li></ul></div></div><p class="jrf-c">从左到右：能不能进、有哪些页、该先看什么</p></div>
<!-- /figure -->

Common Crawl 记录到一个很典型的坑：有人把“禁止某爬虫”写进了 llms.txt，实际的 robots.txt 里却没拦，等于什么都没拦。

想控制谁能抓，看 [AI 爬虫怎么放行和拦截](https://jracademy.ai/wiki/ai-search-guide/04-ai-crawler-control)。

## 什么网站值得做，什么网站不用急？

提案页面说，llms.txt 用得最多的是软件文档，编程智能体顺着它找接口说明和教程。

<!-- figure:should-you -->
<div class="jrf" role="group" aria-label="先看你是哪类网站"><p class="jrf-t">先看你是哪类网站 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg03-should-you" id="jrf-asg03-should-you-1" checked><label for="jrf-asg03-should-you-1">开发文档</label><input type="radio" name="jrf-asg03-should-you" id="jrf-asg03-should-you-2"><label for="jrf-asg03-should-you-2">机构网站</label><input type="radio" name="jrf-asg03-should-you" id="jrf-asg03-should-you-3"><label for="jrf-asg03-should-you-3">个人博客</label><input type="radio" name="jrf-asg03-should-you" id="jrf-asg03-should-you-4"><label for="jrf-asg03-should-you-4">建站平台</label><div class="t-coral"><b>值得做</b><span>编程智能体是最接近目标读者的一群。</span><ul><li>链接接口说明和教程</li><li>配 Markdown 版页面</li></ul></div><div class="t-sky"><b>可以试</b><span>提案举过企业结构与政策、学校课程信息这类用法。</span><ul><li>先确认有智能体在访问</li></ul></div><div class="t-mint"><b>不用急</b><span>为搜索流量做它，看不到依据。</span><ul><li>先把内容和收录做好</li></ul></div><div class="t-sunshine"><b>先查一下</b><span>有些平台和插件会自动生成。</span><ul><li>打开看看内容对不对</li></ul></div></div><p class="jrf-c">点开和你最接近的一类</p></div>
<!-- /figure -->

不用急的情况也很多：个人博客、展示型官网、只想多点搜索流量的内容站。把时间花在页面能不能被收录、内容有没有独到之处上，见 [AI 搜索怎么选网站来引用](https://jracademy.ai/wiki/ai-search-guide/01-how-ai-search-cites-websites)。

决定要做，就记住几件事：

- 先查自己的访问日志，看有没有智能体来过
- 在页面和文档里给它放链接，智能体多半是被指过去才读
- 像管代码一样管它：进版本控制、限制谁能改、改动有提醒
- 只写链接和说明，不写像命令的话，只链接自己控制的资源
- 平台自动生成的版本也要看一遍

后面几条是为了安全。智能体容易信任这种文件，被人篡改或过期，读到的智能体都会被带偏。

### 怎么判断做了有没有用？

别用“排名涨没涨”来判断，它本来就不管这件事。可以看两样。

第一看日志：发布前后，有没有智能体请求这个文件，之后有没有接着取它链接的页面。只有前者没有后者，说明被拿走了，未必被用上。

第二看效果：拿你读者常问的几个问题考一下智能体，只给它这一个入口。比如那个改照片文件名的小工具，可以问“怎么批量改名”“有没有预览选项”。

答错或答不上来，多半是链接说明写得太含糊，或者目标页面里根本没写。改说明、补文档，再问一遍。

提案的写作建议也很实在：用简洁清楚的话，链接配上简短说明，少用没解释的黑话。其实这几条拿来写给人看的文档目录，也一样好使。

## 常见误区

**“放了 llms.txt，ChatGPT 就会引用我。”** 目前的数据不支持。AI 检索爬虫很少取它，也不会主动找不存在的文件。

**“它是给 AI 的 robots.txt。”** 不是。它什么都不允许，也什么都不禁止。

**“把全站内容塞进去最保险。”** 提案的本意是短小的导览，细节放在链接后面。塞太满，智能体反而装不下。

**“生成一次就完事。”** 页面搬了、接口改了，导览牌还指着旧路，比没有更坑人。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-search-guide-03-llms-txt)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [AI 爬虫怎么放行和拦截](https://jracademy.ai/wiki/ai-search-guide/04-ai-crawler-control)
- [网站怎么给 AI 智能体用](https://jracademy.ai/wiki/agent-protocols-guide/09-agent-ready-website)

想做的话，先写一版最小文件，只交给智能体这一个入口，问它几个关于你文档的问题，答得上来再发布。

## 资料来源

- llms.txt 提案：https://llmstxt.org/
- Google 生成式 AI 搜索优化指南：https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Ahrefs 的 llms.txt 研究：https://ahrefs.com/blog/llmstxt-study/
- Common Crawl 的 llms.txt 内容分析：https://commoncrawl.org/blog/a-content-analysis-of-llms-txt-files-from-the-july-2026-crawl-archive

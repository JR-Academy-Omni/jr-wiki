---
title: "网站怎么给 AI 智能体用：结构、表单、验证和测试清单"
wiki: "agent-protocols-guide"
order: 9
description: "先把网站做到人好用：语义 HTML、清楚的表单标签、稳定布局、写明价格库存，再放行经过验证的机器人，用 Lighthouse 检查，最后才考虑 WebMCP。"
---

**快速回答**

想让智能体顺利用你的网站，先做好基本功：按钮是真按钮、表单有标签、页面不乱跳、关键信息写成文字。然后别让防护规则误伤守规矩的机器人，再考虑用 WebMCP 把功能直接开放出来。

- 智能体主要靠截图、HTML 和可访问性树认页面
- 对读屏软件友好的改动，对智能体通常也友好
- 价格、库存、运费、退货条件要写清楚，别只画在图里
- Web Bot Auth 可以帮你认出是哪家机器人
- Lighthouse 有一组实验性的 Agentic Browsing 检查

## 智能体是怎么“看”你的网站的？

它不像人一样盯着屏幕欣赏设计。web.dev 把方式归成三种：截图、原始 HTML、可访问性树（浏览器整理出来的一份页面语义清单，写着每个控件是什么、叫什么、现在什么状态）。

<!-- figure:three-views -->
<div class="jrf" role="group" aria-label="智能体有三条看页面的路，每条都要给清楚信号"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">智能体有三条看页面的路，每条都要给清楚信号</p><div class="jrf-cards"><div class="t-coral"><b>截图</b><span>视觉模型认画面</span><ul><li>看位置、大小、颜色</li><li>布局乱跳会认错</li><li>较慢、较费 token</li></ul></div><div class="t-sky"><b>HTML</b><span>读 DOM 结构</span><ul><li>看嵌套和层级</li><li>按钮属于哪个商品</li><li>看属性和文字</li></ul></div><div class="t-mint"><b>可访问性树</b><span>页面的语义清单</span><ul><li>角色、名称、状态</li><li>忽略样式噪音</li><li>读屏软件也用它</li></ul></div></div><p class="jrf-c">对照着看每条路依赖什么。依据 web.dev。</p></div>
<!-- /figure -->

很多智能体会组合着用：用 DOM 和可访问性树拿到可操作元素，再和画面对照。所以任何一路信号很乱，都可能让它点错。

全章拿一个场景说事：比如你有个卖跑鞋的小店，用户让智能体“买一双我的尺码，别超预算”。

## 按钮和链接要怎么写？

用 `button` 和 `a` 标签，别拿一个 `div` 加点样式就当按钮。人看着像按钮就行，机器看到的却是一块普通盒子。

```html
<button type="button">加入购物车</button>

<!-- 实在用不了语义标签时 -->
<div role="button" tabindex="0">加入购物车</div>
```

第二种写法只是补救，能用第一种就用第一种。

另外几条 web.dev 的建议：

- 可点的元素设 `cursor: pointer`
- 完成操作要用到的控件要看得见，面积大于 8 平方像素
- 别用透明浮层盖住按钮，视觉分析可能把被盖住的元素丢掉

8 平方像素只是防止被过滤掉的底线，别真做那么小。

## 表单怎么让它填对？

每个输入框配一个 `label`，用 `for` 指过去。占位文字一输入就消失，不能顶替标签。

```html
<label for="shoe-size">鞋码（EU）</label>
<select id="shoe-size" name="shoe-size">
  <option>41</option>
  <option>42</option>
</select>
```

标签里把单位和格式说明白：是 EU 码还是 US 码，日期按什么顺序，金额含不含税。出错时在字段旁边用文字说原因，只把边框变红，读屏软件和智能体都可能看不懂。

## 价格、库存和布局要注意什么？

智能体要替人做决定，你没写清的地方它只能猜。跑鞋页面至少让这些信息以文字出现：当前价格和币种、各尺码有没有货、运费、到货时间、能不能退。

这不是小题大做。据 CNBC 报道，一项 Visa 研究里智能体做购物任务时，失败的运行有一半以上是买了不符合需求的东西。那项研究没有说原因出在网站，不过把信息写清楚总归少一个坑。

布局也要稳。广告晚加载、图片没给尺寸、内容突然插进来，按钮就挪了位置。智能体刚认准“加入购物车”，一点下去成了别的。Lighthouse 用 CLS（累积布局偏移，页面跳得有多厉害）来衡量它。

同一类按钮在不同品类页面上也尽量放同一个位置。

## 除了网页，商品信息还能从哪里给出去？

智能体和 AI 搜索不一定只靠翻你的页面。Google 的指南提到，AI 回答里可能出现商品和本地商家信息，Merchant Center 的商品数据源（feed）和 Google Business Profile 能帮你的商品、服务出现在里面。这是增加曝光的机会，不是保证。

对跑鞋小店来说，要紧的是两边一致。数据源里写有货，页面上却显示售罄，智能体白跑一趟，用户也会生气。改价、下架时，让页面和数据源从同一份库存数据生成，别靠人手抄两遍。

更完整的结账协议，比如 UCP，属于下一步的事。先把页面和数据理顺，接什么协议都省力。

## 怎么不误伤守规矩的机器人？

智能体常常卡在登录和验证码上。CNBC 的报道提到，有时得真人出手过验证码才能继续。也有网站是无意中拦掉了购物智能体。

解决办法不是拆掉防护，而是先分清来的是谁。Web Bot Auth 让机器人用私钥给请求签名，你（或你的 CDN）用公钥核对。Cloudflare 把它作为验证机器人和智能体的方法之一。它依赖的 IETF 规范目前还是草案。

<!-- figure:verify-flow -->
<div class="jrf" role="group" aria-label="先认出是谁，再决定放不放"><p class="jrf-t">先认出是谁，再决定放不放</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>机器人签名</b><span>用私钥给请求签名</span></li><li class="t-sky"><span class="jrf-n">2</span><b>取公钥</b><span>从运营方域名的固定目录拿</span></li><li class="t-mint"><span class="jrf-n">3</span><b>核对</b><span>检查签名和过期时间</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>按规则处理</b><span>决定能看、能填还是能下单</span></li></ol><p class="jrf-c">从第一步往下看；签名验证由你的服务器或 CDN 完成。</p></div>
<!-- /figure -->

两点要想清楚。验证通过只说明运营方是谁，不说明背后的用户是谁、有没有权花钱。要不要让智能体下单，是你的业务决定，条款里也最好写明。身份和授权的细节见 [智能体怎么登录和授权](https://jracademy.ai/wiki/agent-protocols-guide/07-agent-identity-authorization)，付款见 [智能体怎么付款](https://jracademy.ai/wiki/agent-protocols-guide/08-agent-payments)。

反过来，想拦哪些爬虫，参考 [AI 爬虫怎么放行和拦截](https://jracademy.ai/wiki/ai-search-guide/04-ai-crawler-control)。

## 要不要上 WebMCP？

WebMCP 是一个提议中的网页标准：网页把“搜索商品”“结账”这类功能声明成工具，带上输入格式，智能体直接调用，不用一下一下模拟点击。

它有两种写法：给现有 HTML 表单加标注（Declarative API），或者用 JavaScript 定义（Imperative API）。Chrome 从 149 版开始提供 origin trial（限期试用报名），接口还在变。细节看 [WebMCP 是什么](https://jracademy.ai/wiki/agent-protocols-guide/06-webmcp)。

顺序建议是先做好人能用，再做 WebMCP。它适合当渐进增强：浏览器不支持时，网站照常工作。买东西这类敏感操作，记得让用户弹窗确认。

它也有限制：主要为有人参与的本地浏览器流程设计；智能体要访问到你的页面才知道有哪些工具。

## 怎么测试？

Chrome 的 Lighthouse 有个 Agentic Browsing 类别，要 Chrome 150 或更高版本，目前是实验性的。它看几样东西：

- 控件有没有程序能读到的名称，可访问性树是否完整
- 能交互的内容有没有被从可访问性树里藏掉
- 布局偏移（CLS）
- WebMCP 工具注册和结构，以及根目录有没有 llms.txt

它不给 0 到 100 分，而是显示通过了几项。

llms.txt 别理解错：Google 说它的搜索不使用这类文件，放了不加分也不扣分。别的服务用得上再做，详见 [llms.txt 有用吗](https://jracademy.ai/wiki/ai-search-guide/03-llms-txt)。同样，Google 说生成式 AI 搜索不要求结构化数据。

工具跑完，再自己走一遍：只用键盘能不能从选鞋走到结账？打开 Chrome DevTools 的可访问性树，按钮有没有名字？找个浏览器智能体试一次下单流程，用测试环境，别真扣款。

<!-- figure:site-checklist -->
<div class="jrf" role="group" aria-label="十项勾完，智能体和真人都更好办事"><p class="jrf-t">十项勾完，智能体和真人都更好办事 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-apg09-site-checklist-1"><label for="jrf-apg09-site-checklist-1">按钮和链接用语义标签</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-2"><label for="jrf-apg09-site-checklist-2">每个输入框都有关联的标签</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-3"><label for="jrf-apg09-site-checklist-3">只用键盘能走完整个流程</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-4"><label for="jrf-apg09-site-checklist-4">没有透明浮层挡住控件</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-5"><label for="jrf-apg09-site-checklist-5">图片和广告位预留尺寸，页面不乱跳</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-6"><label for="jrf-apg09-site-checklist-6">价格、币种、库存和退货条件写成文字</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-7"><label for="jrf-apg09-site-checklist-7">报错在字段旁用文字说明原因</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-8"><label for="jrf-apg09-site-checklist-8">安全规则不误拦已验证的机器人</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-9"><label for="jrf-apg09-site-checklist-9">下单、删除等操作前要用户确认</label></div><div><input type="checkbox" id="jrf-apg09-site-checklist-10"><label for="jrf-apg09-site-checklist-10">跑过 Lighthouse 检查，并实测过一次流程</label></div><p class="jrf-count" data-total="10"><span>已勾选</span></p></div><p class="jrf-c">挑一条下单或报名流程，边走边勾。</p></div>
<!-- /figure -->

## 什么时候不用专门做？

如果你的网站就是几篇文章、没有要办的事，语义 HTML 和稳定布局做好就够了，不必为智能体另做一套。Google 的指南也是这个态度：业务相关、又有余力时再研究智能体体验。

内部后台、只给员工用的系统，有接口的话直接给接口，往往比让智能体点页面稳。想比较几种做法，看 [浏览器智能体怎么选](https://jracademy.ai/wiki/realtime-multimodal-guide/04-browser-agents)。

考考自己：

<!-- figure:site-quiz -->
<div class="jrf" role="group" aria-label="先想再点开，三个常见判断题"><p class="jrf-t">先想再点开，三个常见判断题 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>价格只做在促销海报图片里，有什么问题？</summary><div>靠 HTML 和可访问性树的智能体读不到，只能靠看图猜。把价格写成页面文字。</div></details><details><summary>机器人通过了 Web Bot Auth，能直接让它下单吗？</summary><div>不能只凭这个。它说明的是运营方身份，不说明最终用户和授权范围。</div></details><details><summary>浏览器不支持 WebMCP，网站会坏吗？</summary><div>不该坏。把它当渐进增强，原来的页面和表单照常能用。</div></details></div><p class="jrf-c">每题想好答案再展开。</p></div>
<!-- /figure -->

## 常见误区

**“得专门做一个给 AI 看的版本。”** 两套页面容易对不上。web.dev 的建议基本都能同时让真人受益。

**“把验证码全关掉就行了。”** 这会把滥用者一起请进来。该做的是识别和分级。

**“加了 WebMCP，可访问性就不用管了。”** 不支持它的智能体仍然要靠页面本身。

**“Lighthouse 全过，智能体就一定能下单。”** 它查的是一组固定信号，不代替真实流程测试。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-09-agent-ready-website)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [WebMCP 是什么](https://jracademy.ai/wiki/agent-protocols-guide/06-webmcp)
- [智能体怎么付款](https://jracademy.ai/wiki/agent-protocols-guide/08-agent-payments)
- [智能体协议地图](https://jracademy.ai/wiki/agent-protocols-guide/01-agent-protocols-map)

今天花十分钟就能做：打开最重要的那个表单，不碰鼠标填一遍。卡住的地方，多半智能体也会卡。

## 资料来源

- web.dev 智能体友好网站指南：https://web.dev/articles/ai-agent-site-ux
- Chrome WebMCP 文档：https://developer.chrome.com/docs/ai/webmcp
- Lighthouse Agentic Browsing：https://developer.chrome.com/docs/lighthouse/agentic-browsing/
- Cloudflare Web Bot Auth：https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/
- Google 生成式 AI 搜索优化指南：https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- CNBC 关于购物智能体的报道：https://www.cnbc.com/2026/11/27/ai-shopping-agents-retailer-blocks.html

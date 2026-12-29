---
title: "浏览器智能体怎么选：看截图、读页面结构和直接调接口的区别"
wiki: "realtime-multimodal-guide"
order: 4
description: "浏览器智能体操作网页主要有三条路：看截图点击、读页面结构、直接调网页提供的工具或接口。能用接口就用接口，其次读结构，截图留给前两条够不着的地方，关键操作永远让人确认。"
---

**快速回答**

选浏览器智能体，先看它“怎么看网页”。网页肯提供工具或接口就直接调；没有就读页面结构；结构里也看不到的东西，才靠截图加坐标点击。涉及登录和付款的步骤，留一道人工确认。

- 直接调工具：步骤少、意图清楚，前提是网站自己愿意提供
- 读页面结构：不需要视觉模型，适合表单、后台、测试
- 看截图：覆盖面广，但每一步都要模型“猜”该点哪里
- 浏览器插件用的是你的登录态，方便和风险是同一件事

## 浏览器智能体到底在做什么？

浏览器智能体，就是能替你打开网页、读内容、点按钮、填表单的 AI。它干活是个循环：看一眼页面，决定下一步，动手，再看一眼。

全章用一个例子串起来。假设你是社团干事，每周要在场地预约网站上查周六下午的空房，填好活动信息，再提交申请。

这件事对人来说三分钟。对智能体来说，难点在第一步：它“看”到的网页长什么样。看法不同，后面的稳定性、花费和查账难度全不一样。

如果你想先了解更大范围的“AI 操作整台电脑”，可以翻 [AI 操作电脑是怎么做到的](https://jracademy.ai/wiki/realtime-multimodal-guide/03-computer-use-agents)。

## 截图、页面结构、直接调接口有什么区别？

打个比方，去一家餐厅点菜。看截图像隔着橱窗指菜；读页面结构像拿到一份印好的菜单；调接口像直接把单子递进后厨。

<!-- figure:three-ways -->
<div class="jrf" role="group" aria-label="三条路的差别在智能体“看到”什么"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">三条路的差别在智能体“看到”什么 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-rmg04-three-ways" id="jrf-rmg04-three-ways-1" checked><label for="jrf-rmg04-three-ways-1">看截图</label><input type="radio" name="jrf-rmg04-three-ways" id="jrf-rmg04-three-ways-2"><label for="jrf-rmg04-three-ways-2">读结构</label><input type="radio" name="jrf-rmg04-three-ways" id="jrf-rmg04-three-ways-3"><label for="jrf-rmg04-three-ways-3">调接口</label><div class="t-coral"><b>看图找坐标</b><span>模型看页面图片，决定点哪个位置。</span><ul><li>能碰到结构里没暴露的元素</li><li>需要看得懂图的模型</li><li>版式一变容易点歪</li></ul><em>例子：先认出日历上哪一格是周六</em></div><div class="t-sky"><b>照页面清单点名</b><span>读浏览器生成的可访问性树，按元素名称操作。</span><ul><li>不需要视觉模型</li><li>指向比坐标明确</li><li>页面标注差时会吃亏</li></ul><em>例子：在清单里找到日期输入框</em></div><div class="t-mint"><b>直接填参数</b><span>网站把功能声明成工具，或开放 API。</span><ul><li>步骤少，意图清楚</li><li>前提是网站提供</li></ul><em>例子：调一次“查空房”拿结果</em></div></div><p class="jrf-c">点开每一种，对照场地预约的例子</p></div>
<!-- /figure -->

**看截图**：模型收到一张图，判断按钮在哪个坐标，然后点过去。画在画布上的图表、没有文字标注的图标，这条路也能碰到。代价是按钮挪了位置、弹窗盖住了，它就可能点歪。

**读页面结构**：这里读的是可访问性树（accessibility tree），也就是浏览器给读屏软件用的那份“页面清单”：这是按钮，叫“提交”；这是输入框，叫“活动名称”。模型照着清单点名操作。

**直接调工具或接口**：网站自己声明“我这里能查空房、能提交申请，需要这几个参数”。智能体不用找按钮，直接填参数调用。

拿场地预约来说：截图派要先认出日历上哪个格子是周六；结构派在清单里找到日期控件；接口派调一个“查空房”就拿到结果。

### 读页面结构的方案是怎么工作的？

代表是微软的 Playwright MCP。MCP 是一套让模型接外部工具的协议，不熟的话看 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。

它的说明文档写得很直白：用可访问性树的结构化快照操作网页，不走像素，也不需要视觉模型。文档认为这样能避开截图方案常见的指向含糊问题。

它也能截图。默认动作仍以快照为准；打开视觉能力（`--caps=vision`）后，快照里没暴露的元素可以按坐标点。所以这两条路不是二选一，可以搭着用。

给 MCP 客户端装它，通用配置长这样：

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    }
  }
}
```

如果你用的是写代码的智能体，它的文档还提了另一个选项：Playwright CLI 配 Skill。理由是命令行调用更省 token，不用把大段工具说明和页面树塞进上下文。

MCP 版则适合要一直保持浏览器状态、反复观察页面的任务，比如探索式自动化和长时间运行的流程。

### 网页直接提供工具，是不是最好的？

能用的时候，通常是最省心的。Chrome 在推的 WebMCP 就是这个思路：网页用 JavaScript 或在 HTML 表单上加标注，把功能声明成工具。

Chrome 的文档说，这比让智能体模拟点击更可靠，因为模拟点击步骤多，每一步都要靠智能体自己理解。工具还会在页面上可见地执行，你看得到它干了什么。

先别急着高兴。WebMCP 目前是提议中的网页标准，在 Chrome 149 起以 origin trial（限期试用）的形式开放，文档也写了它还在讨论、可能变化。

它还有个现实限制：智能体得先打开那个网站，才知道有没有工具可调。想细看可以读 [WebMCP 是什么](https://jracademy.ai/wiki/agent-protocols-guide/06-webmcp)。

如果场地网站本身开放了正式的 API，那就更简单了：写个脚本调接口，连浏览器都不用开。

## 稳定性、成本和可审计性怎么比？

可审计性，说白了就是出事以后能不能查清它做了什么。三条路放一起看：

| 看什么 | 看截图 | 读页面结构 | 调工具或接口 |
|---|---|---|---|
| 怕什么 | 版式变化、弹窗 | 标注缺失的页面 | 网站没提供 |
| 模型要求 | 需要看得懂图 | 处理文字即可 | 处理文字即可 |
| 主要开销 | 图片 | 页面树和工具说明 | 调用参数和结果 |
| 事后查账 | 翻截图和坐标 | 看元素名和动作 | 看调用记录 |

这张表是按工作方式推出来的倾向，不是跑分。页面树也可能很长，结构方案未必每次都更便宜，拿你自己的任务实测最靠谱。

准确率也别想当然。据 CNBC 报道，Visa 一项研究让 12 家 AI 实验室的 22 个模型做购物任务，约 43% 的测试没有成功。

在失败的那些里，超过一半是买了不符合要求的商品。任务“跑完了”和“办对了”是两回事，验收要看结果。怎么做评测可以看 [智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。

## Playwright MCP、browser-use、浏览器插件各适合谁？

<!-- figure:pick-tool -->
<div class="jrf" role="group" aria-label="按你是谁来挑工具"><p class="jrf-t">按你是谁来挑工具</p><div class="jrf-cards"><div class="t-coral"><b>Playwright MCP</b><span>开发者、测试</span><ul><li>读结构化页面快照</li><li>接进支持 MCP 的客户端</li><li>适合测试和长流程</li></ul></div><div class="t-sky"><b>browser-use</b><span>会写 Python 的人</span><ul><li>开源，MIT 许可</li><li>命令行、库、云服务三种用法</li><li>模型和云浏览器另外收费</li></ul></div><div class="t-mint"><b>Claude in Chrome</b><span>日常办公的人</span><ul><li>侧边栏下指令</li><li>用你正在用的 Chrome</li><li>需要付费套餐</li></ul></div></div><p class="jrf-c">依据各项目的官方说明整理</p></div>
<!-- /figure -->

**browser-use** 是一个开源的浏览器智能体项目，MIT 许可。给它一个任务，模型会写 Python 代码，通过 Chrome 的调试协议（CDP）控制真实浏览器。

它有命令行、Python 库、全托管云服务三种用法。注意库的默认设置用的是它家云端浏览器和模型，按量收费；要用本地浏览器得自己指定。

它的 README 还建议把版本号锁死，因为更新快，新版本可能让旧代码跑不动。

**浏览器插件** 这边以 Claude in Chrome 为例：装在 Chrome 里，在侧边栏下指令，它能读页面、点击、打字、填表。

按官方帮助页，它面向付费套餐，不支持其他 Chromium 内核浏览器和手机。侧边栏默认是自动批准模式，需要你点头的动作才停下来，上手前记得看一眼权限设置。

## 带着登录态干活，风险在哪？

最大的新风险叫间接提示词注入：网页里藏着写给智能体看的话，让它以为是指令。Chrome 安全团队说，它可能来自恶意网站、嵌入的第三方框架，甚至一条用户评论。

放到例子里：场地网站的评论区有人留了段话，智能体读到后跑去做别的事。而它手里正拿着你的登录状态。

Chrome 给自家智能体功能做的分层防护，很值得当设计清单抄：

<!-- figure:chrome-guard -->
<div class="jrf" role="group" aria-label="防注入靠好几层，没有单独一招管用"><p class="jrf-t">防注入靠好几层，没有单独一招管用</p><ol class="jrf-layers"><li class="t-coral"><b>对齐审查模型</b><span>另一个不读网页原文的模型，检查每个动作是否符合你的目标，不符合就否决。</span></li><li class="t-sky"><b>限定网站来源</b><span>只让智能体读写和当前任务相关的网站。</span></li><li class="t-mint"><b>关键步骤确认</b><span>进敏感网站、登录、付款、发消息前先问你。</span></li><li class="t-sunshine"><b>注入检测</b><span>并行检查页面里针对智能体的恶意内容。</span></li><li class="t-bubblegum"><b>工作日志</b><span>逐步记录动作，你随时可以暂停或接手。</span></li></ol><p class="jrf-c">Chrome 安全团队公开的智能体防护设计</p></div>
<!-- /figure -->

Chrome 团队也说得坦白：这仍是个开放难题，注入检测拦不住所有恶意影响。文中还提到，网站来源限制最初上线的是简化版。

你自己用的时候，记住几件事：

- 给智能体单开一个浏览器配置，别用存着网银的那个。Playwright MCP 有 `--isolated` 模式，登录信息不落盘
- 别把它的域名白名单当保险箱。Playwright MCP 文档写明，来源限制不构成安全边界，整个服务也不是
- 密码别打进对话框。Claude in Chrome 支持经 1Password 填登录信息，Claude 看不到密码
- 提交、付款、发消息之前，停下来让人看一眼

更系统的防法看 [智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security) 和 [AI 智能体安全风险有哪些](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)。

## 为什么有些网站根本不让智能体进？

因为网站有自己的账要算：欺诈、出错谁负责、用户关系归谁。据 CNBC 2026 年 11 月的报道，各家态度差得很远。

Walmart 和 Sephora 开了门；Amazon、eBay、United Airlines、Kohl's 限制或直接拦截；Coach 和 Gap 让看不让结账。

Amazon 在 9 月拦下了 Meta 的 Muse 智能体，还起诉过 Perplexity，指控其隐瞒 Comet 智能体的身份（这是起诉方的说法）。

即使网站欢迎，智能体也常卡在结账登录和验证码上。所以选型前先确认一件事：目标网站的条款允不允许自动操作。不允许就别硬闯，换接口、换网站，或者自己点。

有些云浏览器服务把过验证码当卖点，但技术上过得去，不等于规则上可以。

## 常见误区

**“能看截图的就是最先进的。”** 截图覆盖面广，可很多表单类任务读结构就够了，还不需要视觉能力。

**“设了域名白名单就安全了。”** 要看文档怎么定义它。上面两个开源工具里，它都只是辅助护栏，browser-use 也说这不是沙箱。

**“演示能跑通，就能无人值守。”** 版式改版、弹窗、验证码随时会来。先只读、再填表不提交、最后才放开提交，一步步来。

**“智能体下的单，出问题有人兜底。”** 不一定。CNBC 提到，Best Buy 的条款把智能体代购视同你本人操作。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Frealtime-multimodal-guide-04-browser-agents)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 还没分清浏览器和整机操作的话，回看 [AI 操作电脑](https://jracademy.ai/wiki/realtime-multimodal-guide/03-computer-use-agents)
- 自己有网站，想让智能体用得顺，看 [网站怎么给 AI 智能体用](https://jracademy.ai/wiki/agent-protocols-guide/09-agent-ready-website)
- 今天就能做的一件事：挑一个你每周重复的网页任务，写下哪一步必须由你亲手确认

## 资料来源

- Playwright MCP README：https://github.com/microsoft/playwright-mcp
- browser-use README：https://github.com/browser-use/browser-use
- Claude in Chrome 帮助页：https://support.claude.com/en/articles/12012173-getting-started-with-claude-in-chrome
- Chrome 安全团队博客：https://security.googleblog.com/2025/12/architecting-security-for-agentic.html
- Chrome WebMCP 文档：https://developer.chrome.com/docs/ai/webmcp
- CNBC 报道：https://www.cnbc.com/2026/11/27/ai-shopping-agents-retailer-blocks.html

---
title: "AI 智能体怎么付款：AP2、x402、ACP 分别解决什么"
wiki: "agent-protocols-guide"
order: 8
description: "付款拆三段看：AP2 用签名的授权书证明用户同意了什么，ACP 和 UCP 管智能体与商家怎么结账，x402 让程序按次为接口付费。退款和担责要另外问清。"
---

**快速回答**

智能体付款可以拆成三件事：谁授权、怎么结账、按次收费。AP2 主要管授权，ACP 和 UCP 管结账流程，x402 管用 HTTP 直接为接口或内容付费。它们解决的问题不同，可以组合。

- AP2 用 mandate（签名的授权书）记下用户到底同意了什么
- ACP 由 OpenAI 和 Stripe 维护，目前是 beta；UCP 覆盖从找商品到售后
- x402 借用 HTTP 的 402 状态码，带上付款内容才给资源
- 用户在场和不在场，授权方式不一样
- 协议能留证据，不等于替你决定谁赔钱

## 智能体付款难在哪？

现在的支付系统默认一件事：有个真人在可信的网站上亲手点了“购买”。智能体自己下单时，这个前提就没了。

AP2 官网把问题归成三个：用户有没有授权这一笔？商家怎么确认这单是用户的真实意思，不是模型胡编的？出了错或被欺诈，谁负责？

打个比方。你让室友帮忙带东西，说“买瓶牛奶”，他拎回来一箱。钱已经花了，接下来就是扯皮：你到底怎么说的？付款协议想做的，就是把“怎么说的”变成改不了的记录。

全章用同一个例子：你让智能体帮你买一双跑鞋，预算有上限，尺码固定。

<!-- figure:three-layers -->
<div class="jrf" role="group" aria-label="授权、结账、按次收款是三段不同的事"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">授权、结账、按次收款是三段不同的事</p><ol class="jrf-layers"><li class="t-coral"><b>授权</b><span>用户同意买什么、花多少</span><em>AP2</em></li><li class="t-sky"><b>结账</b><span>智能体和商家怎么下单、管订单</span><em>ACP、UCP</em></li><li class="t-mint"><b>按次收款</b><span>程序为接口或内容直接付费</span><em>x402</em></li></ol><p class="jrf-c">从上往下看各管哪一段；不是每次购买都要三层都用。</p></div>
<!-- /figure -->

各协议在整张版图里的位置，见 [智能体协议地图](https://jracademy.ai/wiki/agent-protocols-guide/01-agent-protocols-map)。

## AP2 的授权书是什么？

AP2（Agent Payments Protocol）是一个开放协议，可以作为 A2A 和 UCP 的扩展使用。2026 年 4 月，Google 把它捐给了 FIDO Alliance（做身份认证开放标准的行业组织），同时发布 v0.2。这不代表它已经是定稿标准，官网说标准化工作会在 FIDO 的工作组里继续。

核心是两种 mandate，都是带加密签名、改了能看出来的数字凭证：

- **Checkout Mandate**：买什么，给商家看
- **Payment Mandate**：用哪种支付方式付多少，给支付链条上的各方看

每种又分两个状态。open 是“给条件”：跑鞋这个尺码，总价不超过上限。closed 是“定这一单”：就这双、这个金额。

这个设计的重点是，商家和支付方核对签名过的内容，而不是去猜聊天记录里模型说了什么。

## 有人在场和无人在场，流程差在哪？

AP2 把流程分成两类。切换着看：

<!-- figure:presence -->
<div class="jrf" role="group" aria-label="人走开了，就得提前把条件签好"><p class="jrf-t">人走开了，就得提前把条件签好 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-apg08-presence" id="jrf-apg08-presence-1" checked><label for="jrf-apg08-presence-1">有人在场</label><input type="radio" name="jrf-apg08-presence" id="jrf-apg08-presence-2"><label for="jrf-apg08-presence-2">无人在场</label><input type="radio" name="jrf-apg08-presence" id="jrf-apg08-presence-3"><label for="jrf-apg08-presence-3">拉你回来</label><div class="t-coral"><b>你当场确认这一单</b><span>订单定好后才签字。</span><ul><li>智能体拼好购物车</li><li>可信界面展示内容</li><li>你认证并签 closed 授权</li><li>商家核对后收款</li></ul></div><div class="t-sky"><b>你先给条件，智能体去办</b><span>先签 open 授权，再离开。</span><ul><li>你签下预算等限制</li><li>智能体自己找货</li><li>智能体签 closed 授权</li><li>商家检查有没有超出条件</li></ul></div><div class="t-mint"><b>条件判断不了时</b><span>商家或凭证提供方可以返回错误。</span><ul><li>返回 unresolved_constraint</li><li>你亲自批准 closed 授权</li><li>流程变成有人在场</li></ul></div></div><p class="jrf-c">点开切换两种 AP2 流程。</p></div>
<!-- /figure -->

有人在场时，智能体拼好购物车，一个可信界面（Trusted Surface）把要授权的内容展示给你，你用指纹之类的方式确认并签名。

无人在场时，你先签一份 open 授权，然后走开。智能体之后自己选货、用自己的密钥签 closed 授权。商家要检查最终订单有没有超出你定的条件。

无人在场还能中途退回有人在场：商家或凭证提供方发现条件判断不了，可以返回 `unresolved_constraint` 错误，把你拉回来亲自确认。跑鞋断货、只剩另一个配色？这时候问一句，比自作主张强。

## ACP 和 UCP 管的结账是什么？

授权解决“能不能买”，结账解决“怎么跟商家把单下了”：商品信息、购物车、运费、订单状态。

**ACP**（Agentic Commerce Protocol）由 OpenAI 和 Stripe 维护，连接买家、买家的智能体和商家，让商家沿用现有的电商系统。它按日期发版本，我们看到的最新稳定版是 `2026-04-17`，整体仍标着 beta。

**UCP**（Universal Commerce Protocol）覆盖面更长：商品目录、购物车、账号关联、结账、订单管理。官网强调商家仍是记录在案的卖方，客户关系在商家手里。它内置支持 AP2、A2A 和 MCP。

两者都在做“智能体和商家怎么说话”。选哪个，主要看你想进的购物入口支持什么。比如 AP2 的常见问题里写到，想让用户在 Google 的 AI Mode 和 Gemini 里直接结账，用 UCP。想接 ChatGPT，去看 OpenAI 的 commerce 文档，里面有商品数据源（product feed）等接入指南。

智能体和智能体之间怎么协作，是另一件事，见 [A2A 协议](https://jracademy.ai/wiki/agent-protocols-guide/04-a2a-protocol)。

## x402 适合什么场景？

想象智能体要调一个收费的数据接口，查跑鞋的历史价格。传统做法是注册账号、拿 API key、充值。x402 省掉这套：直接在 HTTP 请求里付。

<!-- figure:x402-flow -->
<div class="jrf" role="group" aria-label="x402：先收到 402，带上付款再拿资源"><p class="jrf-t">x402：先收到 402，带上付款再拿资源</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">智能体</i><u aria-label="发给">→</u><i class="t-sky">服务器</i></span><span>请求资源</span></li><li><span class="jrf-who"><i class="t-sky">服务器</i><u aria-label="发给">→</u><i class="t-coral">智能体</i></span><span>返回 402 Payment Required 和付款要求</span></li><li><span class="jrf-who"><i class="t-coral">智能体</i><u aria-label="发给">→</u><i class="t-sky">服务器</i></span><span>带上签好的付款内容，再请求一次</span></li><li><span class="jrf-who"><i class="t-sky">服务器</i><u aria-label="发给">→</u><i class="t-mint">结算服务</i></span><span>验证并结算</span></li><li><span class="jrf-who"><i class="t-mint">结算服务</i><u aria-label="发给">→</u><i class="t-sky">服务器</i></span><span>返回结果</span></li><li><span class="jrf-who"><i class="t-sky">服务器</i><u aria-label="发给">→</u><i class="t-coral">智能体</i></span><span>200 OK，附资源和结算回执</span></li></ol><p class="jrf-c">从上往下看一次典型请求。</p></div>
<!-- /figure -->

图里的 facilitator 是帮服务器验证和结算的中间服务，服务器也可以自己做。协议头里，服务器用 `PAYMENT-REQUIRED` 说明要怎么付，客户端用 `PAYMENT-SIGNATURE` 带上付款内容。

付款方式（scheme）可以扩展：`exact` 是付固定金额，`upto` 是授权一个上限、按实际用量结算。文档把它定位在按次收费的接口、付费内容和小额交易上。

它目前偏向加密原生的支付方式，项目自述说目标是也支持法币网络。用之前要想清楚你的用户和财务团队能不能接受，相关法规也要自己查。这里只讲技术，不涉及任何投资建议。

## ChatGPT Wallet 这类产品和协议什么关系？

协议是公共接口，钱包是具体产品。OpenAI 在 2026 年 11 月发布的 ChatGPT Wallet 是一个现成例子：

- 用户绑一次卡，每笔购买前看到商品、总价和卡，再用 Face ID 或指纹确认
- 支付网络发一个替代卡号的支付令牌，商家和智能体拿不到真卡号
- 起步范围是美国 18 岁及以上、持合资格美国卡的 ChatGPT Pro 订阅用户

按限额、品类、时间段预先授权、完全交给智能体买，公告里写的是以后的预期，不是现在的功能。

商家那头也没铺平。据 CNBC 2026 年 11 月报道，Walmart、Sephora 等向智能体开放了网站，Amazon、eBay 等则限制或直接屏蔽。网站怎么接待智能体，见 [网站怎么给智能体用](https://jracademy.ai/wiki/agent-protocols-guide/09-agent-ready-website)。

## 买错了能退吗？谁担责？

这是最该先问、也最容易被跳过的问题。

AP2 规定争议时可以把授权书和回执拼在一起当证据，但具体怎么用于裁决、要保存多久，规范明说不在范围内。也就是说，它帮你留底，不替你判赔。

x402 和 ACP，我们查到的这几页资料里没有讲退款和争议流程。上线前得去问支付服务商和商家条款。

各家条款差别很大。CNBC 报道里，Stripe 的 Link 钱包对部分智能体购买提供保护和退款保证；Best Buy 的条款则把智能体下的单视同你自己下的。

智能体还会买错。同一篇报道提到一项 Visa 研究：22 个模型做购物任务，约 43% 的测试运行失败，其中过半是买了不符合需求的东西。这是特定测试条件下的结果，别当成所有产品的失败率，但足够说明要留确认环节。

## 什么时候用，什么时候先别用？

适合试：金额小、商品标准、条件能写成明确规则、能退货。跑鞋型号和尺码都定了，属于这一类。

先别放手：大额、不可退、条件说不清（“买个好看的”）、涉及订阅续费。让智能体比价和填单，最后一步自己点。

开发阶段只用沙盒。AP2 的示例代码模拟了支付服务商，可以不动真钱地跑；x402 有测试网，公共 facilitator 适合开发，但项目说明提醒别把它默认当生产方案。授权身份怎么做，见 [智能体登录和授权](https://jracademy.ai/wiki/agent-protocols-guide/07-agent-identity-authorization)。

接入前过一遍：

<!-- figure:pay-checklist -->
<div class="jrf" role="group" aria-label="这七项没答上来，先别让它自动付款"><p class="jrf-t">这七项没答上来，先别让它自动付款 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-apg08-pay-checklist-1"><label for="jrf-apg08-pay-checklist-1">有金额上限和品类限制</label></div><div><input type="checkbox" id="jrf-apg08-pay-checklist-2"><label for="jrf-apg08-pay-checklist-2">知道哪些情况必须回来问人</label></div><div><input type="checkbox" id="jrf-apg08-pay-checklist-3"><label for="jrf-apg08-pay-checklist-3">用户看得到每笔授权记录</label></div><div><input type="checkbox" id="jrf-apg08-pay-checklist-4"><label for="jrf-apg08-pay-checklist-4">智能体和商家拿不到真实卡号</label></div><div><input type="checkbox" id="jrf-apg08-pay-checklist-5"><label for="jrf-apg08-pay-checklist-5">退款和争议找谁写清楚了</label></div><div><input type="checkbox" id="jrf-apg08-pay-checklist-6"><label for="jrf-apg08-pay-checklist-6">开发和测试只用沙盒</label></div><div><input type="checkbox" id="jrf-apg08-pay-checklist-7"><label for="jrf-apg08-pay-checklist-7">授权能随时撤销</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">接入或开通前逐项勾。</p></div>
<!-- /figure -->

## 常见误区

**“接了 AP2 就能收款了。”** AP2 管授权和签名，扣款仍要走支付网络和支付处理方。

**“有签名就不会买错。”** 签名证明授权了什么。条件写得含糊，照样买到不想要的。

**“ACP、UCP、x402 只能选一个。”** 它们管的环节不同，x402 和 AP2 也有组合使用的示例。

**“协议发布了，商家就都支持了。”** 协议和商家开不开门是两回事。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-08-agent-payments)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [智能体怎么登录和授权](https://jracademy.ai/wiki/agent-protocols-guide/07-agent-identity-authorization)
- [网站怎么给智能体用](https://jracademy.ai/wiki/agent-protocols-guide/09-agent-ready-website)
- [智能体安全风险地图](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)

现在就能做的一步：把“帮我买”改写成三条硬条件（买什么、最多花多少、什么情况必须先问我），写不出来就先别自动付款。

## 资料来源

- AP2 官网：https://ap2-protocol.org/
- AP2 流程示例：https://github.com/google-agentic-commerce/AP2/blob/main/docs/ap2/flows.md
- AP2 规范文档：https://github.com/google-agentic-commerce/AP2/blob/main/docs/ap2/specification.md
- AP2 常见问题：https://github.com/google-agentic-commerce/AP2/blob/main/docs/faq.md
- FIDO Alliance 公告：https://fidoalliance.org/google-donates-agent-payments-protocol-to-fido-alliance/
- x402 介绍：https://docs.x402.org/introduction
- x402 项目说明：https://github.com/x402-foundation/x402
- ACP 项目说明：https://github.com/agentic-commerce-protocol/agentic-commerce-protocol
- UCP 官网：https://ucp.dev/
- OpenAI Agentic Commerce 文档：https://developers.openai.com/commerce/
- ChatGPT Wallet 公告：https://openai.com/index/introducing-chatgpt-wallet/
- CNBC 关于购物智能体的报道：https://www.cnbc.com/2026/11/27/ai-shopping-agents-retailer-blocks.html

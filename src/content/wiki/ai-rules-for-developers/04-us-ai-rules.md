---
title: "美国的 AI 规则怎么看：联邦、各州和现在有效的几条"
wiki: "ai-rules-for-developers"
order: 4
description: "美国没有一部统一的联邦 AI 法，要分层看：总统行政命令、国会里的草案、加州和科罗拉多等州法，以及自愿采用的 NIST 框架。本文讲清各层现在算不算数，小团队该从哪里查起。"
---

**快速回答**

美国目前没有一部管所有 AI 的联邦法律。联邦层面有行政命令和还在讨论的草案，真正给公司定义务的，很多是各州自己的法。所以别问“美国让不让”，要问“我的用户在哪个州，我的产品做什么”。

- 2025 年 12 月的行政命令想压制部分州法，但它本身不是国会立法
- 联邦优先权（让联邦法盖过州法）在我们看到的资料里还只是讨论稿
- 加州有前沿模型透明法 SB 53，还有管生成内容来源信息的法
- 科罗拉多原来的 AI 法已被 SB26-189 废止并重新制定
- 小团队可以先拿 NIST 的自愿框架当整理工具

本文是学习笔记，不是法律意见。真要上线收钱，请找熟悉当地法律的律师看一眼。

## 美国有没有一部统一的 AI 法？

没有。行政命令自己就写着，要和国会一起建立一个全国标准，并说“在这样的标准出现之前”先对一些州法采取行动。换句话说，全国标准还没有。

打个比方，这像租房。没有一本全国通用的租房手册，你搬到哪个州，就得看哪个州的规矩。

另外，通用的法律照样管 AI 产品。后面要讲的联邦草案也专门写了，不去动那些普遍适用的州法。所以“没有 AI 法”绝不等于“随便做”。

<!-- figure:four-layers -->
<div class="jrf" role="group" aria-label="美国的 AI 规则要分四层看，分量各不相同"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">美国的 AI 规则要分四层看，分量各不相同</p><ol class="jrf-layers"><li class="t-coral"><b>总统行政命令</b><span>给联邦政府的工作指令：起诉、评估、拨款条件、推动立法</span><em>指令</em></li><li class="t-sky"><b>国会法案</b><span>Great American AI Act 讨论稿，想在三年内限制州管模型开发</span><em>草案</em></li><li class="t-mint"><b>州法</b><span>加州、科罗拉多等各定各的义务，做产品主要在这层对号</span><em>法律</em></li><li class="t-sunshine"><b>NIST 框架</b><span>帮你梳理风险的方法，用不用自己决定</span><em>自愿</em></li></ol><p class="jrf-c">从上往下看：先分清是指令、草案、法律还是自愿框架。</p></div>
<!-- /figure -->

## 联邦的行政命令是什么，能废掉州法吗？

行政命令是总统给联邦政府下的工作指令。这里说的是 2025 年 12 月 11 日的第 14365 号命令，主张用“负担最小”的全国框架管 AI。

它安排的动作主要有这些：

- 司法部在 30 天内成立 AI 诉讼工作组，去法院挑战它认为不合政策的州法
- 商务部在 90 天内评估现有州法，点出“负担过重”的那些
- 把部分联邦拨款和州的 AI 立法挂钩
- 让 FCC、FTC 这类联邦机构启动相应程序或发政策声明
- 起草一份立法建议，交给立法环节去推

看明白了吗？它走的是起诉、卡钱、机构程序和推动立法这几条路。命令原文里没有哪一条写着某部州法从今天起作废。州法要停下来，得看法院怎么判，或者国会怎么立法。

命令也给自己划了线：立法建议不应主张盖过儿童安全、州政府自己采购和使用 AI 等方面原本合法的州法。

后续呢？据 Broadband Breakfast 2026 年 6 月报道，政府推动优先权这件事在法院卡住了。所以看到州法还挂着，就当它有效，别赌它会被推翻。

### 国会会不会用一部法盖掉各州的法？

有人在推，但还没成。2026 年 6 月 4 日，众议员 Obernolte（共和党）和 Trahan（民主党）放出一份讨论稿，叫 Great American AI Act。

讨论稿的意思是：三年内，州不能专门管 AI 模型的“开发”；模型部署之后的使用，州照样能管。普遍适用的州法也不受影响。

它还想给训练超大模型的公司加披露、审计和事故上报义务。

争议很大。据 Route Fifty 报道，来自 42 个州的 200 多名两党州议员联名反对任何联邦优先权。

截至 2026 年 7 月 7 日的报道，这份稿子还没有正式提出，作者认为按原样在当年通过的可能性不大。之后有没有新进展，我们手上的资料没写，用之前请自己查一下。

<!-- figure:status-timeline -->
<div class="jrf" role="group" aria-label="生效、签署和草案是三回事，按日期分开记"><p class="jrf-t">生效、签署和草案是三回事，按日期分开记</p><ol class="jrf-time"><li><b>2025-12-11</b><span>总统签署第 14365 号行政命令</span></li><li><b>2026-06-04</b><span>联邦优先权讨论稿公开（未正式提出）</span></li><li><b>2026-09-30</b><span>加州 SB 1000 签署即生效</span></li><li><b>2026-12-09</b><span>NIST 发布框架 2.0 草案</span></li><li><b>2027-01-01</b><span>科罗拉多 SB26-189 的开发者文档义务开始；加州 AB 2713 生效</span></li><li><b>2027-07-01</b><span>加州 SB 1119 多数实质要求生效</span></li></ol><p class="jrf-c">日期来自法案页面、政府公告和媒体报道；标“讨论稿”“草案”的还没有约束力。</p></div>
<!-- /figure -->

## 加州现在有哪些和开发者有关的规则？

先说 SB 53，州长在 2025 年 9 月 29 日签署。它管的是“前沿模型”开发者，也就是做最强那一档模型的公司。

按州长办公室的介绍，大型前沿开发者要公开安全框架；法律还设了重大安全事件的上报渠道、吹哨人保护和违规民事罚款。调 API 做应用的小团队，一般不是它瞄准的对象。

和小团队更相关的是加州 AI Transparency Act，最早来自 SB 942，2026 年 8 月 2 日开始适用。它要求生成式 AI 系统给内容带上来源信息。

变化在 2026 年 9 月 30 日：SB 1000 签署后立即生效。据 Latham & Watkins 律所解读，主要改了这几处：

- 删掉了“月访问或用户超过 100 万”这个门槛
- 图片、视频、音频要带机器可读的隐藏标识，经它生成或改动过的都算（裁剪、调色这类小改除外）
- 不再要求给用户提供“可见标识”的选项
- 仍要免费提供验证工具，可以指向合规的第三方工具
- 主要用作残障辅助技术的系统，延后到 2029 年 1 月 1 日适用

违反的话，每次违规民事罚款 5000 美元，持续一天算一次。网上很多旧文章还写着“100 万用户以下不用管”，这一条已经过时了。

另外，AB 2713 在 2027 年 1 月 1 日生效，要求月独立用户超过 200 万的大型平台让人能查看来源信息，也不得故意剥掉它。

标识技术细节看 [AI 内容标识那一章](https://jracademy.ai/wiki/ai-rules-for-developers/06-ai-content-labels)。

做陪伴聊天机器人的也留意一下：面向儿童安全的 SB 1119，多数实质要求在 2027 年 7 月 1 日生效。

## 科罗拉多的 AI 法怎么变了？

这是最容易看错的一处。2024 年的 SB24-205 要求“高风险 AI 系统”的开发者和部署者防范算法歧视，原定从 2026 年 2 月 1 日起。

可是 SB26-189 已经在 2026 年 5 月 14 日由州长签署，把那些条款废止后重新制定。旧法案页面还能打开，别照着它做合规清单。

新法盯的是“自动决策技术”：处理个人数据、输出分数或推荐等结果，用来影响重要决定的技术。重要决定包括教育、就业、住房、贷款、保险、医疗和政府基本服务。

主要义务是这样：

- 从 2027 年 1 月 1 日起，开发者要给部署者提供技术文档，说明用途、训练数据类别、已知限制和人工复核方法
- 开发者和部署者保存合规记录至少 3 年
- 部署者要在用户接触时给出清楚的告知
- 结果对用户不利时，30 天内用大白话说明这项技术起了什么作用
- 用户可以要求更正错误数据，也可以要求人工复核

执法归州检察长。2030 年 1 月 1 日前起诉，如果违规还能补救，要先通知并给 60 天整改期。

## 一个小团队的产品，该怎么对号入座？

假设你要做一个小工具：帮招聘方给简历打分排序，顺手还能生成招聘海报。一个产品，碰到两类规则。

打分功能：如果科罗拉多的雇主用它来实质影响录用决定，就要按 SB26-189 看。你是开发者，得准备给客户的文档；客户是部署者，要做告知和复核。

海报功能：如果你自己产出的生成系统在加州公开可用，就要看 AI Transparency Act。只是调用别家模型 API 算不算“产出系统”，我们查到的资料里没说清，这种问题值得问律师。

<!-- figure:which-rule -->
<div class="jrf" role="group" aria-label="先看产品做什么，再决定查哪部法"><p class="jrf-t">先看产品做什么，再决定查哪部法 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-arfd04-which-rule" id="jrf-arfd04-which-rule-1" checked><label for="jrf-arfd04-which-rule-1">打分筛人</label><input type="radio" name="jrf-arfd04-which-rule" id="jrf-arfd04-which-rule-2"><label for="jrf-arfd04-which-rule-2">生成媒体</label><input type="radio" name="jrf-arfd04-which-rule" id="jrf-arfd04-which-rule-3"><label for="jrf-arfd04-which-rule-3">陪伴聊天</label><input type="radio" name="jrf-arfd04-which-rule" id="jrf-arfd04-which-rule-4"><label for="jrf-arfd04-which-rule-4">训大模型</label><div class="t-coral"><b>影响重要决定</b><span>招聘、住房、贷款、保险这类场景</span><ul><li>看科罗拉多 SB26-189</li><li>开发者给文档，部署者做告知</li><li>不利结果要能解释和复核</li></ul></div><div class="t-sky"><b>生成图片音视频</b><span>系统在加州公开可用</span><ul><li>看加州 AI Transparency Act</li><li>隐藏来源标识</li><li>提供验证工具</li></ul><em>100 万用户门槛已由 SB 1000 删除。</em></div><div class="t-mint"><b>陪伴聊天机器人</b><span>能持续建立关系的聊天产品</span><ul><li>看加州 SB 1119</li><li>多数实质要求 2027-07-01 生效</li></ul></div><div class="t-sunshine"><b>训练前沿模型</b><span>最强那一档模型的开发者</span><ul><li>看加州 SB 53</li><li>公开安全框架、上报重大事件</li></ul></div></div><p class="jrf-c">点开和你产品最像的一类。只是起点，不代表其他法律不适用。</p></div>
<!-- /figure -->

什么时候要认真查这些？有美国用户、做招聘信贷这类影响人生的决定、或者对外提供生成图片音视频时。只在本地跑个练手项目，先记住原则就好。

## 小团队从哪里开始，NIST 框架有用吗？

好用，但先弄清身份：NIST 的 AI 风险管理框架是自愿采用的，不是法律。照做了也不代表自动合规。

1.0 版在 2023 年初发布。2026 年 12 月 9 日，NIST 又发布了 2.0 草案，征求意见到 2027 年 2 月 8 日。草案还不是定稿。

顺带一提，NIST 页面现在把它叫作 Super Intelligence Risk Management Framework。搜资料时两个名字都试试。页面里还提到一份针对生成式模型风险的配套说明。

动手的话，下面是我们建议的小清单，不是 NIST 原文：

<!-- figure:start-checklist -->
<div class="jrf" role="group" aria-label="上线前先把这六件事写下来"><p class="jrf-t">上线前先把这六件事写下来 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-arfd04-start-checklist-1"><label for="jrf-arfd04-start-checklist-1">用户主要在哪些国家和州</label></div><div><input type="checkbox" id="jrf-arfd04-start-checklist-2"><label for="jrf-arfd04-start-checklist-2">输出会不会影响招聘、贷款、住房等决定</label></div><div><input type="checkbox" id="jrf-arfd04-start-checklist-3"><label for="jrf-arfd04-start-checklist-3">会不会生成或改动图片、音频、视频</label></div><div><input type="checkbox" id="jrf-arfd04-start-checklist-4"><label for="jrf-arfd04-start-checklist-4">训练或调用了哪些模型和数据</label></div><div><input type="checkbox" id="jrf-arfd04-start-checklist-5"><label for="jrf-arfd04-start-checklist-5">出错时谁能人工复核、怎么联系</label></div><div><input type="checkbox" id="jrf-arfd04-start-checklist-6"><label for="jrf-arfd04-start-checklist-6">记录存在哪里、保留多久</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">本文建议的起步清单，不是法律要求原文。</p></div>
<!-- /figure -->

如果你也做欧洲市场，可以对照 [欧盟 AI 法案那一章](https://jracademy.ai/wiki/ai-rules-for-developers/01-eu-ai-act) 一起看。

## 常见误区

**“总统下了行政命令，州法就没用了。”** 命令安排的是起诉、拨款条件和推动立法，不是一键删除。

**“联邦优先权已经通过了。”** 资料里看到的是讨论稿。更早的十年暂停州法方案，在参议院以 99 比 1 被拿掉。

**“公司不在加州，就和我无关。”** 要看你的系统在加州能不能公开访问、用户在哪，而不只看注册地。

**“科罗拉多法 2026 年 2 月就生效了，照旧版做。”** 旧条款已经被废止重定，以 SB26-189 为准。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-rules-for-developers-04-us-ai-rules)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 继续看版权这一关：[训练数据和版权](https://jracademy.ai/wiki/ai-rules-for-developers/05-copyright-and-training-data)
- 对比另一个市场：[澳洲的 AI 规则](https://jracademy.ai/wiki/ai-rules-for-developers/03-australia-ai-rules)

今天就能做的一件事：打开你的产品，写下“用户在哪个州、输出会影响什么决定、会不会生成图片音视频”。这三行写完，该查哪部法基本就清楚了。

## 资料来源

- 白宫行政命令 14365：https://www.whitehouse.gov/presidential-actions/2025/12/eliminating-state-law-obstruction-of-national-artificial-intelligence-policy/
- Global Policy Watch 关于联邦优先权讨论稿：https://www.globalpolicywatch.com/2026/07/backlash-to-bipartisan-ai-omnibus-illustrates-preemption-impasse/
- Broadband Breakfast 报道：https://www.broadbandbreakfast.com/ai-preemption-battle-lands-in-congress-with-substantive-discussion-draft/
- Route Fifty 报道：https://www.route-fifty.com/artificial-intelligence/2026/06/worries-mount-about-another-state-ai-law-preemption/414244/
- 加州州长办公室 SB 53 公告：https://www.gov.ca.gov/2025/09/29/governor-newsom-signs-sb-53-advancing-californias-world-leading-artificial-intelligence-industry/
- Latham & Watkins 加州 AI 法律解读：https://www.lw.com/admin/upload/SiteAttachments/Newest-Slate-of-AI-Laws-Keeps-California-at-the-Forefront-of-US-Regulation.pdf
- 加州众议院委员会 SB 1000 分析：https://apcp.assembly.ca.gov/media/1177
- 科罗拉多 SB24-205：https://leg.colorado.gov/bills/sb24-205
- 科罗拉多 SB26-189：https://leg.colorado.gov/bills/sb26-189
- NIST AI 风险管理框架：https://www.nist.gov/itl/ai-risk-management-framework

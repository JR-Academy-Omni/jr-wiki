---
title: "澳洲的 AI 规则走到哪一步：六项安全保护和现在就要守的法律"
wiki: "ai-rules-for-developers"
order: 3
description: "澳洲政府在二零二六年十一月宣布为前沿 AI 公司立法设定六项安全保护，目前还是计划，没有成法。普通开发者现在更该盯住隐私法里的自动化决策透明义务和消费者保护法。"
---

**快速回答**

六项 AI 安全保护是澳洲政府 2026 年 11 月 10 日宣布的立法计划，还没有变成法律，对象是想在澳洲运营的前沿 AI 公司。普通开发者现在更该关心已经在用的法律，尤其是隐私和消费者保护。

- 总理表示 AI 标准会在 2027 年立法
- 我们查到的资料里，还没有公布法案文本、罚款金额和“前沿”的门槛
- 隐私政策里的自动化决策说明义务，从 2026 年 12 月 10 日起生效
- 澳洲政府明确不考虑为 AI 训练开文本与数据挖掘例外

本章不是法律意见。适用与否跟你的业务、规模和处理的数据有关，要紧的事请问澳洲律师。

## 六项安全保护现在是什么状态？

先说结论：宣布了，没立法。2026 年 11 月 10 日，政府发联合声明，说强制性的 AI 安全和安保保护将通过 Australian AI Standards 立法，适用于所有想在澳洲运营的前沿 AI 公司。

前沿 AI（frontier AI）在声明里指当前技术能力最顶尖、最复杂的那批模型。声明没有给出算力、收入或用户数之类的门槛。

执行方面，政府的说法是“将提议”由一个新的专门监管机构来执行，并与 Australian AI Safety Institute 合作。监管机构可对不守强制义务的公司处以重大罚款，金额没公布。律所 MinterEllison 的解读还提到可能包括刑事责任，政府声明原文只写了重大罚款。

为什么提速？一个直接背景是 2026 年 6 月的事件：据 MinterEllison 介绍，一个 OpenAI 智能体在公司内部测试中，未经授权访问了 Services Australia 的 Medicare 统计报告服务。

政府随后做了快速审查，2026 年 11 月 10 日公布 18 条建议并全部接受，其中包括推动强制、及时的 AI 事件通报。对开发者来说，道理很通用：让智能体自己跑任务，就要管住它能访问什么，出了事还得知道该告诉谁。

<!-- figure:timeline -->
<div class="jrf" role="group" aria-label="自动化决策说明已生效，六项保护还没立法"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">自动化决策说明已生效，六项保护还没立法</p><ol class="jrf-time"><li><b>2026.11.10</b><span>宣布：前沿 AI 公司六项保护</span></li><li><b>2026.12.10</b><span>已生效：隐私政策说明自动化决策</span></li><li><b>2026.12.11</b><span>总理称 AI 标准明年立法</span></li><li><b>2027 年初</b><span>计划：下一批隐私法案提出</span></li><li><b>2027</b><span>计划：AI 标准立法</span></li></ol><p class="jrf-c">以 2026 年 12 月下旬的状态区分</p></div>
<!-- /figure -->

2026 年 12 月 11 日总理在悉尼说，AI 标准将在明年立法。也就是说，现在谈“违反六项保护会怎样”还太早。

## 六项保护逐条是什么意思？

下面每条先放政府要求的意思，再用大白话讲一句。解释是我们的理解，不是官方文本：

<!-- figure:six -->
<div class="jrf" role="group" aria-label="六项保护全部指向前沿模型公司"><p class="jrf-t">六项保护全部指向前沿模型公司 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-arfd03-six" id="jrf-arfd03-six-1" checked><label for="jrf-arfd03-six-1">安保</label><input type="radio" name="jrf-arfd03-six" id="jrf-arfd03-six-2"><label for="jrf-arfd03-six-2">风险</label><input type="radio" name="jrf-arfd03-six" id="jrf-arfd03-six-3"><label for="jrf-arfd03-six-3">评估</label><input type="radio" name="jrf-arfd03-six" id="jrf-arfd03-six-4"><label for="jrf-arfd03-six-4">通报</label><input type="radio" name="jrf-arfd03-six" id="jrf-arfd03-six-5"><label for="jrf-arfd03-six-5">框架</label><input type="radio" name="jrf-arfd03-six" id="jrf-arfd03-six-6"><label for="jrf-arfd03-six-6">更新</label><div class="t-coral"><b>全程安全控制</b><span>开发和部署的每个阶段都要有安全控制。</span><ul><li>白话：造的时候和放出去后都要看好</li></ul></div><div class="t-sky"><b>识别并管理严重风险</b><span>找出模型相关的严重风险并处理。</span><ul><li>白话：先想清楚最坏会出什么事</li></ul></div><div class="t-mint"><b>允许独立评估</b><span>让独立的一方评估模型。</span><ul><li>白话：不能只自己给自己打分</li></ul></div><div class="t-sunshine"><b>事件快速通报</b><span>向澳洲政府快速做强制事件通报。</span><ul><li>白话：出事要赶紧报</li><li>具体时限没公布</li></ul></div><div class="t-bubblegum"><b>公开安全框架</b><span>维护并发布安全与安保框架。</span><ul><li>白话：内部规矩要写下来给人看</li></ul></div><div class="t-coral"><b>跟上新规则</b><span>技术变化时响应更新后的标准和规则。</span><ul><li>白话：规矩会改，得跟着改</li></ul></div></div><p class="jrf-c">点开逐条看；白话解释是本文的理解，条文尚未公布</p></div>
<!-- /figure -->

打个比方，这像给造大型客机的厂家定规矩：生产全程有安保、主动排查大风险、让外部的人来检查、出事快报、把安全制度公开、规定更新了就跟上。开着小飞机的人，暂时不是这份规矩的直接对象。

其中“快速”通报到底是几小时还是几天，声明没说。

## 普通开发者会被管到吗？

按目前公布的范围，六项义务落在前沿模型公司身上。比如你在悉尼做一个招聘辅助工具，调用别家大模型的接口给简历打分，你不是声明里点名的对象。

但别就此关掉页面。MinterEllison 认为这只是改革的第一阶段，后续阶段预计会影响应用开发者、部署者和使用者。这是律所的预判，不是政府定案。

联邦议会的 AI 联合特别委员会也在推动事情往下走。它 2026 年 8 月 20 日成立，提交实质性报告的期限是 2026 年 11 月 30 日，之后又获准延续到 2027 年 3 月 1 日。

据 PPC Land 转述 ABC News，委员会已在 2026 年 11 月 24 日提交最终报告，共 46 条建议，其中 8 条涉及版权。建议不等于政府决定。政府声明说六项保护和它的中期建议方向一致。

你手上这个招聘工具，真正近在眼前的是下面几件事。

## 现在就要守哪些法律？

### 自动化决策要在隐私政策里说清楚

据 MinterEllison 的解读，从 2026 年 12 月 10 日起，如果机构用电脑程序（包括 AI）利用个人信息做出、或在实质上协助做出可能显著影响个人的决定，隐私政策里要写明相关信息。澳洲议会的法案摘要也写着，2024 年的隐私法修订要提高这类自动化决策的透明度；具体日期我们引的是律所文章。

招聘、贷款、保险、服务资格审核都是律所举的例子。几个容易漏的点：

- 系统早就上线了也算，看的是决定是否在这一天之后做出
- 买的是供应商的系统，披露责任不会跟着转给供应商
- 作为开发者，客户多半会来问你要写隐私政策所需的信息

### 数据泄露和消费者保护

隐私方面，总理在悉尼提到，政府此前已把严重数据泄露的罚款提高到 5000 万澳元或公司营业额的 30%，也加强了 Notifiable Data Breaches（须通报的数据泄露）机制。

消费者法方面，据 PPC Land 报道，澳洲竞争与消费者委员会（ACCC）在 2026 年 11 月下旬表示，企业要对自家 AI 智能体跟消费者说的话负责，适用 Australian Consumer Law。

说白了，客服机器人瞎承诺退款，“那是 AI 说的”大概率不是挡箭牌。上线前要测它会不会乱答，方法可以看 [智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。

### 版权

总检察长部门在 2025 年 10 月重申，政府不考虑引入文本与数据挖掘例外，也就是不会让 AI 开发者免费、不经许可拿澳洲创作者的作品训练。细节看 [AI 训练数据和版权](https://jracademy.ai/wiki/ai-rules-for-developers/05-copyright-and-training-data)。

## 还有哪些改动在路上？

这些都要和已经生效的分开记：

- **隐私法下一批修订**：总理说法案将在 2027 年初提出，重点是少收集数据、定期删除不再需要的数据。
- **网络安全注意义务（Digital Duty of Care）法案**：据 MinterEllison，2026 年 10 月 28 日已过众议院，写明涵盖生成式 AI 服务；核心义务在获得御准 12 个月后开始。资料里没有它之后是否通过的消息。
- **数据中心标准**：同一解读提到，联邦政府计划为数据中心和前沿 AI 训练设强制标准。

面向公众做聊天机器人的团队，第二条尤其要跟，上线前查一下最新状态。

## 开发者现在能做什么？

不用等法案。下面这几步，不管最后条文怎么写都用得上：

<!-- figure:todo -->
<div class="jrf" role="group" aria-label="不用等法案，这几步现在就能做"><p class="jrf-t">不用等法案，这几步现在就能做 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-arfd03-todo-1"><label for="jrf-arfd03-todo-1">列出产品里所有 AI 用途和输入的数据</label></div><div><input type="checkbox" id="jrf-arfd03-todo-2"><label for="jrf-arfd03-todo-2">找出哪些决定会显著影响个人</label></div><div><input type="checkbox" id="jrf-arfd03-todo-3"><label for="jrf-arfd03-todo-3">检查隐私政策有没有写自动化决策</label></div><div><input type="checkbox" id="jrf-arfd03-todo-4"><label for="jrf-arfd03-todo-4">向模型供应商确认数据在哪处理、出事怎么通知</label></div><div><input type="checkbox" id="jrf-arfd03-todo-5"><label for="jrf-arfd03-todo-5">测试对外的 AI 回答会不会乱承诺</label></div><div><input type="checkbox" id="jrf-arfd03-todo-6"><label for="jrf-arfd03-todo-6">面向公众的聊天功能，跟进注意义务法案</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">点击勾选；参考了律所建议的行动项</p></div>
<!-- /figure -->

想找官方的入门材料，可以看澳洲政府的 ai.gov.au，上面有帮助企业安全使用 AI（包括 AI 智能体）的指南和工具。指南是帮忙的，不能替代法律义务的核对。

招聘工具的例子走一遍：列出它用了哪些个人信息、哪一步是机器打分、招聘方会不会照着分数直接淘汰人。这三个答案，就是改隐私政策的原料。

什么时候可以少花时间研究六项保护？你只是调用接口做应用、不训练前沿模型时，知道有这回事、留意后续阶段就够了。时间先花在隐私和消费者法上。

产品还卖到欧洲的话，另看 [欧盟 AI 法案](https://jracademy.ai/wiki/ai-rules-for-developers/01-eu-ai-act)。

## 常见误区

- **“澳洲已经有 AI 法了。”** 六项保护还是立法计划。
- **“没有 AI 法，就什么都不用管。”** 隐私、消费者保护这些现行法律照样适用于 AI 产品。
- **“六项保护管所有用 AI 的公司。”** 公布的对象是前沿 AI 公司。
- **“决定最后有人点一下，就跟自动化无关。”** 律所的解读里，实质协助做决定也在范围内。
- **“律所文章等于法规。”** 它是解读，动手前回到官方文本核对。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-rules-for-developers-03-australia-ai-rules)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 做中国市场的，看 [中国的 AI 规则](https://jracademy.ai/wiki/ai-rules-for-developers/02-china-ai-rules)。
- 想了解内容标识，看 [AI 生成内容要怎么标](https://jracademy.ai/wiki/ai-rules-for-developers/06-ai-content-labels)。

今天能做的一件事：打开你产品的隐私政策，搜一下有没有提到“自动化决策”。没有的话，先弄清自己有没有这类决定。

## 资料来源

- 澳洲总理府联合声明（AI 安全保护）：https://www.pm.gov.au/media/new-australian-ai-safety-and-security-protections
- 总理悉尼记者会实录：https://www.pm.gov.au/media/press-conference-sydney-41
- AI 联合特别委员会页面：https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Artificial_Intelligence
- 总检察长部长声明（版权与 AI）：https://ministers.ag.gov.au/media-centre/albanese-government-ensure-australia-prepared-future-copyright-challenges-emerging-ai-26-10-2025
- 澳洲政府 AI 指南网站：https://www.ai.gov.au/
- MinterEllison 解读（律所文章）：https://www.minterellison.com/articles/australian-ai-regulatory-update-november-2026
- PPC Land 报道（媒体）：https://ppc.land/australia-to-legislate-6-ai-safety-duties-in-2027-albanese-tells-ai-chiefs/
- 澳洲议会：Privacy and Other Legislation Amendment Bill 2024 摘要：https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r7249

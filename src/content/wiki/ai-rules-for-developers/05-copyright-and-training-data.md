---
title: "AI 训练数据和版权：能不能拿网上内容训练，AI 作品归谁"
wiki: "ai-rules-for-developers"
order: 5
description: "网上能看到的内容不等于能随便拿来训练，要看所在地区、数据来源和使用目的；纯靠提示词生成的东西，在美国版权局看来也拿不到版权。本文分开讲这两个问题和开发者的做法。"
---

**快速回答**

“网上能看到”不等于“能拿来训练”。美国按合理使用一案一看，欧盟给了例外但权利人可以声明保留，澳洲政府明确不设文本与数据挖掘例外。至于产出归谁，美国版权局的看法是：要有人类作者决定了足够的表达内容，只写提示词不够。

- 训练用什么数据、生成物有没有版权，是两个问题，别混着答
- 数据从哪来很关键，盗版来源风险明显更高
- 和解、下级法院裁定、上诉判决、刚起诉，分量完全不同
- 开发者现在就能做：记来源、看许可、尊重退出信号

本文不是法律意见。具体项目能不能做，要按所在地区问专业律师。

## 这到底是几个问题？

两个。第一个在入口：你拿别人的作品喂模型，需不需要许可？第二个在出口：模型吐出来的文字和图片，有没有人对它拥有版权？

打个比方，做菜时“食材是不是正当买来的”和“这道菜能不能申请专属配方”，是两回事。

下面用一个例子串起来。假设你要做一个写菜谱的小模型，打算抓一批美食网站，再加几本电子书做微调（用自己的数据接着训练已有模型）。

<!-- figure:two-questions -->
<div class="jrf" role="group" aria-label="入口和出口是两道题，要分开回答"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">入口和出口是两道题，要分开回答</p><div class="jrf-cards"><div class="t-coral"><b>入口：训练数据</b><span>用别人的作品训练要不要许可</span><ul><li>看地区的版权规则</li><li>看数据来源是否合法</li><li>看用途和对原市场的影响</li></ul></div><div class="t-sky"><b>出口：生成内容</b><span>产出有没有版权</span><ul><li>美国看人类决定了多少表达</li><li>只写提示词不够</li><li>人工改写和编排另算</li></ul></div></div><p class="jrf-c">左边问能不能用别人的作品，右边问生成物受不受保护。</p></div>
<!-- /figure -->

## 在美国，拿版权内容训练算合理使用吗？

合理使用（fair use）是美国版权法里的一道例外：某些情况下不经许可使用也不算侵权，由法院权衡几个因素决定。

美国版权局在 2025 年 5 月放出第三部分报告的预发布版。它是版权主管机构的分析意见，不是法院判决。

报告的意思可以这样理解：训练过程中有些环节确实会动到权利人的专有权利，关键看能不能用合理使用解释。结论是有些用途算，有些不算。

- 偏向算：非商业研究或分析，而且输出不会复现原作片段
- 偏向不算：从盗版来源复制表达性作品，做出在市场上和原作竞争的内容，而且本来买得到许可
- 大量实际情况落在中间

报告还提醒，要看用了什么作品、从哪来、为了什么、对输出做了什么控制。权重最大的预计是“改变了多少用途”和“对原作市场的影响”这两项。

放到菜谱模型上：抓来就做一个和原网站抢读者的产品，风险比做内部研究高得多。

## 现在有哪些案子，分别走到哪一步？

看案子先问一句：走到哪个阶段了？起诉状里写的只是一方的说法。

- **Anthropic 图书案，和解**：和解官网写明，法院在 2026 年 7 月 20 日给出最终批准，11 月和 12 月已发出两轮款项
- **Raw Story 等诉 OpenAI，上诉阶段的程序裁定**：第二巡回上诉法院 2026 年 12 月 4 日撤销原判、发回重审
- **纽约时报诉 SpaceXAI，刚起诉**：据 TechCrunch 2026 年 12 月 8 日报道，指控对方用其报道训练 Grok，当时对方尚未回应

关于第一个案子，TechCrunch 的说法是：法官认定训练本身属于合理使用，15 亿美元和解是因为盗版来源。和解不是胜诉判决，别的法院也不是非得照着走。

第二个案子更容易被读错。它争的是作者、标题这类版权管理信息是不是被故意删掉了，上诉法院认为原告有资格把这个主张继续打下去。它没有说 OpenAI 侵权，也没有判训练是否合理使用。

<!-- figure:case-status -->
<div class="jrf" role="group" aria-label="三个案子分量不同，先看走到哪一步"><p class="jrf-t">三个案子分量不同，先看走到哪一步 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-arfd05-case-status" id="jrf-arfd05-case-status-1" checked><label for="jrf-arfd05-case-status-1">和解</label><input type="radio" name="jrf-arfd05-case-status" id="jrf-arfd05-case-status-2"><label for="jrf-arfd05-case-status-2">发回重审</label><input type="radio" name="jrf-arfd05-case-status" id="jrf-arfd05-case-status-3"><label for="jrf-arfd05-case-status-3">刚起诉</label><div class="t-coral"><b>Anthropic 图书案</b><span>2026-07-20 法院给出和解最终批准</span><ul><li>能说明：盗版来源代价很高（据媒体对案情的报道）</li><li>不能说明：所有训练都有了定论</li></ul></div><div class="t-sky"><b>Raw Story 等诉 OpenAI</b><span>2026-12-04 第二巡回上诉法院裁定</span><ul><li>能说明：删除版权管理信息的主张可以继续打</li><li>不能说明：被告已经侵权</li></ul></div><div class="t-mint"><b>纽约时报诉 SpaceXAI</b><span>2026-12-08 有媒体报道起诉</span><ul><li>能说明：争议还在继续</li><li>不能说明：指控属实</li></ul></div></div><p class="jrf-c">点开看每个案子能说明什么、不能说明什么。</p></div>
<!-- /figure -->

## 欧盟怎么规定，什么是退出机制？

欧盟在 2019 年的版权指令里给了文本与数据挖掘（用程序批量分析内容找规律）例外。其中适用于任何人的第 4 条有两个条件：你是合法访问到内容的，而且权利人没有明确声明保留权利。

这个“声明保留”就是常说的退出（opt-out）。对网上公开内容，指令提到的合适方式包括机器可读的手段。

AI 法案又往前接了一步：通用目的模型提供方要有遵守欧盟版权法的政策，并识别、遵守权利人的退出声明。

时间点要分清：

- 这类义务从 2025 年 8 月 2 日起适用
- 欧盟委员会的执法权从 2026 年 8 月 2 日起适用
- 2025 年 8 月 2 日之前已上市的模型，须在 2027 年 8 月 2 日前合规

还有一份自愿签署的行为准则，里面有版权章节，可作为证明合规的一种办法。据版权局报告，退出机制具体怎么落地，各方仍有争议。

整体时间表看 [欧盟 AI 法案那一章](https://jracademy.ai/wiki/ai-rules-for-developers/01-eu-ai-act)。

### 澳洲呢，能不能抓来就训？

别指望。2025 年 10 月，澳洲政府明确表示，版权法不会引入文本与数据挖掘例外。

按政府的说法，那种例外会让 AI 开发者免费、不经许可地用本地创作者的作品训练，政府不走这条路。

同时它让版权与 AI 参考小组讨论三件事：要不要为 AI 建付费集体许可、AI 生成内容怎么适用版权法、小额侵权要不要有更省钱的维权通道。这些是讨论方向，还不是新规则。

在澳洲做产品，先按“需要许可或另有合法依据”来规划，更稳妥。其他规则看 [澳洲那一章](https://jracademy.ai/wiki/ai-rules-for-developers/03-australia-ai-rules)。

## AI 生成的东西，版权归谁？

以美国版权局 2025 年 1 月 29 日发布的第二部分报告为准：生成式 AI 的产出，只有在人类作者决定了足够的表达要素时，才能受版权保护。

可能算的情况有：你自己的原作在输出里仍然看得出来；你对输出做了有创造性的编排或修改。只给提示词不算。

也别走到另一个极端。用 AI 辅助创作，或者大作品里含有一部分 AI 生成材料，并不会让整件作品失去保护资格。

所以菜谱模型直接吐出的一段文字，你很难说“这是我的版权作品”。你亲自改写、挑选、编排出来的那一册，情况就不同了。澳洲对这个问题的结论，我们查到的资料里没给。

## 开发者现在应该怎么做？

把数据当依赖库管：每一份都知道哪来的、什么条件下能用。

robots.txt 是网站告诉爬虫哪些别抓的文本文件。它是常见的退出信号，但版权局报告也记录了批评意见：它得靠爬虫自觉遵守，权利人如果不控制那个平台也用不上。

所以别只查这一个，使用条款和页面上的权利声明也要看。

<!-- figure:data-checklist -->
<div class="jrf" role="group" aria-label="一份数据进训练集之前，先过这六关"><p class="jrf-t">一份数据进训练集之前，先过这六关 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-arfd05-data-checklist-1"><label for="jrf-arfd05-data-checklist-1">记下来源网址和获取日期</label></div><div><input type="checkbox" id="jrf-arfd05-data-checklist-2"><label for="jrf-arfd05-data-checklist-2">读许可证或网站使用条款</label></div><div><input type="checkbox" id="jrf-arfd05-data-checklist-3"><label for="jrf-arfd05-data-checklist-3">检查 robots.txt 和机器可读的权利保留声明</label></div><div><input type="checkbox" id="jrf-arfd05-data-checklist-4"><label for="jrf-arfd05-data-checklist-4">确认不是盗版库或绕过付费墙拿到的</label></div><div><input type="checkbox" id="jrf-arfd05-data-checklist-5"><label for="jrf-arfd05-data-checklist-5">保留作者、标题等版权信息</label></div><div><input type="checkbox" id="jrf-arfd05-data-checklist-6"><label for="jrf-arfd05-data-checklist-6">测试输出会不会大段复现原文</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">开发习惯建议，过了也不代表一定合法。</p></div>
<!-- /figure -->

如果你只是调用现成模型做应用，入口问题主要在模型提供方。但你自己做微调、建检索库、抓数据时，责任就回到你桌上了。

模型本身的许可证另外看 [开放模型许可证那一章](https://jracademy.ai/wiki/open-models-guide/02-open-model-licenses)。

什么时候可以先不纠结？用自己写的内容、拿到明确书面许可的数据，或许可条款清楚允许该用途的数据集。条款含糊时，就换一份数据。

## 常见误区

**“公开网页就是公共资源。”** 公开访问和授权使用是两回事。

**“训练已经被判定合法了。”** 版权局说有的算有的不算，相关案件还在陆续出现。

**“上诉法院判 OpenAI 输了。”** 那是原告能不能继续主张的程序问题。

**“提示词写得够长，图就是我的。”** 版权局的结论是，仅提供提示词不够。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-rules-for-developers-05-copyright-and-training-data)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 生成的内容发出去要不要标，看 [AI 内容标识](https://jracademy.ai/wiki/ai-rules-for-developers/06-ai-content-labels)
- 想知道美国各层规则怎么叠，看 [美国的 AI 规则](https://jracademy.ai/wiki/ai-rules-for-developers/04-us-ai-rules)

今天就能做的事：给手上的数据集建一张表，列出来源网址、许可、抓取时间。哪一行填不出来，就是最先要处理的那一行。

## 资料来源

- 美国版权局 AI 专题页：https://www.copyright.gov/ai/
- 版权局第二部分报告发布公告：https://www.copyright.gov/newsnet/2025/1060.html
- 版权局第三部分报告预发布版：https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-3-Generative-AI-Training-Report-Pre-Publication-Version.pdf
- Anthropic 版权和解官网：https://www.anthropiccopyrightsettlement.com/
- 第二巡回上诉法院判决书：https://storage.courtlistener.com/recap/gov.uscourts.ca2.6b011934-1168-4010-84ce-00a670e37b63/gov.uscourts.ca2.6b011934-1168-4010-84ce-00a670e37b63.61.1.pdf
- TechCrunch 报道：https://techcrunch.com/2026/12/08/the-new-york-times-sues-spacexai-for-allegedly-training-grok-on-its-copyrighted-work/
- 澳洲总检察长公告：https://ministers.ag.gov.au/media-centre/albanese-government-ensure-australia-prepared-future-copyright-challenges-emerging-ai-26-10-2025
- 澳洲版权与 AI 参考小组：https://www.ag.gov.au/rights-and-protections/copyright/copyright-and-artificial-intelligence-reference-group-cairg
- 欧盟通用目的 AI 行为准则：https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- 欧盟通用目的 AI 提供方指南：https://digital-strategy.ec.europa.eu/en/policies/guidelines-gpai-providers

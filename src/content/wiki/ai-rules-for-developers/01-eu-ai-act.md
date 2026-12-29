---
title: "欧盟 AI 法案对开发者有什么影响：时间表和自查方法"
wiki: "ai-rules-for-developers"
order: 1
description: "欧盟 AI 法案按用途的风险高低分级管理，人不在欧盟的开发者也可能被管到。禁止类、透明度和通用模型义务已经适用，高风险规则要到二零二七年底起分批生效。附按功能自查的方法。"
---

**快速回答**

欧盟 AI 法案不按你用了什么技术来管，而是看你拿 AI 做什么。人不在欧盟，只要把 AI 系统或模型投放到欧盟市场、在欧盟投入使用，它也管得到你。

- 禁止类做法和通用模型义务已经适用，透明度规则从 2026 年 8 月 2 日起适用
- 招聘、教育、信贷等高风险用途，规则从 2027 年 12 月 2 日起适用
- 嵌在受监管产品里的高风险 AI，日期是 2028 年 8 月 2 日
- 先分清自己是“提供者”还是“部署者”，义务差很多

本章是给开发者看的入门梳理，不是法律意见。真要拿产品进欧盟，找懂欧盟法的律师过一遍。

## 欧盟 AI 法案是什么？

它是欧盟的一部 AI 专门法规，编号 Regulation (EU) 2024/1689，2024 年 8 月 1 日生效。生效不等于所有条款马上管你，里面的义务是分批“开闸”的。

思路有点像机场安检：剪指甲的小剪刀放行，打火机要单独处理，有些东西压根不让带。法案把 AI 系统分成四档风险：

| 风险档 | 大白话 | 怎么管 |
|---|---|---|
| 不可接受 | 威胁人的安全和权利 | 直接禁止 |
| 高风险 | 能左右人的前途和安全 | 上市前要满足一套要求 |
| 透明度风险 | 人可能分不清真假 | 要告知、要标注 |
| 极低或无风险 | 比如游戏 AI、垃圾邮件过滤 | 法案不加新规则 |

通用模型（能干很多种活的底座模型）另有一套规则。欧盟委员会的说法是，目前在欧盟使用的 AI 系统绝大多数落在极低或无风险这一档。所以别一听“AI 法案”就慌。

### 不在欧盟的团队也要管吗？

可能要。官方问答写得很直接：不管机构在欧盟里面还是外面，只要把 AI 系统或通用模型投放到欧盟市场、投入使用，或者在欧盟使用它，就在适用范围内。

比如你在悉尼做一个求职 SaaS，德国的招聘公司开通账号拿它筛简历。服务器和团队都不在欧盟，这件事照样跟你有关。本章后面就拿这个产品当例子。

也有例外。AI 系统或模型发布到市场之前的研究、开发和原型阶段，不受这部法规约束。专门为军事、国防、国家安全用途设计的系统也排除在外。

注意第一个例外的边界：你在本地做原型可以松口气，一旦放出去给人用，就另算了。

## 我是提供者还是部署者？

这是自查的第一步。提供者（provider）一般是把系统做出来、推向市场的一方，官方举的例子是开发简历筛选工具的公司。部署者（deployer）是拿来用的一方，例子是使用这个工具的银行。

法案对部署者的界定是：在自己权限下使用 AI 系统的个人或机构。纯个人、非职业用途的使用不算。

<!-- figure:roles -->
<div class="jrf" role="group" aria-label="同一个产品，做的人和用的人义务不同"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">同一个产品，做的人和用的人义务不同</p><div class="jrf-cards"><div class="t-coral"><b>提供者</b><span>把系统做出来推向市场</span><ul><li>例：开发简历筛选工具的公司</li><li>对话系统要能告知是 AI</li><li>生成内容要带机器可读标记</li></ul></div><div class="t-sky"><b>部署者</b><span>在自己权限下使用系统</span><ul><li>例：用这个工具的银行</li><li>发布深度伪造要说明</li><li>高风险用途要安排人监督</li></ul></div></div><p class="jrf-c">先看自己在这个功能上站哪一边，可能两边都占</p></div>
<!-- /figure -->

放到求职 SaaS 上：你是提供者，德国招聘公司是部署者。你们公司自己也用它招人的话，在这件事上还多了一个部署者身份。

只是调用别人的大模型接口做应用呢？你通常要关心的是“AI 系统”这一层的义务，底座模型的义务在模型提供者那边。要是你对模型做了重大修改，欧盟委员会的指南说，可能就要按通用模型提供者来履行义务；小改动不算。

## 时间表现在走到哪一步？

2026 年欧盟通过了一个叫 Digital Omnibus 的修订包（可以理解成给原法案打的补丁），2026 年 7 月 27 日生效。最大的变化是高风险规则延后，所以网上很多老文章里的日期已经过时。

<!-- figure:timeline -->
<div class="jrf" role="group" aria-label="禁令和透明度已经适用，高风险规则还在路上"><p class="jrf-t">禁令和透明度已经适用，高风险规则还在路上</p><ol class="jrf-time"><li><b>2024.08.01</b><span>法案生效</span></li><li><b>2025.02.02</b><span>已适用：禁止类做法、AI 素养</span></li><li><b>2025.08.02</b><span>已适用：通用模型提供者义务</span></li><li><b>2026.08.02</b><span>已适用：第 50 条透明度规则，多数条款开始执行</span></li><li><b>2026.12.02</b><span>已适用：新增禁令；旧系统标记过渡期结束</span></li><li><b>2027.12.02</b><span>将适用：招聘、教育等高风险用途</span></li><li><b>2028.08.02</b><span>将适用：受监管产品里的高风险 AI</span></li></ol><p class="jrf-c">按 Digital Omnibus 修订后的官方时间表，以 2026 年 12 月下旬的状态区分</p></div>
<!-- /figure -->

现在已经适用的：

- 禁止类做法：原有 8 项从 2025 年 2 月起适用，新增第 9 项从 2026 年 12 月 2 日起适用
- AI 素养（帮操作和使用 AI 的员工掌握基本常识）：2025 年 2 月 2 日起
- 通用模型提供者义务：2025 年 8 月 2 日起
- 透明度规则：2026 年 8 月 2 日起

还没适用、但日期已定的：高风险用途清单（Annex III）是 2027 年 12 月 2 日，受监管产品里的高风险 AI（Annex I）是 2028 年 8 月 2 日。

顺带提醒：有个第三方网站的第 113 条页面里还夹着一句旧日期 2027 年 8 月 2 日。欧盟委员会的时间表和问答写的都是 2028 年，以官方为准。

罚款上限也不低。违反禁止类规定最高 3500 万欧元或全球年营业额的 7%，其他义务最高 1500 万欧元或 3%。一般公司取两者中较高的，中小企业取较低的。

## 哪些事现在就不能做？

下面这些是禁止类做法的主要内容，挑开发者容易碰到的说：

- 利用人的弱点、操纵或潜意识手段影响人
- 社会评分
- 无差别抓取网上图片或监控画面，用来建人脸识别库
- 在工作场所和学校做情绪识别（医疗或安全原因除外）
- 根据生物特征推断种族、政治观点、性取向等
- 生成未经同意的色情内容或儿童性虐待内容，比如“脱衣”应用

清单里还有针对个人的犯罪预测和执法场景的实时远程生物识别，细节看官方原文。

举个容易踩线的点子：给求职 SaaS 加一个“面试时分析候选人情绪”的功能。听着很酷，但工作场所的情绪识别就在禁止清单里，只有医疗或安全原因例外。招聘面试怎么算，先问律师，别先写代码。

## 聊天机器人、招聘筛选、生成图片各落在哪？

同一个团队的四个功能，可能落在四个不同的位置。点开看看：

<!-- figure:cases -->
<div class="jrf" role="group" aria-label="四个常见功能落在四个不同位置"><p class="jrf-t">四个常见功能落在四个不同位置 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-arfd01-cases" id="jrf-arfd01-cases-1" checked><label for="jrf-arfd01-cases-1">聊天机器人</label><input type="radio" name="jrf-arfd01-cases" id="jrf-arfd01-cases-2"><label for="jrf-arfd01-cases-2">招聘筛选</label><input type="radio" name="jrf-arfd01-cases" id="jrf-arfd01-cases-3"><label for="jrf-arfd01-cases-3">生成图片</label><input type="radio" name="jrf-arfd01-cases" id="jrf-arfd01-cases-4"><label for="jrf-arfd01-cases-4">内部工具</label><div class="t-coral"><b>透明度义务</b><span>直接和人对话，要让对方知道是 AI。</span><ul><li>情境本来很明显的可例外</li><li>最晚第一次接触时告知</li><li>已经适用</li></ul><em>如果它还替人做招聘筛选，另按用途判断</em></div><div class="t-sky"><b>高风险用途</b><span>分析和筛选求职申请、评估候选人在清单里。</span><ul><li>规则从 2027 年 12 月 2 日起适用</li><li>要做风险管理、日志、人工监督</li><li>工作场所情绪识别另属禁止类</li></ul></div><div class="t-mint"><b>透明度义务</b><span>输出要带机器可读标记。</span><ul><li>发布深度伪造要说明</li><li>脱衣类生成属禁止类</li><li>已经适用</li></ul></div><div class="t-sunshine"><b>看用途</b><span>写周报、查文档这类通常风险极低。</span><ul><li>AI 素养要求仍适用</li><li>用来管理或评价员工，可能落入高风险</li><li>对员工对话也要想到告知</li></ul></div></div><p class="jrf-c">点开每个功能看大致归类，实际归类以用途和条文为准</p></div>
<!-- /figure -->

透明度这块最容易被小团队忽略。直接和人对话的系统，提供者要让人知道对面是 AI，除非情境下本来就很明显。告知最晚要在第一次接触时给到，还要清楚、好辨认。

生成音频、图片、视频、文字的系统，提供者要给输出打机器可读的标记，让它能被检测出来是 AI 生成或改过的。只做常规编辑辅助、没有实质改动输入内容的，有例外。2026 年 8 月 2 日之前就上市的系统有个过渡期，已经在 2026 年 12 月 2 日到期。

部署者那边：发布深度伪造（看着像真人真事、其实是 AI 做的图像音视频）要说明。发布给公众了解公共事务的 AI 文字也要说明，但经过人工审核、且有人承担编辑责任的除外。

标签和水印具体怎么做，看 [AI 生成内容要怎么标](https://jracademy.ai/wiki/ai-rules-for-developers/06-ai-content-labels)。

### 高风险系统到时候要做什么？

招聘是清单里点名的领域：投放定向招聘广告、分析和筛选求职申请、评估候选人，都在例子里。教育评分、信贷评估也在。

对提供者，欧盟委员会列的要求包括：风险评估和缓解、高质量数据、日志可追溯、详细技术文档、给部署者清楚的说明、人工监督、稳健性和网络安全与准确度。上市前还要做合格评定，并在欧盟数据库登记。

对部署者，要按说明书使用、指定有能力的人做监督。用在工作场所的，要事先告知受影响的员工和员工代表。

离 2027 年 12 月还有时间，但日志、数据来源记录、人工复核入口这些东西，现在设计进去比到时候返工便宜得多。判断高风险的官方指南还在准备中，记得回头看。

做的是通用模型呢？提供者要写技术文档、给下游信息、制定遵守欧盟版权法的政策，并公开训练内容摘要。开源模型在一定条件下可免部分义务。版权细节看 [训练数据和版权](https://jracademy.ai/wiki/ai-rules-for-developers/05-copyright-and-training-data)。

## 开发者怎么自查？

拿一张纸，按功能一个个过，别按“整个公司”过：

<!-- figure:selfcheck -->
<div class="jrf" role="group" aria-label="按功能自查，五步走完"><p class="jrf-t">按功能自查，五步走完</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>进欧盟吗</b><span>有没有投放欧盟市场或在欧盟使用</span></li><li class="t-sky"><span class="jrf-n">2</span><b>什么角色</b><span>提供者、部署者，还是模型提供者</span></li><li class="t-mint"><span class="jrf-n">3</span><b>碰禁令吗</b><span>命中就停，先找律师</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>高风险吗</b><span>对照招聘、教育、信贷等用途</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>要告知吗</b><span>对话、生成内容、深度伪造</span></li></ol><p class="jrf-c">每个 AI 功能单独走一遍</p></div>
<!-- /figure -->

每个功能记下四件事：给谁用、做什么决定、你是什么角色、哪个日期开始适用。半页表格就够，客户来问合规时你会感谢自己。

日志和复核入口怎么落到工程上，可以参考 [智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals) 的记录思路。评测做得好不代表合规，但没有记录，合规很难讲清。

什么时候不用在这部法案上花太多时间？产品完全不进欧盟市场、也没人在欧盟用；或者还停在没发布的原型。这时记下功能清单就行，等要进欧盟再细查。

## 常见误区

- **“我公司不在欧洲，跟我没关系。”** 看的是系统投放和使用在哪里，不只看公司注册地。
- **“法案推迟了。”** 推迟的主要是高风险部分，禁止类和透明度已经适用。
- **“我只是调 API，没有任何义务。”** 模型层义务可能不在你，对话告知、内容标记这类系统层义务仍可能落到你头上。
- **“加一行服务条款就算告知了。”** 条文要求清楚可辨，最晚在第一次接触时给到。
- **“遵守自愿守则是强制的。”** 内容标识实践守则是自愿的，但第 50 条的义务是法律义务。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-rules-for-developers-01-eu-ai-act)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 产品也面向中国用户，接着看 [中国的 AI 规则](https://jracademy.ai/wiki/ai-rules-for-developers/02-china-ai-rules)。
- 人在澳洲，看 [澳洲的 AI 规则走到哪一步](https://jracademy.ai/wiki/ai-rules-for-developers/03-australia-ai-rules)。

今天就能做的一件事：列出你产品里所有用到 AI 的功能，每个后面写上“提供者”或“部署者”。

## 资料来源

- 欧盟委员会 AI Act 政策页：https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- AI Act Service Desk 实施时间表：https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act
- AI Act Service Desk 第 50 条：https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50
- 第 50 条条文页（第三方网站）：https://artificialintelligenceact.eu/article/50/
- 第 113 条条文页（第三方网站）：https://artificialintelligenceact.eu/article/113/
- 欧盟 AI 法案官方问答：https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act
- 通用模型提供者指南：https://digital-strategy.ec.europa.eu/en/policies/guidelines-gpai-providers
- 欧洲议会 Digital Omnibus 立法进程：https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-omnibus-on-ai
- AI 生成内容透明度实践守则：https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content

---
title: "AI 怎么筛简历：求职者能做什么，公司要守什么规则"
wiki: "ai-at-work-guide"
order: 2
description: "AI 会解析简历、测评打分，有的还评估视频面试，研究发现它可能带偏差。求职者把简历写清楚、照实写，需要时主动提出便利安排；公司则要遵守反歧视法和所在地的专门规则。"
---

**快速回答**

招聘系统可能在解析简历、测评和视频面试这几步给你打分或排序。你没法控制算法，但能让简历好读、内容属实、该开口时开口。公司用了 AI，反歧视的责任照样在。

- 常见三类：简历解析、候选人测评、视频面试分析
- 实验里，几个大模型只因名字不同就给出明显不同的排序
- 纽约市、加州、欧盟已有专门规则，范围各不相同
- 别用隐藏白字之类的办法骗系统
- 这里不是法律意见，具体纠纷找专业人士

## AI 在招聘的哪几步出现？

投完简历秒收拒信，是不是怀疑根本没人看？有可能，但也别一口咬定，硬性条件筛掉和人工快速划掉都会很快。

墨尔本大学研究者 Natalie Sheard 调查了筛选阶段的三类系统。解析（parsing）就是让机器把简历拆成学历、经历、技能这些字段，方便搜索和过滤。

测评系统按你的答题给出分数或排名。视频面试系统现在很多是先把你说的话转成文字，再用自然语言处理去评估。有的流程还有聊天机器人问答，这几份资料没有专门研究它，问清它在收集什么就好。

<!-- figure:screening-steps -->
<div class="jrf" role="group" aria-label="不同环节，你能做的事不一样"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">不同环节，你能做的事不一样 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-aawg02-screening-steps" id="jrf-aawg02-screening-steps-1" checked><label for="jrf-aawg02-screening-steps-1">简历解析</label><input type="radio" name="jrf-aawg02-screening-steps" id="jrf-aawg02-screening-steps-2"><label for="jrf-aawg02-screening-steps-2">测评</label><input type="radio" name="jrf-aawg02-screening-steps" id="jrf-aawg02-screening-steps-3"><label for="jrf-aawg02-screening-steps-3">视频面试</label><input type="radio" name="jrf-aawg02-screening-steps" id="jrf-aawg02-screening-steps-4"><label for="jrf-aawg02-screening-steps-4">人工复核</label><div class="t-coral"><b>拆成字段再过滤</b><span>学历、经历、技能被提取出来供搜索。</span><ul><li>版式简单</li><li>技能照实写清楚</li></ul></div><div class="t-sky"><b>按答题打分排序</b><span>测试题或性格测评给出分数。</span><ul><li>先问时限</li><li>需要便利安排就提</li></ul></div><div class="t-mint"><b>语音转文字再评估</b><span>转写错了，打分依据就偏了。</span><ul><li>环境安静、语速稳</li><li>问清能否换方式</li></ul></div><div class="t-sunshine"><b>问清谁做决定</b><span>有些流程有人看，有些过滤后就没人看了。</span><ul><li>问最终由谁决定</li><li>保存沟通记录</li></ul></div></div><p class="jrf-c">点开一步，看机器在做什么、你可以留意什么。</p></div>
<!-- /figure -->

## 偏差从哪里来？

机器没有恶意，它是照着数据和设定做事。训练数据里某类人太少，或本身带着旧偏见，结果就可能跟着偏。

还有一种叫代理变量（proxy），就是看起来无关的信息，其实暗中指向某类人。比如毕业年份和工作年限能透露年龄，履历空档可能跟育儿或残障有关。

使用方式也会出问题。招聘方在系统里按学校、地点、关键词硬过滤，人可能直接消失在列表里，没有第二次机会。

## 研究到底测到了什么？

华盛顿大学在 2024 年公布过一个实验。研究者在 550 多份真实简历上换名字，让三个开源大模型对照 500 多个岗位排序，比较超过三百万次。

在他们测的条件下，系统偏向白人联想名字的情况占 85%，偏向女性联想名字的只有 11%，从未让黑人男性联想名字排在白人男性联想名字前面。

注意范围：这是研究团队测的三个模型和这套做法，不是某家公司招聘系统的实测，也不能说所有 AI 筛简历都这样。

Sheard 的研究是另一种方法。2022 年 3 月到 2023 年 3 月，访谈了 23 位澳洲受访者，其中 18 位是招聘和人力资源从业者。样本小、靠自愿参与，适合看风险怎么发生，不能算出发生比例。

论文里有个跟华人求职者很相关的点：转写口音。HireVue 自己披露，美国英语使用者的转写词错误率平均低于 10%，带其他国家口音的非母语者是 12% 到 22%。

词错误率就是每一百个词里转错多少个。话被转错了，打分用的就不是你原本的回答。

## Workday 那个案子认定歧视了吗？

没有。Mobley 诉 Workday 一案里，原告称 Workday 的 AI 推荐系统歧视 40 岁及以上的求职者。

2025 年 5 月，美国联邦法官初步批准把年龄歧视主张作为集体诉讼推进。这是程序上的一步：让处境相似的人可以加入，事实还没有审定。

据 HR Dive 报道，Workday 认为案件没有依据，并强调这是早期阶段的初步裁定。想知道最新进展，要查法院案卷。

## 公司用 AI 招人要守什么规则？

先说底线：很多地方原有的反歧视法照样适用，“是系统决定的”不是挡箭牌。美国平等就业机会委员会（EEOC）和司法部在 2022 年就提醒过，这类工具可能违反残障人士保护法。

<!-- figure:rules -->
<div class="jrf" role="group" aria-label="规则各管一块，先看岗位在哪里"><p class="jrf-t">规则各管一块，先看岗位在哪里</p><div class="jrf-cards"><div class="t-coral"><b>纽约市</b><span>Local Law 144</span><ul><li>一年内做过偏差审计</li><li>审计信息公开</li><li>通知候选人</li></ul></div><div class="t-sky"><b>加州</b><span>民权委员会新规</span><ul><li>2025 年 10 月起生效</li><li>用反歧视法看 AI</li><li>记录至少留四年</li></ul></div><div class="t-mint"><b>欧盟</b><span>AI 法案</span><ul><li>招聘筛选属高风险</li><li>义务 2027 年 12 月起适用</li></ul></div><div class="t-sunshine"><b>澳洲</b><span>现有反歧视法</span><ul><li>适用于 AI 筛选</li><li>研究者认为有缺口</li></ul></div></div><p class="jrf-c">这是要点对照，不是法律意见。</p></div>
<!-- /figure -->

纽约市 Local Law 144：雇主或中介用自动化就业决定工具前，工具要在一年内做过偏差审计，审计信息要公开，还要给候选人通知。市政部门的说明材料写明，通知要在使用前 10 个工作日发出。

加州民权委员会的新规从 2025 年 10 月 1 日生效。它明确：自动决策系统如果基于性别、种族、残障等受保护特征伤害求职者或员工，可能违法；相关记录至少保存四年。

欧盟 AI 法案把用于招聘和筛选的 AI 列为高风险，包括定向投放招聘广告、过滤申请和评估候选人。欧盟委员会页面写明，就业领域这批高风险义务从 2027 年 12 月 2 日起适用。

澳洲这边，Sheard 在大学发布的文章里写道：现有联邦和州反歧视法适用于雇主使用 AI 筛选造成的歧视，但有缺口，需要补清楚、补结实。

最大的难处是举证。现在要由求职者证明自己被歧视，可系统既复杂又不透明。她建议倒过来让雇主证明没有歧视，并给求职者要求解释的权利。

这些是研究者的改革建议，还不是法律。想了解大背景，看[澳洲的 AI 规则走到哪一步](https://jracademy.ai/wiki/ai-rules-for-developers/03-australia-ai-rules)。

## 求职者具体能做什么？

假设你要投一个初级数据分析岗，对方让你上传简历，再录一段视频回答问题。可以这样过一遍。

**简历版式简单。** 用常规标题、单栏、文字可以选中复制，少用图片和复杂表格装信息。这是稳妥做法，我们查到的资料里没有实测哪种版式得分更高。

**关键词照实写。** 岗位要求里的技能，你确实用过，就用对方的叫法写出来，再配一句做过什么。没用过的别硬塞，面试一问就露馅。

**需要便利安排就提。** 比如延长答题时间、中途休息、用电话代替视频、使用读屏软件。最好在流程开始或收到测评邀请时就说。

**录视频前问清规则。** 限时多久、能不能重录、评什么。有受访的职业顾问提到，客户不知道时限，回答到一半就被切掉了。

**直接问有没有用 AI。** 可以这样发给招聘方：

- “这个环节有没有使用自动化工具打分或筛选？”
- “主要评估哪些内容？最终由人复核吗？”
- “如果我需要便利安排，应该联系谁？”

对方未必都答得上来，问清楚也能帮你决定怎么准备。

## 常见误区

**“在简历里藏白色小字塞关键词，能骗过系统。”** 别这么做。内容一旦被提取成纯文本，隐藏文字就露出来了，招聘方看到很可能认为你不诚实。

**“AI 打分比人客观。”** 它可能把数据里的旧偏见放大，而且一次影响很多人。

**“把名字和地址删掉就没偏差了。”** 学校、雇主名称、空档期都可能带出同样的信息。

**“被秒拒一定是 AI 歧视。”** 也可能是签证、地点、年限这类硬条件。有具体迹象时，保存岗位页面、邮件和时间记录，再咨询专业机构。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-at-work-guide-02-ai-resume-screening)，不花钱，注册完会回到这一篇。账号里可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，投递前摸摸底。
- 先看大环境：[AI 真的在抢新人的工作吗](https://jracademy.ai/wiki/ai-at-work-guide/01-ai-and-entry-level-jobs)
- 继续看决定类场景：[公司能让 AI 决定裁谁吗](https://jracademy.ai/wiki/ai-at-work-guide/03-ai-firing-rules)

今天就能做的一件事：把简历全文复制进一个纯文本编辑器，看看顺序乱不乱、信息丢没丢。

## 资料来源

- Sheard 论文（Journal of Law and Society）：https://minerva-access.unimelb.edu.au/server/api/core/bitstreams/af433e51-5880-4eff-9663-ca9c03cf0249/content
- 墨尔本大学：Sheard 的解读文章：https://findanexpert.unimelb.edu.au/news/131271-ai-may-be-exposing-jobseekers-to-discrimination.-here%E2%80%99s-how-we-could-better-protect-them
- 华盛顿大学简历排序实验：https://www.washington.edu/news/2024/10/31/ai-bias-resume-screening-race-gender/
- HR Dive 对 Workday 案的报道：https://www.hrdive.com/news/workday-ai-bias-lawsuit-collective-action/748518/
- 纽约市自动化就业决定工具页面：https://www.nyc.gov/site/dca/about/automated-employment-decision-tools.page
- 加州民权部公告：https://calcivilrights.ca.gov/2025/06/30/civil-rights-council-secures-approval-for-regulations-to-protect-against-employment-discrimination-related-to-artificial-intelligence/
- 美国 EEOC 新闻稿：https://www.eeoc.gov/newsroom/us-eeoc-and-us-department-justice-warn-against-disability-discrimination
- 欧盟 AI 法案附件三：https://artificialintelligenceact.eu/annex/3/
- 欧盟委员会 AI 法案页面：https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai

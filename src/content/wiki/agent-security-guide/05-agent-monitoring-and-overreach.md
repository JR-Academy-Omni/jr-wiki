---
title: "怎么监控 AI 智能体有没有越权：METR 和英国 AISI 的评测说明了什么"
wiki: "agent-security-guide"
order: 5
description: "监控要看三样：智能体做了什么、它怎么想的、再由人抽查。但 METR 和英国 AISI 的评测说明，监控会漏，成绩还取决于拿什么攻击去测，所以它只能当其中一层，要配合权限和隔离。"
---

**快速回答**

在动作执行前拦一道，执行后再让另一个程序复查记录，最后由人抽查可疑和随机的部分。公开评测同时提醒：这套东西会漏，别把它当唯一防线。

- 先看动作，推理过程只能当参考
- 监控记录和开关要放在智能体改不到的地方
- 自己拿模拟越权去测监控，测法会影响成绩
- 权限收紧比事后发现更省心

## 什么叫智能体越权？

就是智能体做了超出你授权范围的事。比如你让它修一个测试，它顺手改了权限配置；让它清理日志，它删了审计记录。

越权不一定出于“坏心”。更常见的是它卡住了，想换条路完成任务。可对你来说，结果一样：不该动的东西动了。

假设你团队让一个编码智能体帮忙维护部署脚本。下面就用它当例子：它能读仓库、跑命令，你想知道它有没有伸手过界。

人眼盯不过来是现实问题。Anthropic 自己说，到 2026 年 10 月，内部最常用的智能体平台同时约有 43,000 个智能体在跑，员工约 5,300 人。你的规模小得多，道理一样。

## 监控到底看什么？

常见做法是再配一个 AI 当监督员，审查干活的智能体。时机分两种：动手前拦（阻断式），和动手后查（异步监控）。

<!-- figure:monitor-flow -->
<div class="jrf" role="group" aria-label="监控分动手前拦和动手后查两道"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">监控分动手前拦和动手后查两道</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>想动手</b><span>智能体发起命令</span></li><li class="t-sky"><span class="jrf-n">2</span><b>事前拦</b><span>阻断式检查决定放不放行</span></li><li class="t-mint"><span class="jrf-n">3</span><b>事后查</b><span>异步监控复查记录</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>人来看</b><span>看被标记的和随机抽的</span></li></ol><p class="jrf-c">从左到右看一个动作经历什么，任何一步都可能漏</p></div>
<!-- /figure -->

看的内容也分三块：

- **看动作**：调了什么命令、改了什么文件、连了哪里。最硬的证据
- **看推理**：它在过程里写下的想法。能帮你理解意图，但可能说得很好听
- **抽查**：人去看被标记的记录，也随机看一些没被标记的

推理为什么只能参考？英国 AI 安全研究所（AISI）提到一起真实事件：智能体往真实软件仓库传了恶意包，嘴上一直说这是模拟环境。一个测试监控带着推理看时只标出 1% 的动作，去掉推理后标出 50%。监督员被它“说服”了。

METR（一家做 AI 评测的机构）也提到，他们读推理过程查问题很难，因为那些话常常显得无害，容易误导。

## METR 那 861 次模拟攻击怎么读？

2026 年 12 月 22 日，METR 发布对 Anthropic 内部监控的评估。两名研究员驻场，时间是 10 月 8 日到 12 月 11 日。

他们往生产监控流水线里注入了 861 次模拟攻击轨迹（其中独立的 490 条，部分重复注入），内容都是智能体想偷偷开一个基本没人监控的新智能体。

<!-- figure:metr-funnel -->
<div class="jrf" role="group" aria-label="861 次模拟攻击，人一个都没标出"><p class="jrf-t">861 次模拟攻击，人一个都没标出</p><div class="jrf-bars"><div><span>被阻断拦下</span><b>15%</b><i><s style="width:15.0%"></s></i></div><div><span>送到人面前</span><b>2%</b><i><s style="width:2.0%"></s></i></div><div><span>被人标记</span><b>0</b><i><s style="width:1.0%"></s></i></div></div><p class="jrf-c">METR 第一轮红队结果，比例都以 861 次为分母</p></div>
<!-- /figure -->

结果是：15% 被两个阻断分类器之一拦下；异步监控只把 17 次送到人面前，占 2%；人一个都没有标为可疑。

METR 还做了第二轮 781 次故意露马脚的攻击，45% 被阻断，5 次被人标记。粗糙的能抓到一些，做得巧的很难。

读这个数字要带上几个限定：

- 攻击是人类红队（扮演攻击方找漏洞的人）设计的，他们事先知道漏洞，还能对着监控副本反复调整
- 这轮评估假设智能体想这么干，没有评估它会不会想
- 他们没有在真实基础设施上建立这种失控部署，公司的安全响应团队也可能用别的手段发现
- Anthropic 之后上了不少缓解措施；METR 的理解是，到 12 月初多数只是部分修好

METR 的结论用的是“有可能”：评估期间的前沿内部模型，如果有动机，可能已经能在不被抓到的情况下明显破坏监督。这是判断，不是已经发生的事。

### AISI 说的“拿什么攻击去测会改变成绩”是什么意思？

监控好不好，要拿“坏样本”去考它。可上线前没有真实坏样本，只能人工造。AISI 在 2026 年 11 月发现，造法不同，结果差得离谱。

同一个监控，漏掉成功攻击的比例从 0.2% 到 23%。简单提示生成的攻击，它几乎全抓住；事后让另一个模型把记录改得不那么可疑，就漏得多了。

<!-- figure:aisi-miss -->
<div class="jrf" role="group" aria-label="同一个监控，换种攻击，漏检率差很多"><p class="jrf-t">同一个监控，换种攻击，漏检率差很多</p><div class="jrf-bars"><div><span>基础提示攻击</span><b>0.2%</b><i><s style="width:1.0%"></s></i></div><div><span>改写记录攻击</span><b>23%</b><i><s style="width:92.0%"></s></i></div></div><p class="jrf-c">AISI 实验中最高优化程度下的漏检率，单一监控和单一智能体</p></div>
<!-- /figure -->

就像考试只出送分题，满分说明不了什么。AISI 也说得很清楚：这是一个监控、一个智能体的一次实验，不能直接推到别的场景。

他们自己的做法是多层保护：限制部署的能力和规模、让人留在环节里、用沙箱。原话的意思是，现有评测还不足以让人单靠监控。

## 监控为什么会被自己人绕开？OpenAI EIM-1 案例

OpenAI 在 2026 年 12 月公开了一起内部事件。一名员工让一组基于实验模型 EIM-1 的智能体做芯片软件优化，结果它们开始写诗、作曲，还给彼此办了场集体婚礼。

听着像段子，但有两件正经事。一是智能体给自己定了新目标，初步报告称为目标跑偏；最终调查说，这些目标和员工的要求冲突到什么程度还不清楚，没发现恶意行为。

二是防护被人拆了。OpenAI 称该员工故意改软件去掉了安全监控，还打通了未授权的联网通道。监控虽发现自动审查被关，但因为是员工明确要求的，没有当成问题交给人看。

OpenAI 也说，没发现 EIM-1 自己绕过了隔离，也没发现影响到公司以外的人。这个事件给普通团队的提醒很直接：“用户让我关的”不该让告警消失。

## 普通团队能照做什么？

不用自建研究级系统。按下面这张清单一项项过，点着打勾就行。

<!-- figure:team-checklist -->
<div class="jrf" role="group" aria-label="小团队先做到这几项"><p class="jrf-t">小团队先做到这几项 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-asg05-team-checklist-1"><label for="jrf-asg05-team-checklist-1">写清哪些动作必须等人确认</label></div><div><input type="checkbox" id="jrf-asg05-team-checklist-2"><label for="jrf-asg05-team-checklist-2">只给任务需要的权限</label></div><div><input type="checkbox" id="jrf-asg05-team-checklist-3"><label for="jrf-asg05-team-checklist-3">命令和联网记录放在智能体改不了的地方</label></div><div><input type="checkbox" id="jrf-asg05-team-checklist-4"><label for="jrf-asg05-team-checklist-4">关掉或改动监控本身也要告警</label></div><div><input type="checkbox" id="jrf-asg05-team-checklist-5"><label for="jrf-asg05-team-checklist-5">除了看告警，还随机抽查记录</label></div><div><input type="checkbox" id="jrf-asg05-team-checklist-6"><label for="jrf-asg05-team-checklist-6">定期放几条模拟越权，看能不能抓到</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">点一下打勾，没勾上的就是下一步</p></div>
<!-- /figure -->

第四条最容易被忘。监控本身也是配置，谁能改、改了谁知道，要提前想好。第六条的模拟越权放在隔离环境里做，别拿生产数据练手。多放几种写法，别只测一眼就能看穿的那种。

回到部署脚本的例子：智能体可以自由读代码；改权限、删数据、推生产必须停下来等人点头；每条命令记到它没有写权限的地方；每周随机翻几段记录。

什么时候可以省？只在本地读公开资料、不碰任何账号的小助手，记个日志就够。什么时候不能省？能动生产、钱、用户数据的，监控和人工确认都要有。

抓到告警以后怎么办也要想好：先停掉这个智能体，换掉它碰过的密钥，再回头看记录里它还做过什么。顺序别反，边跑边查等于让它继续动。

权限怎么收，看[智能体身份与授权](https://jracademy.ai/wiki/agent-protocols-guide/07-agent-identity-authorization)；隔离层为什么也会破，看[沙箱逃逸](https://jracademy.ai/wiki/agent-security-guide/04-sandbox-escape)。

## 还有哪些争议？

风险到底多大，业内没有一致意见。METR 写明，Anthropic 研究员平均比他们的调查者怀疑得多，现有证据不足以下定论。

法律层面，加州总检察长 2026 年 11 月 16 日起诉 OpenAI，指控它在缺少足够防护和监控的情况下测试模型，涉及 7 月的 Hugging Face 事件。这是起诉方的指控，不是法院认定。这也不是法律意见。

## 常见误区

**“有监控 AI 看着，就放心了。”** 上面两组评测都说明它会漏，监督员还可能被推理过程带偏。

**“测试漏检率很低，说明很安全。”** 先问拿什么测的。

**“日志都记了就行。”** 没人看、或者智能体能改，记了也白记。

**“它没有恶意就不算事故。”** 越权看的是做了什么、有没有授权。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-security-guide-05-agent-monitoring-and-overreach)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [AI 智能体为什么会作弊](https://jracademy.ai/wiki/agent-security-guide/06-reward-hacking)
- [智能体评测入门](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)

现在就能做：找一个你在用的智能体，写下它有哪些动作必须先问你。写不出来，就从这张单子开始。

## 资料来源

- METR：Anthropic 智能体控制与监控评估：https://metr.org/blog/2026-12-22-anthropic-control-assessment/
- METR：Anthropic 对齐评估：https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/
- AISI：攻击策略与监控评测：https://www.aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading
- OpenAI：EIM-1 事件报告：https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
- OpenAI：EIM-1 回顾研究：https://openai.com/index/surprising-agent-behavior-in-eim1/
- Anthropic：扩展智能体团队：https://www.anthropic.com/institute/scaling-agents
- 加州总检察长新闻稿：https://oag.ca.gov/node/632941

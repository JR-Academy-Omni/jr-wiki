---
title: "Harness Engineer 是做什么的？岗位职责和技能要求"
wiki: "harness-engineering"
order: 34
description: "逐份读了九份带 harness 字样或在做同类系统的招聘，归纳这个岗位每天干什么、反复要求哪些能力、门槛差在哪，附一张技能自查表。"
---

你在招聘网站上刷到 Harness Engineer，点开一看：又要后端，又要大模型，还要会写评测。心里嘀咕，这到底是个什么工种？

说白了，它负责 harness（模型外面那一整层）：让模型能调工具、记得住事、出错了爬得起来、干完了有人能验。Anthropic 在[一份招聘](https://job-boards.greenhouse.io/anthropic/jobs/5395767008)里写得很直白：harness 是调用模型的那个循环，它分发工具调用、管理上下文、从错误里恢复。模型是发动机，你做的是车的其余部分。

下面的归纳来自九份公开招聘原文。它们是手工找来的，样本很小，不代表整个招聘市场；其中 Nomic、Armis、Viktor 三家的页面已经显示关闭，只能当作“企业当时想要什么人”的记录。

## 为什么会单独招这样一个人

因为同一个模型，外面那层做得好不好，干出来的活差很多。[Viktor 那份招聘](https://dynamitejobs.com/company/viktorcom/remote-job/agent-harness-engineer)的说法是，模型自己会越来越强，而 harness 决定了这份聪明有多少能变成实打实的产出。

这活还有个特点：做完了不能撒手。Anthropic 那份招聘提到，harness 里藏着很多“模型自己还做不到什么”的假设，模型一升级，这些假设就会过期。于是每换一代模型，都得有人回头检查：哪道护栏还有用，哪道已经在帮倒忙。这跟装修完就交房不一样，更像养一个花园。

## 每天到底干些什么

把九份职责摊开，重复出现的活大概是这几类。

**接工具。** 让智能体能读写文件、跑命令、调外部接口。[LM Studio 的岗位](https://jobs.ashbyhq.com/lm-studio/87a31fb9-6c5e-4f8a-b226-f3adb44ec7c7)要求让本地和云端模型都能可靠地用文件、搜索、Git、命令行这些工具。

**管上下文和记忆。** 对话历史怎么裁、工具结果留多少、跨会话记什么。这些事在[子系统那篇](/wiki/harness-engineering/03-agent-harness-components)里逐个拆过。

**做评测。** 改了一处，怎么知道是变好还是变坏？Anthropic 的 Managed Agents 岗位把“改进 harness，并用评测证明”写成了一项正经职责。可以先看[怎么评测 harness](/wiki/harness-engineering/21-harness-evals)。

**查故障。** 智能体跑偏了，你要翻[轨迹和日志](/wiki/harness-engineering/22-agent-observability-traces)，找到原因再修。[Scout AI 的应届岗](https://jobs.ashbyhq.com/scout-ai/1646dcb9-ed6d-468f-a2a6-c088fe92e48e)写的就是读轨迹和模型输出、搞清为什么失败。

**守边界。** 哪些动作要拦、哪些要人点头。Anthropic 的[多智能体系统岗](https://job-boards.greenhouse.io/anthropic/jobs/5505465008)要做权限、护栏和人工监督，好让智能体在生产系统上安全地动手。

## 哪些要求出现得最多

下图每一格是一份招聘。涂色的格子越多，提到它的招聘越多。

<!-- fig:34-job -->
<figure class="hxf"><style>
.hxf{margin:28px 0;padding:16px 12px;border:1px solid var(--jc-hairline,#efe8da);border-radius:20px;background:var(--jc-canvas,#fffef7);color:var(--jc-ink,#1f1b2d)}
.hxf svg{display:block;width:100%;max-width:560px;height:auto;margin:0 auto}
.hxf svg text{font-family:inherit;fill:var(--jc-ink,#1f1b2d)}
.hxf .s{fill:var(--jc-slate,#6b6478)}
.hxf .b{font-weight:650}
.hxf .plain{fill:var(--jc-canvas-pure,#fff);stroke:var(--jc-slate,#6b6478)}
.hxf .coral{fill:var(--jc-wash-coral,#ffefe9);stroke:var(--jc-coral,#ff7a66)}
.hxf .sky{fill:var(--jc-wash-sky,#e8f2ff);stroke:var(--jc-sky,#5daeff)}
.hxf .mint{fill:var(--jc-wash-mint,#dcf6ec);stroke:var(--jc-mint,#3dd9a9)}
.hxf .sun{fill:var(--jc-wash-sunshine,#fff7d6);stroke:var(--jc-sunshine,#ffd43b)}
.hxf .dash{fill:none;stroke:var(--jc-slate,#6b6478);stroke-dasharray:5 5}
.hxf .f-coral{fill:var(--jc-coral,#ff7a66)}.hxf .f-sky{fill:var(--jc-sky,#5daeff)}.hxf .f-mint{fill:var(--jc-mint,#3dd9a9)}.hxf .f-sun{fill:var(--jc-sunshine,#ffd43b)}.hxf .f-line{fill:var(--jc-hairline,#efe8da)}
.hxf .ln{fill:none;stroke:var(--jc-slate,#6b6478);stroke-width:1.8;stroke-linecap:round}
.hxf .hd{fill:var(--jc-slate,#6b6478)}
.hxf figcaption{max-width:560px;margin:0 auto;padding-top:12px;font-size:13px;line-height:1.7;color:var(--jc-slate,#6b6478)}
.hxf-t{position:relative;display:flex;flex-wrap:wrap;gap:8px;margin:0 auto 14px;max-width:560px}
.hxf-t>input{position:absolute;opacity:0;width:1px;height:1px}
.hxf-t>label{padding:9px 14px;border:1px solid var(--jc-slate,#6b6478);border-radius:999px;font-size:14px;line-height:1.4;cursor:pointer;background:var(--jc-canvas-pure,#fff)}
.hxf-t>input:checked+label{background:var(--jc-ink,#1f1b2d);color:var(--jc-canvas-pure,#fff);border-color:var(--jc-ink,#1f1b2d)}
.hxf-t>input:focus-visible+label{outline:3px solid var(--jc-focus,#2563d6);outline-offset:2px}
.hxf-p{display:none;flex-basis:100%;order:9;margin-top:6px}
.hxf-p>.n{margin:10px 0 0;font-size:14px;line-height:1.75}
@media(max-width:600px){.hxf{margin:28px -14px;padding:14px 6px}.hxf figcaption,.hxf-p>.n,.hxf-t{padding-left:8px;padding-right:8px}.hxf-p{margin-left:-8px;margin-right:-8px}}
.hxf-t>input:nth-of-type(1):checked~.hxf-p:nth-of-type(1){display:block}
.hxf-t>input:nth-of-type(2):checked~.hxf-p:nth-of-type(2){display:block}
.hxf-t>input:nth-of-type(3):checked~.hxf-p:nth-of-type(3){display:block}
.hxf-t>input:nth-of-type(4):checked~.hxf-p:nth-of-type(4){display:block}
.hxf-t>input:nth-of-type(5):checked~.hxf-p:nth-of-type(5){display:block}
.hxf-t>input:nth-of-type(6):checked~.hxf-p:nth-of-type(6){display:block}
.hxf-t>input:nth-of-type(7):checked~.hxf-p:nth-of-type(7){display:block}
.hxf-t>input:nth-of-type(8):checked~.hxf-p:nth-of-type(8){display:block}
</style><svg viewBox="0 0 360 348" role="img" aria-label="九份招聘里各项要求出现的次数"><text x="150" y="29" font-size="13.5" text-anchor="end">工具和外部接入</text><rect x="160" y="15" width="17.0" height="18" rx="4" class="f-sky"/><rect x="181" y="15" width="17.0" height="18" rx="4" class="f-sky"/><rect x="202" y="15" width="17.0" height="18" rx="4" class="f-sky"/><rect x="223" y="15" width="17.0" height="18" rx="4" class="f-sky"/><rect x="244" y="15" width="17.0" height="18" rx="4" class="f-sky"/><rect x="265" y="15" width="17.0" height="18" rx="4" class="f-sky"/><rect x="286" y="15" width="17.0" height="18" rx="4" class="f-sky"/><rect x="307" y="15" width="17.0" height="18" rx="4" class="f-sky"/><rect x="328" y="15" width="17.0" height="18" rx="4" class="f-line"/><text x="352" y="29" font-size="13.5" text-anchor="end" class="b">8</text><text x="150" y="67" font-size="13.5" text-anchor="end">上下文和记忆</text><rect x="160" y="53" width="17.0" height="18" rx="4" class="f-sky"/><rect x="181" y="53" width="17.0" height="18" rx="4" class="f-sky"/><rect x="202" y="53" width="17.0" height="18" rx="4" class="f-sky"/><rect x="223" y="53" width="17.0" height="18" rx="4" class="f-sky"/><rect x="244" y="53" width="17.0" height="18" rx="4" class="f-sky"/><rect x="265" y="53" width="17.0" height="18" rx="4" class="f-sky"/><rect x="286" y="53" width="17.0" height="18" rx="4" class="f-sky"/><rect x="307" y="53" width="17.0" height="18" rx="4" class="f-line"/><rect x="328" y="53" width="17.0" height="18" rx="4" class="f-line"/><text x="352" y="67" font-size="13.5" text-anchor="end" class="b">7</text><text x="150" y="105" font-size="13.5" text-anchor="end">评测</text><rect x="160" y="91" width="17.0" height="18" rx="4" class="f-sky"/><rect x="181" y="91" width="17.0" height="18" rx="4" class="f-sky"/><rect x="202" y="91" width="17.0" height="18" rx="4" class="f-sky"/><rect x="223" y="91" width="17.0" height="18" rx="4" class="f-sky"/><rect x="244" y="91" width="17.0" height="18" rx="4" class="f-sky"/><rect x="265" y="91" width="17.0" height="18" rx="4" class="f-sky"/><rect x="286" y="91" width="17.0" height="18" rx="4" class="f-sky"/><rect x="307" y="91" width="17.0" height="18" rx="4" class="f-line"/><rect x="328" y="91" width="17.0" height="18" rx="4" class="f-line"/><text x="352" y="105" font-size="13.5" text-anchor="end" class="b">7</text><text x="150" y="143" font-size="13.5" text-anchor="end">Python 或 TS</text><rect x="160" y="129" width="17.0" height="18" rx="4" class="f-sky"/><rect x="181" y="129" width="17.0" height="18" rx="4" class="f-sky"/><rect x="202" y="129" width="17.0" height="18" rx="4" class="f-sky"/><rect x="223" y="129" width="17.0" height="18" rx="4" class="f-sky"/><rect x="244" y="129" width="17.0" height="18" rx="4" class="f-sky"/><rect x="265" y="129" width="17.0" height="18" rx="4" class="f-sky"/><rect x="286" y="129" width="17.0" height="18" rx="4" class="f-sky"/><rect x="307" y="129" width="17.0" height="18" rx="4" class="f-line"/><rect x="328" y="129" width="17.0" height="18" rx="4" class="f-line"/><text x="352" y="143" font-size="13.5" text-anchor="end" class="b">7</text><text x="150" y="181" font-size="13.5" text-anchor="end">排错和可观测性</text><rect x="160" y="167" width="17.0" height="18" rx="4" class="f-sky"/><rect x="181" y="167" width="17.0" height="18" rx="4" class="f-sky"/><rect x="202" y="167" width="17.0" height="18" rx="4" class="f-sky"/><rect x="223" y="167" width="17.0" height="18" rx="4" class="f-sky"/><rect x="244" y="167" width="17.0" height="18" rx="4" class="f-sky"/><rect x="265" y="167" width="17.0" height="18" rx="4" class="f-sky"/><rect x="286" y="167" width="17.0" height="18" rx="4" class="f-line"/><rect x="307" y="167" width="17.0" height="18" rx="4" class="f-line"/><rect x="328" y="167" width="17.0" height="18" rx="4" class="f-line"/><text x="352" y="181" font-size="13.5" text-anchor="end" class="b">6</text><text x="150" y="219" font-size="13.5" text-anchor="end">编排或多智能体</text><rect x="160" y="205" width="17.0" height="18" rx="4" class="f-sky"/><rect x="181" y="205" width="17.0" height="18" rx="4" class="f-sky"/><rect x="202" y="205" width="17.0" height="18" rx="4" class="f-sky"/><rect x="223" y="205" width="17.0" height="18" rx="4" class="f-sky"/><rect x="244" y="205" width="17.0" height="18" rx="4" class="f-sky"/><rect x="265" y="205" width="17.0" height="18" rx="4" class="f-sky"/><rect x="286" y="205" width="17.0" height="18" rx="4" class="f-line"/><rect x="307" y="205" width="17.0" height="18" rx="4" class="f-line"/><rect x="328" y="205" width="17.0" height="18" rx="4" class="f-line"/><text x="352" y="219" font-size="13.5" text-anchor="end" class="b">6</text><text x="150" y="257" font-size="13.5" text-anchor="end">后端或有状态系统</text><rect x="160" y="243" width="17.0" height="18" rx="4" class="f-sky"/><rect x="181" y="243" width="17.0" height="18" rx="4" class="f-sky"/><rect x="202" y="243" width="17.0" height="18" rx="4" class="f-sky"/><rect x="223" y="243" width="17.0" height="18" rx="4" class="f-sky"/><rect x="244" y="243" width="17.0" height="18" rx="4" class="f-sky"/><rect x="265" y="243" width="17.0" height="18" rx="4" class="f-sky"/><rect x="286" y="243" width="17.0" height="18" rx="4" class="f-line"/><rect x="307" y="243" width="17.0" height="18" rx="4" class="f-line"/><rect x="328" y="243" width="17.0" height="18" rx="4" class="f-line"/><text x="352" y="257" font-size="13.5" text-anchor="end" class="b">6</text><text x="150" y="295" font-size="13.5" text-anchor="end">安全和权限</text><rect x="160" y="281" width="17.0" height="18" rx="4" class="f-sky"/><rect x="181" y="281" width="17.0" height="18" rx="4" class="f-sky"/><rect x="202" y="281" width="17.0" height="18" rx="4" class="f-sky"/><rect x="223" y="281" width="17.0" height="18" rx="4" class="f-line"/><rect x="244" y="281" width="17.0" height="18" rx="4" class="f-line"/><rect x="265" y="281" width="17.0" height="18" rx="4" class="f-line"/><rect x="286" y="281" width="17.0" height="18" rx="4" class="f-line"/><rect x="307" y="281" width="17.0" height="18" rx="4" class="f-line"/><rect x="328" y="281" width="17.0" height="18" rx="4" class="f-line"/><text x="352" y="295" font-size="13.5" text-anchor="end" class="b">3</text><text x="180" y="334" font-size="13" text-anchor="middle" class="s">一格是一份招聘，共九份</text></svg><figcaption>我们逐份读了九份公开招聘后手工归类。样本小，只能看出大概方向。</figcaption></figure>

九份里，工具和外部接入出现 8 次；上下文和记忆、评测、Python 或 TypeScript 各 7 次；排错和可观测性、编排或多智能体各 6 次；后端、分布式或有状态系统的经验也是 6 次；安全和权限 3 次。

这组数字是逐份读原文后手工归类的，换个人归类，个别格子可能有出入。拿它看方向够用：**会写靠谱的软件，再加上懂智能体怎么出错**。没写到某一项，也不等于那家公司不在乎。

## 九份招聘的门槛差多远

职位名很不统一。有叫 Harness Engineer 的，有叫 Software Engineer, Agent Harnessing 的，Anthropic 那两份的标题里干脆没有 harness 这个词。所以只搜一个职位名，会漏掉不少。

| 公司（职位链接） | 经验门槛 | 要留意 |
|---|---|---|
| [LM Studio](https://jobs.ashbyhq.com/lm-studio/87a31fb9-6c5e-4f8a-b226-f3adb44ec7c7) | 有分量的生产经验 | 看重开源模型和 TypeScript |
| [Scout AI 应届](https://jobs.ashbyhq.com/scout-ai/1646dcb9-ed6d-468f-a2a6-c088fe92e48e) | 2027 年夏前毕业 | 要求美国人身份 |
| [Scout AI 社招](https://jobs.ashbyhq.com/scout-ai/f459c0d8-2de5-4e70-a28c-e73bcf6ed9fc) | 5 年以上全栈 | 要碰硬件和仿真 |
| [Anthropic Managed Agents](https://job-boards.greenhouse.io/anthropic/jobs/5395767008) | 8 年以上后端等 | 做托管平台 |
| [Anthropic 多智能体](https://job-boards.greenhouse.io/anthropic/jobs/5505465008) | 大型系统经验 | 要 Linux、Kubernetes、云 |
| [Armis](https://jobs.insightpartners.com/companies/armis-2-7dd38698-010f-44f2-9b26-4f2cf261dcf2/jobs/81621014-ai-harness-engineer) | 5 年以上后端 | 已关闭，偏安全 |
| [Nomic AI](https://jobs.svangel.com/companies/nomic-ai-2/jobs/81265487-harness-engineer) | 未写年限 | 已关闭，偏检索 |
| [Viktor](https://dynamitejobs.com/company/viktorcom/remote-job/agent-harness-engineer) | 未写年限 | 已关闭，要做过智能体 |
| [Specialized Group](https://freehire.me/jobs/ai-harness-engineer-ai-agents-llm-infrastructure-specialized-group-sidffhpx) | 3 年以上 | 地点日本，要商务日语 |

应届生有没有机会？有，但别高兴太早。Scout AI 的应届岗要你拿得出一个用模型或智能体做过、能从头讲到尾的东西，还要不靠 AI 工具也能独立写和调试复杂代码。它做的是国防方向，受美国出口管制限制，只招“U.S. person”（美国公民、绿卡持有者、难民和庇护者等）。人在澳洲、没有这类身份的话，这个岗投不了，但它写的能力要求很值得照着练。

读招聘的时候，建议把职责和门槛分开看。职责告诉你进去之后干什么，门槛只是公司眼下的期望值。职责你能看懂八成，门槛差一截，那是练习清单；职责本身就看得云里雾里，先回去补概念更划算。

## 和 AI 工程师、平台工程师有什么区别

这一段是我们的归纳，行业里没有统一划分，各家叫法会重叠。

- AI 工程师：重心常在“用模型做出功能”，比如问答、摘要、检索。
- 平台工程师：重心在部署、稳定性、权限和成本，服务对象是公司里的开发者。
- Harness Engineer：重心在智能体干活的过程，也就是它看到什么、能做什么、怎么算做完、错了怎么办。

所以它跟后端和平台的血缘很近。九份里有六份提到后端、分布式或做有状态系统的经验，这不奇怪：任务跑几个小时，断线要能接着跑，这本来就是后端的老手艺。

## 技能自查表

抄下来，每项给自己打“做过、看过、没碰过”。

```text
[ ] 用 Python 或 TypeScript 写过别人能跑起来的服务
[ ] 自己写过智能体循环：调模型、执行工具、把结果喂回去
[ ] 给工具写过参数说明和让模型看得懂的报错
[ ] 处理过上下文太长：截断、压缩或写进文件
[ ] 进程中途挂掉后，能从记录里接着跑
[ ] 做过一套评测任务，能比较改动前后
[ ] 读轨迹定位过一次失败的原因
[ ] 给危险操作加过权限规则、沙箱或人工确认
```

“没碰过”超过四项，先别急着投，挑两项动手做出来。想从第一项开始，可以照着[最小 harness 教程](/wiki/harness-engineering/29-build-minimal-harness)写一遍。

## 什么时候别冲这个头衔

如果你还没独立写完过一个小后端，先补软件基本功。九份招聘里没有哪一份说“会写提示词就行”。

如果你喜欢训练模型、调参数，这类岗位多数在模型外面做工程，可能不是你想要的那种快乐。

常见误区有三个。

- **以为会用编码助手就算会做 harness。** 会开车和会造车是两回事。Viktor 那份写得很干脆：没做过智能体的话，这个岗不适合你。
- **死磕职位名。** 澳洲的读者可以先用 agent、eval、platform 这些词一起搜，再点进去看职责是不是在做上面那些事。
- **背框架名字当准备。** Viktor 的页面写明他们不用智能体框架，从循环开始自己搭。懂原理比记接口耐用。

## 今天就能做的一件事

找一份你心动的招聘，把它的职责逐条贴到上面的自查表旁边，圈出一项“没碰过但最常被提到”的。这周就做它。下一步怎么变成作品和面试回答，看[作品集和面试准备](/wiki/harness-engineering/35-harness-engineer-portfolio-interview)。

想边学边留记录的话，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F34-harness-engineer-job)，保存学习进度，接着学免费的 AI 工程师内容。想先看看整条路有多长，翻一翻 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Anthropic：Claude Managed Agents 岗位](https://job-boards.greenhouse.io/anthropic/jobs/5395767008)：对 harness 职责写得最清楚的一份
- [Anthropic：Multi-Agent Systems 岗位](https://job-boards.greenhouse.io/anthropic/jobs/5505465008)：看多智能体和基础设施方向要什么
- [LM Studio：Agent Harness 岗位](https://jobs.ashbyhq.com/lm-studio/87a31fb9-6c5e-4f8a-b226-f3adb44ec7c7)：工具、恢复、评测三样都点到了
- [Scout AI：应届岗位](https://jobs.ashbyhq.com/scout-ai/1646dcb9-ed6d-468f-a2a6-c088fe92e48e)：初级要拿出什么程度的作品
- [Viktor：Agent Harness Engineer（已关闭）](https://dynamitejobs.com/company/viktorcom/remote-job/agent-harness-engineer)：小团队对这个角色的期待
- [Specialized Group：AI Harness Engineer](https://freehire.me/jobs/ai-harness-engineer-ai-agents-llm-infrastructure-specialized-group-sidffhpx)：职责清单写得很全

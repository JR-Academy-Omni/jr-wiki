---
title: "Harness Engineer 作品集和面试怎么准备？"
wiki: "harness-engineering"
order: 35
description: "三个逐级加难的作品题目、README 该写什么、根据招聘要求推出的 12 道面试题和答题要点、简历写法和四周安排。"
---

想投智能体方向的岗位，打开自己的 GitHub，只有几个调接口的聊天页面。面试官问“智能体跑偏了你怎么办”，你脑子里只剩一句“改改提示词”。这种心虚很常见。

解法很朴素：做三个小作品，一个比一个难，每个证明一种能力。面试时你讲的就是自己踩过的坑，不用背概念。招聘那边也认这个，比如 Scout AI 的[应届岗](https://jobs.ashbyhq.com/scout-ai/1646dcb9-ed6d-468f-a2a6-c088fe92e48e)要求拿得出一个用模型或智能体做过、能从头讲到尾的东西。岗位到底要什么，可以先看[职责和技能那篇](/wiki/harness-engineering/34-harness-engineer-job)。

## 三个作品分别做什么

<!-- fig:35-portfolio -->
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
</style><svg viewBox="0 0 360 300" role="img" aria-label="三个作品逐级加难：最小循环、护栏与恢复、评测对比，每个都证明一种能力"><rect x="14" y="8" width="332" height="82" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="36.26" font-size="16" text-anchor="middle" class="b">作品一：最小 harness</text><text x="180" y="54.76" font-size="13.5" text-anchor="middle" class="s">自己写循环和三个工具</text><text x="180" y="73.26" font-size="13.5" text-anchor="middle" class="s">证明你懂里面怎么转</text><path d="M180 90L180 100" class="ln"/><path d="M180 106L175.0 98.0L185.0 98.0Z" class="hd"/><rect x="14" y="106" width="332" height="82" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="134.26" font-size="16" text-anchor="middle" class="b">作品二：护栏和恢复</text><text x="180" y="152.76" font-size="13.5" text-anchor="middle" class="s">拦危险操作，崩了能接着跑</text><text x="180" y="171.26" font-size="13.5" text-anchor="middle" class="s">证明你想过出错的时候</text><path d="M180 188L180 198" class="ln"/><path d="M180 204L175.0 196.0L185.0 196.0Z" class="hd"/><rect x="14" y="204" width="332" height="82" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="232.26" font-size="16" text-anchor="middle" class="b">作品三：评测对比</text><text x="180" y="250.76" font-size="13.5" text-anchor="middle" class="s">改一处，前后各跑几十次</text><text x="180" y="269.26" font-size="13.5" text-anchor="middle" class="s">证明你能说清有没有变好</text></svg><figcaption>三个其实可以是同一个仓库的三个版本。面试官能顺着提交记录看你怎么一步步改。</figcaption></figure>

图里从上到下难度递增。三个可以放在同一个仓库里，靠提交记录展示你怎么一步步改出来。

**作品一：最小 harness。** harness 就是模型外面那一整层。你自己写循环、几个工具、步数上限和运行记录。照着[最小 harness 教程](/wiki/harness-engineering/29-build-minimal-harness)，大约 120 行 Python 就能跑通。

**作品二：护栏和恢复。** 护栏这半边做[权限和收工检查](/wiki/harness-engineering/30-harness-permissions-hooks-tutorial)：拦下不该碰的文件，测试没过不许说做完。恢复那半边做[断点续跑](/wiki/harness-engineering/31-resumable-agent-tutorial)：进程中途退出，重开后接着干。

**作品三：评测对比。** 只改一处，改前改后各跑几十次，[写评测脚本比结果](/wiki/harness-engineering/32-harness-eval-tutorial)。这个最能拉开差距，因为它回答的是“你怎么知道变好了”。

提醒一句：这几篇教程里的模型是本地替身，不联网也不花钱。它能证明你的机制按设计运转，证明不了真实模型会提升多少。README 里照实写，面试官反而更信你。想更进一步，接上真实模型，用你自己踩到的失败当评测题。

光照抄教程不算作品。换一个你熟悉的小任务，比如整理一批文件名、检查一个静态网站的死链，让护栏和评测都围着它重新设计。

## 三个作品分别让人看到什么

面试官看第一个，想确认你知道模型和代码各管哪一段：模型只能提要求，动手的是你写的程序。看第二个，想知道你有没有想过倒霉的时候，比如工具连着报错、写到一半断电、模型理直气壮地说修好了。看第三个，想听你说出“这个改动有用”背后的依据。

每个作品都值得配一段两三分钟的口头讲解：要解决什么、第一版哪里不行、后来怎么改。对着手机录一遍，卡壳的地方就是还没想透的地方。LM Studio 那份招聘里写着要做[可复现的评测和诊断](https://jobs.ashbyhq.com/lm-studio/87a31fb9-6c5e-4f8a-b226-f3adb44ec7c7)，用来弄清智能体在哪失败、为什么失败，这三个作品练的正是这套功夫。

## README 要写什么

面试官多半没空读完代码，README 就是你的门面。可以照这个骨架写：

```markdown
# 项目名：一句话说它让智能体做什么

## 怎么跑
一条命令安装，一条命令运行，一条命令跑测试

## 结构
循环、工具、权限、检查、日志各在哪个文件

## 我做过的取舍
每条写：选了什么、放弃了什么、为什么

## 失败记录
现象、在轨迹哪一步发现、改了哪里、改后结果

## 评测结果
任务数、每题跑几次、改前和改后、怎么判对错

## 还没解决的问题
```

最值钱的是“取舍”和“失败记录”两节。[Viktor 那份招聘](https://dynamitejobs.com/company/viktorcom/remote-job/agent-harness-engineer)（页面已关闭）就要求应聘者能讲清自己做过的取舍。

失败记录别只挑打赢的仗。拿一条真实跑出来的轨迹，指给人看第一个错在哪一步，再说你试过什么没用。一次没修好但分析清楚的失败，比一排绿勾更能说明你会干活。

## 面试可能问哪 12 题

下面这些是我们根据九份招聘的要求推出来的，不是任何公司的真题。

1. **智能体和一次模型调用差在哪？** 要点：有循环、能用工具、根据结果决定下一步。
2. **循环什么时候停？** 要点：没有工具调用、步数和花费上限、重复动作、人打断。
3. **工具怎么设计？** 要点：名字清楚，参数少，报错告诉模型下一步怎么办。
4. **工具报错了怎么处理？** 要点：变成文字喂回去，循环别崩，连续失败要停。
5. **上下文快满了怎么办？** 要点：清旧结果、压缩、写进文件，并说出各自丢什么。
6. **跑到一半进程挂了呢？** 要点：事件先落盘；能重做的直接重做，发邮件、扣款先查状态或用幂等键。
7. **怎么防止它乱删文件？** 要点：权限规则管要不要做，沙箱管能不能做，两层一起上。
8. **网页内容里藏着指令怎么办？** 要点：外部内容当资料，限制出口，高危动作要人确认，承认挡不住全部。
9. **它说做完了，你信吗？** 要点：看测试等确定性检查，必要时另找评审。
10. **改了提示词，怎么知道变好了？** 要点：固定模型和任务，多次运行，看通过率，再读轨迹。
11. **什么时候用子智能体？** 要点：隔离上下文、读多写少的并行活；代价是更费 token。
12. **哪些机制你会删掉？** 要点：模型升级后逐个拿掉试，看结果有没有变差。

每题按“结论、我的项目里怎么做的、没解决什么”三句话练。招聘里反复出现评测和排错，第 4、9、10 题值得多练几遍。

## 简历一行怎么写

套路是动作、对象、怎么验证。方括号里填你自己跑出来的东西：

```text
用 [语言] 实现智能体 harness（[工具列表]、权限规则、断点续跑）
设计 [任务数] 个评测任务，每题运行 [次数] 次，比较 [改了什么]，
[指标] 从 [改前数值] 到 [改后数值]
定位 [失败现象]：读轨迹发现 [原因]，通过 [改动] 解决
```

没跑出数就别写数。用本地替身得到的结果，要注明是替身，别让人以为是真实模型的提升。

## 别做什么

- **别堆框架名。** 一串名词经不起一句追问。
- **别把别人的数字当成你的。** 比如 LangChain 写过他们[只改 harness、模型不变](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)，在 Terminal Bench 2.0 上从 52.8 提到 66.5。这是他们自己测的，可以当思路聊，别写成你的期望值。
- **别让 AI 代写一份自己讲不清的项目。** 同一份应届岗要求能脱离 AI 工具独立写、调试、解释复杂代码。
- **别把密钥和公司代码放进公开仓库。**

如果你目标是纯模型训练或研究岗，这套作品帮助有限，时间花在别处更划算。

## 四周怎么安排

| 周 | 做什么 | 交付 |
|---|---|---|
| 第 1 周 | 最小 harness | 能跑的仓库和轨迹 |
| 第 2 周 | 权限、检查、续跑 | 两段失败记录 |
| 第 3 周 | 评测任务和对比 | 一张改前改后结果 |
| 第 4 周 | 写 README、练 12 题 | 简历和五分钟讲解 |

评测题不用贪多。Anthropic 建议团队起步时用[从真实失败里挑的 20 到 50 个简单任务](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)，个人作品更小也行，只要你说得清样本小意味着什么。上班或上课的人，把一周拉成两周完全没问题。

## 今天就能做的一件事

新建一个仓库，先写 README 里的“怎么跑”和“我做过的取舍”两个标题，再把作品一的循环跑起来。空标题摆在那儿，会催着你往里填。

做的过程中想记录进度，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F35-harness-engineer-portfolio-interview)，学到哪存到哪，免费的 AI 工程师内容也能接着看。整体该补什么，对一下 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Scout AI：应届岗位](https://jobs.ashbyhq.com/scout-ai/1646dcb9-ed6d-468f-a2a6-c088fe92e48e)：初级岗位对项目的要求
- [LM Studio：Agent Harness 岗位](https://jobs.ashbyhq.com/lm-studio/87a31fb9-6c5e-4f8a-b226-f3adb44ec7c7)：对照着检查作品有没有覆盖评测和恢复
- [Anthropic：智能体评测指南](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：做作品三之前读
- [LangChain：只改 harness 的改进记录](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)：失败分析可以学它的写法
- [Anthropic：长任务应用的 harness 设计](https://www.anthropic.com/engineering/harness-design-long-running-apps)：怎么逐个拿掉机制做取舍

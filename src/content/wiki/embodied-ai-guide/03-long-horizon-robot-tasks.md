---
title: "机器人能做完一整件家务吗：长时间任务为什么难，成绩怎么看"
wiki: "embodied-ai-guide"
order: 3
description: "机器人能做一些多步骤家务，但离稳定做完任意一件还远。难在每一步的小错会累积，还要会规划、记忆和从失败里爬起来。本章教你看懂成功率和进度分，分清见过与没见过的场景，看演示视频时知道该问什么。"
---

**快速回答**

能做一部分，但别指望像请了个钟点工。几分钟、好几个阶段的任务已经有研究成果，可是换个厨房、换个任务，成功率会往下掉。看成绩时要分清：是完整做完，还是做了一部分也给分。

- 步骤越多，小错越容易累积成大翻车
- 长任务要靠规划、记忆和失败恢复一起撑
- “成功率”和“进度分”是两回事
- 见过的任务和没见过的任务，成绩要分开看
- 演示视频只告诉你“发生过”，没告诉你“多常发生”

## 为什么单个动作会了，整件家务还是做不完？

想想烤红薯：走到炸锅前、打开、拿起红薯、放进去、合上、设置、取出。每一步单看都不难，连起来就是另一回事。

来算一笔纯算术的账。假设每一步成功率都是 95%，各步互不影响，任何一步失败整件事就失败。那么 20 步全对的概率是 0.95 的 20 次方，大约 36%。

<!-- figure:error-compounding -->
<div class="jrf" role="group" aria-label="每步 95% 看着高，步数一多就扛不住"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">每步 95% 看着高，步数一多就扛不住</p><div class="jrf-bars"><div><span>1 步</span><b>95%</b><i><s style="width:95.0%"></s></i></div><div><span>5 步</span><b>约 77%</b><i><s style="width:77.0%"></s></i></div><div><span>10 步</span><b>约 60%</b><i><s style="width:60.0%"></s></i></div><div><span>20 步</span><b>约 36%</b><i><s style="width:36.0%"></s></i></div></div><p class="jrf-c">纯算术：0.95 的步数次方，假设各步独立且不能重试，不是实测</p></div>
<!-- /figure -->

这是算术，不是任何机器人的实测。现实里有两种偏差：失败了能重试，成绩会好一些；前一步放歪了让后一步更难，成绩会更差。

但结论很扎心：单步“挺靠谱”，离整件“靠得住”还差一大截。做过多米诺骨牌的人都懂。

## 长任务除了手要稳，还要什么本事？

三样：知道先干什么（规划），记得干过什么（记忆），干砸了知道补救（失败恢复）。

<!-- figure:long-task-loop -->
<div class="jrf" role="group" aria-label="长任务靠“做一步、查一步、错了重来”"><p class="jrf-t">长任务靠“做一步、查一步、错了重来”</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>定计划</b><span>把整件事拆成子任务</span></li><li class="t-sky"><span class="jrf-n">2</span><b>做一步</b><span>动作模型执行几秒钟的小段</span></li><li class="t-mint"><span class="jrf-n">3</span><b>查结果</b><span>判断这一步到底完成没有</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>补救</b><span>没完成就重试或改计划</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>记下来</b><span>更新进度，进入下一步</span></li></ol><p class="jrf-c">看清系统在哪一环检查结果、失败后回到哪里</p></div>
<!-- /figure -->

Gemini Robotics 1.5 的报告给了个清楚的分工。推理模型当“总指挥”定计划，动作模型把每条指令再切成几秒钟的小段去执行。比如“把雨衣装进行李箱”，会先变成“从衣柜里取出雨衣”这样的小动作。

记忆也是真考点。报告里有个任务是让机器人记住桌面原来的样子，做完事再复原。没记性的机器人，就像找不到自己刚放下的手机的你我。

π0.7 则可以靠人一步步口头“带教”来做新任务，再用这些带教数据训练一个高层指挥模型。论文直说：直接让它做没见过的烤红薯这类长任务是行不通的，这类任务最长要 5 分钟、分好几个阶段。

## 失败了会自己爬起来吗？

这是长任务的分水岭。一个会说“咦，杯子没抓住，再来一次”的系统，和一个抓空了还继续往下走的系统，差别巨大。

Google DeepMind 把他们系统的失败分成三类，很适合当排查清单：

- **指挥错了**：计划或给动作模型的指令不对
- **判断错了**：以为做完了其实没有，或做完了还不停
- **手上错了**：动作模型没能完成这一小步

在他们的测试里，用 Gemini 2.5 Flash 当指挥时，子任务总失败率是 44.5%；换成 Gemini Robotics-ER 1.5 是 22%。下降最多的是规划错误，从 25.5% 到 9%。

所以问题常常出在“脑子”上，只把手练巧并不够。动作模型本身的来历，见[机器人基础模型那一章](https://jracademy.ai/wiki/embodied-ai-guide/01-robot-foundation-models)。

## 论文怎么打分？成功率和进度分差在哪？

**成功率**是全有或全无：整件做完才算 1。**进度分**是按步给分：做到一半也能拿一部分。

π0.7 的评分细则很直观。做浓缩咖啡要按顺序完成全部步骤才算成功；倒垃圾这个任务满分 12 分，打开柜门、拿出垃圾桶、提起垃圾袋都分别计分。

Gemini Robotics 1.5 的某些任务也类似：放瓶子进衣柜，放进去记 1.0，只抓起了瓶子记 0.5。

两个指标常常差得远。同一份报告里，他们的 8 个长任务上，单独的动作模型进度分最高到 44%，加上推理模型指挥后经常接近 80%。注意这是进度分，不能读成“八成的任务做完了”。

π0.7 还做过对照：10 位有经验的遥操作员在一台没练过的机器人上叠衬衫，进度 90.9%、成功率 80.6%；模型是 85.6% 和 80%。人类上陌生设备也会失手，这个参照很有意思。

## 换个没见过的环境，成绩还在吗？

π0.7 论文自己给了范围：见过的任务成功率常常超过 90%，没见过的任务或任务与机器人的新组合在 60% 到 80%。

他们还在训练里没出现过的 4 个厨房和 2 个卧室里测试，每项是 3 到 6 步的指令序列。论文也承认，数据又大又杂，很难彻底说清某个任务到底算不算“没见过”。

想自己找考场，有两个方向。BEHAVIOR-1K 收了 1000 种完整的家务活动；RoboCasa 的组合任务把开门、按按钮、拿放这些基本技能串起来。仿真怎么用见[仿真那一章](https://jracademy.ai/wiki/embodied-ai-guide/02-robot-simulation-sim2real)。

评测本身也常在仿真里做。Gemini Robotics 1.5 的开发过程中，超过 90% 的评测回合在仿真里跑，但报告也说最终质量仍要靠真机确认。

## 什么样的长任务现在值得一试？

假设你在做项目，想挑一个练手任务，可以先按这几条筛一筛：

适合先做的：

- 能拆成几步，每步做没做完一眼看得出来
- 抓错了能重来，比如收积木、摆碗碟
- 场地相对固定，旁边随时有人能叫停

先别碰的：

- 一步错就无法挽回，比如倒热油、搬易碎贵重物品
- 完成标准说不清，比如“把房间弄舒服一点”
- 需要在老人、小孩身边无人看管地运行

新手建议从两三步的任务起步。比如“拿起杯子，放进水槽”，跑稳了再加“打开水龙头”。一上来就挑战做饭，多半会收获一段很好笑但没法分析的视频。小任务跑稳的经验，后面接长任务时都用得上。

## 自己做评测，怎么记才有用？

只记“成了”或“没成”太浪费，就像考试只告诉你挂了，不告诉你错在哪题。给每个子步骤单独记一行：做到没有、重试了几次、错在指挥、判断还是手上。

这样跑上几十回合，你就知道该先修哪里。总是卡在“拿红薯”，那是手的问题；红薯还没放进去就去关炸锅，那是判断的问题。

报告结果时，把回合数、场景是否见过、能否重试、有没有人插手一起写上。别人看得懂，过两个月的你自己也看得懂。

还有一点：开跑前就把打分规则写死。看完结果再改规则，很容易不知不觉给自己放水，就像考完试才决定哪题算分。

## 看演示视频时该问什么？

一段丝滑的家务视频很上头，先深呼吸，再点开下面几个问题想一想。

<!-- figure:demo-questions -->
<div class="jrf" role="group" aria-label="看机器人视频，先问这五个问题"><p class="jrf-t">看机器人视频，先问这五个问题 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>一共试了几次，成功几次？</summary><div>一段视频只证明发生过一次。要看回合数和成功率。</div></details><details><summary>这个厨房、这些物品，训练时见过吗？</summary><div>见过和没见过的成绩可能差很多，要分开报告。</div></details><details><summary>中间有没有人插手或遥控？</summary><div>人工接管、口头一步步指挥，和全程自主是三回事。</div></details><details><summary>视频是原速、一镜到底吗？</summary><div>倍速和剪辑会藏起犹豫、重试和失败。</div></details><details><summary>给的是成功率还是进度分？</summary><div>进度分里包含做了一半的得分，读数会更高。</div></details></div><p class="jrf-c">先自己想为什么要问，再点开看</p></div>
<!-- /figure -->

厂商数字也一样要看场景。Google 称 Apollo 2 在奔驰产线的汽车零件拣配试点里成功率 96%。这是固定工位的概念验证，不能直接换算成“能在你家做家务”。

## 常见误区

**“视频里做完了整件事，所以它会做家务。”** 可能是很多次里的一次。

**“进度分 80 就是成功率 80%。”** 不是，进度分包含部分得分。

**“换个更大的模型就解决了。”** 规划、完成判断和动作都会出错，要分开查。

**“步骤多没关系，每步都很准。”** 回去看那笔 0.95 的账。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fembodied-ai-guide-03-long-horizon-robot-tasks)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，练练怎么把评测指标讲清楚会很有用。
- [机器人基础模型是什么](https://jracademy.ai/wiki/embodied-ai-guide/01-robot-foundation-models)
- [机器人为什么先在仿真里练](https://jracademy.ai/wiki/embodied-ai-guide/02-robot-simulation-sim2real)

今天就能做的：找一段机器人家务演示，拿上面的问题问一遍，看它答上了几个。

## 资料来源

- π0.7 论文（HTML 版）：https://arxiv.org/html/2604.15483v1
- Gemini Robotics 1.5 报告（HTML 版）：https://arxiv.org/html/2510.03342
- Google DeepMind 介绍 Gemini Robotics 2.5：https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/
- BEHAVIOR-1K：https://behavior.stanford.edu/
- RoboCasa：https://robocasa.ai/

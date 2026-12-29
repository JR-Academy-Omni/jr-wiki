---
title: "机器人基础模型是什么：具身智能为什么突然变快了"
wiki: "embodied-ai-guide"
order: 1
description: "机器人基础模型是用大量多样数据训练的通用控制模型，看画面、听指令、输出动作，再用少量数据适配到具体任务。本章讲清它的数据来源、快慢分工、跨机器人能力，以及不买硬件怎么上手。"
---

**快速回答**

机器人基础模型（robot foundation model）是一个“先广泛学、再针对性调”的通用控制模型：看着摄像头画面，听懂一句话指令，直接给出动作。它让做机器人从“每个动作单独编程”慢慢走向“一个模型学很多任务”。

- 主流做法叫 VLA（视觉-语言-动作模型）：输入图像和文字，输出机器人动作
- 数据来源很杂：机器人遥操作、人手持设备录的示范、第一视角人类视频、仿真
- 复杂任务常分两层：慢的负责想步骤，快的负责动手
- LeRobot、openpi、GR00T、OpenVLA 都能下载来试
- 第一步在仿真里跑就行，不用先买机器人

## 机器人基础模型到底是什么？

先想想老办法。假设你要让机械臂把桌上的杯子放进水槽，传统思路是工程师写好：杯子在哪、夹爪张多开、走哪条路线。换个马克杯、挪个位置，程序可能就懵了。

基础模型换了个思路。先用很多任务、很多场景、甚至很多种机器人的数据训练出一个“底子”，再拿少量你自己的数据微调（fine-tune，也就是在原模型上接着练一点）。

打个比方：老办法是给每道菜写一台专用炒菜机，新办法是招一个会做饭的人，来你家熟悉一下厨房就能开工。当然啦，这位“厨师”现在偶尔还会把盐当糖。

π0 的论文把这类东西称作通用机器人策略（generalist robot policy）。策略就是“看到什么、该做什么动作”的那套决策函数。

## VLA 是怎么从看一眼走到动手的？

VLA 是 vision-language-action 的缩写。2023 年的 RT-2 把动作也写成文字 token（模型处理的小单元），和自然语言放在一起训练，于是网上图文数据里学到的常识能带进机器人控制。

论文里有个很直观的现象：让它挑一个能临时当锤子的东西，它会选石头。

后来的路线各有变化。比如 π0 在预训练好的视觉语言模型上加了一种叫 flow matching 的动作生成方式。你暂时不用啃细节，记住这条主线就够了：

<!-- figure:vla-pipeline -->
<div class="jrf" role="group" aria-label="先广泛学，再拿少量自己的数据调"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">先广泛学，再拿少量自己的数据调</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>广泛预训练</b><span>多任务、多场景、多来源数据打底</span></li><li class="t-sky"><span class="jrf-n">2</span><b>针对性微调</b><span>用自己机器人和任务的示范接着练</span></li><li class="t-mint"><span class="jrf-n">3</span><b>看和听</b><span>摄像头画面加一句指令进模型</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>出动作</b><span>模型连续给出机器人该怎么动</span></li></ol><p class="jrf-c">从大量杂数据到你的机器人，中间隔着一步微调</p></div>
<!-- /figure -->

还有一类叫 WAM（world-action model），底座换成视频模型或世界模型，也就是先学“画面接下来会怎样”。它和 VLA 都属于机器人基础模型这个大家族。

创业公司 Embo 走的就是世界模型路线，打算先用海量互联网视频预训练，再用自家人形机器人的数据微调。这是它 2026 年 11 月公布的计划，成果还要等时间验证。

## 训练数据从哪里来？

大语言模型能读整个互联网，机器人没这么好命：网上没有现成的“关节该怎么动”。所以大家想了好几条路。

- **遥操作**：人远程控制机器人做任务，数据最贴近实战，但费时费钱
- **UMI 设备**：人拿着带摄像头的手持夹爪录示范，不需要真机器人
- **第一视角视频**：戴在头上的摄像头拍人干活，量大、便宜
- **仿真数据**：在虚拟环境里批量生成，细节见[仿真那一章](https://jracademy.ai/wiki/embodied-ai-guide/02-robot-simulation-sim2real)

几个公开的例子，感受一下量级。OpenVLA 用了 97 万条真实机器人示范。Xiaomi-Robotics-1 团队称用 UMI 设备收集了超过 10 万小时的真实操作轨迹。

一位 NVIDIA 研究者在个人综述里估算：2025 年 10 月以来公开发布的数据集约 20.2 万小时，其中大约 70% 是人类第一视角视频。

人的手和机器人的手长得不一样，这个落差叫 embodiment gap（本体差距），所以人类视频不能直接照抄。GR00T N1.7 的做法是让人和机器人共用一套“相对手部末端”的动作表示，预训练里放进了 2 万小时人类视频。

混着练也是一条路。π0.5 把多台机器人的数据、网页数据等放在一起训练，论文称能在全新的家里打扫厨房或卧室。

失败数据也有用。π0.7 的论文说，他们的训练方式能吃下示范、不够好的自主运行数据（包括失败）和非机器人来源的数据。π*0.6 则更进一步，让模型在真实部署中用强化学习（靠奖励反馈改进）接着练。

## 为什么要分快慢两套系统？

让机器人“收拾厨房”，里面既有“先干什么后干什么”的思考，也有“手指现在该松一点”的反应。这两件事节奏差太多了。

所以很多系统借用了心理学里的说法：System 2 是慢的高层规划者，拆任务、记进度；System 1 是快的底层策略，连续输出动作。像开车，导航负责说下个路口右转，手脚负责别蹭到路边。

<!-- figure:two-systems -->
<div class="jrf" role="group" aria-label="慢的想步骤，快的管动手"><p class="jrf-t">慢的想步骤，快的管动手</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">你</i><u aria-label="发给">→</u><i class="t-sky">慢系统</i></span><span>把杯子放进水槽</span></li><li><span class="jrf-who"><i class="t-sky">慢系统</i><u aria-label="发给">→</u><i class="t-mint">快系统</i></span><span>子任务一：拿起杯子</span></li><li><span class="jrf-who"><i class="t-mint">快系统</i><u aria-label="发给">→</u><i class="t-sunshine">机器人</i></span><span>连续输出手臂和夹爪动作</span></li><li><span class="jrf-who"><i class="t-sunshine">机器人</i><u aria-label="发给">→</u><i class="t-sky">慢系统</i></span><span>画面显示杯子已拿起</span></li><li><span class="jrf-who"><i class="t-sky">慢系统</i><u aria-label="发给">→</u><i class="t-mint">快系统</i></span><span>子任务二：放进水槽</span></li></ol><p class="jrf-c">以“把杯子放进水槽”为例，从上往下看</p></div>
<!-- /figure -->

现实例子：Google DeepMind 介绍 Gemini Robotics 2.5 时说，在汽车零件分拣试点里，推理模型 Gemini Robotics ER 盯着流程，动作模型控制手和手臂。π0.7 也可以由一个高层视觉语言模型给底层 VLA 派子任务。

要不要一直分两层？研究界还在争：也有人赌将来一个够快的大模型能全包。长任务里的规划和记忆，我们放在[长时间任务那一章](https://jracademy.ai/wiki/embodied-ai-guide/03-long-horizon-robot-tasks)细聊。

## 换一台机器人还能用吗？

“本体”（embodiment）指机器人的身体：几条手臂、什么夹爪、关节怎么排。跨本体泛化，就是同一个模型换个身体还能干活。

进展是有的。Gemini Robotics 1.5 的报告提出 Motion Transfer 机制，从多种机器人的混合数据里学习。π0.7 的论文报告了零样本（没专门练过就上）的跨本体泛化，比如让一台机器人叠它没见过这项任务的衣服。

厂商宣传里也常见这个卖点。比如 Light Origins 在 2026 年 12 月的新闻稿里说，LightManip-0 无需针对新平台微调就能在不同双臂机器人上工作。这是公司自己的测试，而且新硬件仍要做接口配置和标定。

现实一点看：GR00T 的每条推理和微调命令都要指定 embodiment tag，告诉模型当前这副身体的状态和动作长什么样。openpi 的文档更坦白，说 π0 在你的平台上可能行、也可能不行。

## 具身智能为什么突然变快了？

具身智能就是“有身体、能在物理世界里行动的 AI”。快，是几件事凑到了一起。

- **底座现成了**：预训练好的视觉语言模型和视频模型，带来了现成的常识
- **数据路子宽了**：手持设备和人类视频，让数据不再只靠真机器人
- **代码和权重开放了**：更多人能在别人的基础上接着做
- **通用大模型来帮忙**：Google 称 Gemini 4 Argon 能生成仿真练习、建数字孪生，加速了他们的研发

热度有个旁证：那篇综述统计，过去 12 个月 arXiv 上的 VLA 论文从 464 篇涨到 2,026 篇（分别截至 2025 年 10 月和 2026 年 10 月）。

成绩单也在刷新，但要看清是谁打的分。Google 称 Apptronik 的 Apollo 2 人形机器人在奔驰产线的概念验证中，拣装汽车零件成功率达 96%。小米团队称在 RoboCasa365 仿真基准上拿到 57.4%，此前最好是 46.6%。

两个数字任务完全不同，不能放一起比。一个是特定工位的试点，一个是仿真考场。

## 现在能上手哪些开源项目？

不用等实验室邀请，点开下面看看哪个适合你。

<!-- figure:open-tools -->
<div class="jrf" role="group" aria-label="四个开源入口，门槛各不一样"><p class="jrf-t">四个开源入口，门槛各不一样 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-eag01-open-tools" id="jrf-eag01-open-tools-1" checked><label for="jrf-eag01-open-tools-1">LeRobot</label><input type="radio" name="jrf-eag01-open-tools" id="jrf-eag01-open-tools-2"><label for="jrf-eag01-open-tools-2">openpi</label><input type="radio" name="jrf-eag01-open-tools" id="jrf-eag01-open-tools-3"><label for="jrf-eag01-open-tools-3">GR00T</label><input type="radio" name="jrf-eag01-open-tools" id="jrf-eag01-open-tools-4"><label for="jrf-eag01-open-tools-4">OpenVLA</label><div class="t-coral"><b>最适合入门</b><span>Hugging Face 的 PyTorch 机器人库。</span><ul><li>数据集、模型、工具一套</li><li>支持 LIBERO、MetaWorld 仿真评测</li><li>也支持 SO101 等低成本机械臂</li></ul></div><div class="t-sky"><b>π0 系列</b><span>Physical Intelligence 开源的模型和代码。</span><ul><li>推理需超过 8 GB 显存</li><li>LoRA 微调超过 22.5 GB</li><li>官方只测过 Ubuntu 22.04</li></ul></div><div class="t-mint"><b>面向人形机器人</b><span>NVIDIA 的开放 VLA，当前 README 是 N1.7。</span><ul><li>推理需 16 GB 以上显存</li><li>微调建议 40 GB 以上</li><li>代码和权重两份许可</li></ul></div><div class="t-sunshine"><b>经典开源 VLA</b><span>7B 参数，论文发布于 2024 年。</span><ul><li>放出权重、微调笔记和代码</li><li>论文称可在消费级显卡上做低秩微调</li></ul></div></div><p class="jrf-c">点开切换；显存数字来自各项目官方说明</p></div>
<!-- /figure -->

零基础建议从 LeRobot 开始，在仿真里评测一个现成模型。下面是官方 README 里的命令，运行前按安装文档补齐仿真需要的依赖：

```bash
pip install lerobot

lerobot-eval \
  --policy.path=lerobot/pi0_libero_finetuned \
  --env.type=libero \
  --env.task=libero_object \
  --eval.n_episodes=10
```

它会在 LIBERO（一套桌面操作仿真考题）上跑 10 回合。跑通后换个任务、看看失败的画面，你对这类模型的脾气就有数了。本地显卡不够，可以先读[开放模型本地部署](https://jracademy.ai/learn/ai-engineer/open-weight-models-local-deploy)，理清显存这笔账。

## 什么时候该用，什么时候别用？

适合考虑的情况：

- 任务种类多、物品和摆放经常变
- 你能接受偶尔失败，并且有人或程序兜底
- 你有条件采几批自己的示范数据来微调

先别急着用的情况：

- 动作固定、环境固定的工位，传统编程和规划更简单可控
- 出错会伤人或损坏贵重东西，又没有独立的安全保护
- 没有硬件也没有数据，却指望下载权重就能直接干活

## 常见误区

**“基础模型下载下来就能用在我的机器人上。”** 多数时候要微调，还要配好相机、动作格式和控制器。

**“演示视频里做到了，就是会了。”** 要问测了多少次、场景换没换、有没有剪辑和倍速。

**“开源就能随便商用。”** 代码和权重可能是两份许可。比如 GR00T 的代码是 Apache 2.0，权重走 NVIDIA Open Model License，用之前两份都读。

**“仿真分数高，真机一定好。”** 摩擦、光线、延迟都会让成绩打折。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fembodied-ai-guide-01-robot-foundation-models)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，看看自己离做这类项目还缺哪几块。
- [机器人为什么先在仿真里练](https://jracademy.ai/wiki/embodied-ai-guide/02-robot-simulation-sim2real)
- [机器人能做完一整件家务吗](https://jracademy.ai/wiki/embodied-ai-guide/03-long-horizon-robot-tasks)

今天能做的一件小事：打开 LeRobot 仓库，读一遍 Quick Start。

## 资料来源

- RT-2 论文：https://arxiv.org/abs/2307.15818
- OpenVLA 论文：https://arxiv.org/abs/2406.09246
- π0 论文：https://arxiv.org/abs/2410.24164
- π0.5 论文：https://arxiv.org/abs/2504.16054
- π*0.6 论文：https://arxiv.org/abs/2511.14759
- π0.7 论文：https://arxiv.org/abs/2604.15483
- Gemini Robotics 1.5 报告：https://arxiv.org/abs/2510.03342
- Google DeepMind 介绍 Gemini Robotics 2.5：https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/
- Isaac GR00T README：https://github.com/NVIDIA/Isaac-GR00T
- openpi README：https://github.com/Physical-Intelligence/openpi
- LeRobot README：https://github.com/huggingface/lerobot
- Xiaomi-Robotics-1 论文：https://arxiv.org/abs/2607.15330
- State of Robot VLA/WAM Research at ICLR 2027：https://research.nvidia.com/labs/srl/projects/vla-iclr-2027/
- LightManip-0 新闻稿：https://en.prnasia.com/story/archive/5126481_CN26481_0
- Introducing Embo：https://embo.com/introducing-embo

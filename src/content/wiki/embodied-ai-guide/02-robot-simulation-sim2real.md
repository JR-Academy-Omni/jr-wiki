---
title: "机器人为什么先在仿真里练：sim-to-real、域随机化和常见落差"
wiki: "embodied-ai-guide"
order: 2
description: "仿真练机器人便宜、安全、能反复重来，但虚拟世界和现实总有落差。本章讲清 sim-to-real 是什么、落差从哪来、域随机化怎么补，Isaac Lab、RoboCasa、BEHAVIOR-1K 各干什么。"
---

**快速回答**

机器人先在仿真里练，是因为虚拟世界里摔了不用赔、能批量重来、数据可以自动生成。难点是从仿真搬到现实（sim-to-real）时成绩常常打折，要靠域随机化、真实数据微调和真机测试一起补。

- 仿真适合大量试错、生成数据和可重复的打分
- 落差主要来自画面、物理参数和时间延迟
- 域随机化：故意把仿真搞得花样百出，让现实只算“又一种变化”
- Isaac Lab 偏训练框架，RoboCasa 和 BEHAVIOR-1K 偏家务场景和任务
- 视频世界模型能辅助评测，但还替代不了真机

## 为什么不直接拿真机器人练？

假设你要教机械臂把杯子从桌上放进水槽。用真机练，每失败一次都要有人把杯子捡回来摆好；杯子碎了还得买新的。

仿真就像游戏里的训练场：重置只要一瞬间，可以同时开很多个，想要夜晚、想要杂乱的台面，改参数就行。

- **便宜**：大量重复练习交给电脑跑
- **安全**：撞墙、摔东西都没有后果
- **数据多**：示范轨迹可以用程序批量扩充
- **公平打分**：同一套场景，不同模型能反复对比

数据这条很实在。RoboCasa365 除了 600 多小时人类示范，还提供 1600 多小时自动合成的示范数据。

## sim-to-real 是什么？落差从哪来？

sim-to-real 就是把在仿真里学到的本事搬到真机上。两边不一样的部分，论文里叫 reality gap（现实差距）。

学车的朋友应该懂：驾校场地里倒库丝滑，一上街就手忙脚乱。场地没错，只是街上多了太多场地里没有的东西。

<!-- figure:reality-gap -->
<div class="jrf" role="group" aria-label="现实差距不只是画面不像"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">现实差距不只是画面不像</p><div class="jrf-cards"><div class="t-coral"><b>看起来不同</b><span>相机里的世界</span><ul><li>光线和反光</li><li>材质和纹理</li><li>遮挡和杂物</li></ul></div><div class="t-sky"><b>摸起来不同</b><span>接触和物理参数</span><ul><li>摩擦力</li><li>重量和惯量</li><li>软物体变形</li></ul></div><div class="t-mint"><b>节奏不同</b><span>时间上的偏差</span><ul><li>相机和电机延迟</li><li>控制频率</li><li>动作执行误差</li></ul></div></div><p class="jrf-c">三类常见落差，排查真机失败时可以逐项对照</p></div>
<!-- /figure -->

画面差距最直观。摩擦和延迟更阴险：杯壁有水、夹爪垫磨旧了，手感就变；真机从看到画面到电机动起来有时间差，仿真里如果默认“瞬间响应”，策略就会慢半拍。

连做考题的人也会在物理参数上踩坑。2026 年 11 月，有社区审查指出 RoboDojo 这套仿真基准存在物理配置不一致和打分捷径，团队随后修正了抓握力、惯量等问题。

## 域随机化是怎么补落差的？

直觉上应该把仿真做得越像越好。域随机化（domain randomization）走了另一条路：把纹理、光照这些东西乱换，让模型没法依赖任何一个固定细节。

2017 年的经典论文是这么说的：只要仿真里的变化足够多，现实世界在模型眼里可能只是又一种变化。

他们只用仿真里“花里胡哨、一点不真实”的随机纹理图片，训练出的真实物体定位器精度达到 1.5 厘米，还能扛住干扰物和部分遮挡，并用它完成了杂乱环境里的抓取。

注意范围：这个实验做的是视觉上的物体定位，不代表随便乱换就能解决所有操作问题。

<!-- figure:randomize-list -->
<div class="jrf" role="group" aria-label="做域随机化前，先想清楚换什么"><p class="jrf-t">做域随机化前，先想清楚换什么 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-eag02-randomize-list-1"><label for="jrf-eag02-randomize-list-1">换桌面、墙面和物体的纹理</label></div><div><input type="checkbox" id="jrf-eag02-randomize-list-2"><label for="jrf-eag02-randomize-list-2">换光照方向和亮度</label></div><div><input type="checkbox" id="jrf-eag02-randomize-list-3"><label for="jrf-eag02-randomize-list-3">挪相机位置和角度</label></div><div><input type="checkbox" id="jrf-eag02-randomize-list-4"><label for="jrf-eag02-randomize-list-4">改物体摆放，加干扰物</label></div><div><input type="checkbox" id="jrf-eag02-randomize-list-5"><label for="jrf-eag02-randomize-list-5">围绕实测值调摩擦和重量</label></div><div><input type="checkbox" id="jrf-eag02-randomize-list-6"><label for="jrf-eag02-randomize-list-6">给观测和动作加一点随机延迟</label></div><div><input type="checkbox" id="jrf-eag02-randomize-list-7"><label for="jrf-eag02-randomize-list-7">留一组没见过的场景专门考试</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">勾一勾，漏掉的项往往就是真机上出问题的地方</p></div>
<!-- /figure -->

随机化也不是越猛越好。范围大到现实里根本不会出现，模型学得更费劲，动作可能变得畏手畏脚。比较稳的做法是先量一量现实，再围着实测值放宽。

RoboCasa 就用文生图模型做了大量纹理，作为一种贴近现实的域随机化来增加画面多样性。

## 仿真数据加少量真实数据，为什么常一起用？

仿真提供量，真实数据负责“校准手感”。就像先刷题库打基础，考前再做几套真题适应风格。

一个常见配方：

1. 用现成的预训练模型打底
2. 在仿真里大量练习、生成数据
3. 在自己的真机上录一批示范做微调
4. 真机测试，专门收集失败场景，再回头补

Google DeepMind 介绍 Gemini Robotics 2.5 时也提到类似思路：从真实相机画面建数字孪生（现实场景的虚拟副本），生成大量仿真练习，再配合真实示范，让机器人更快适应新场景和新物品。这是厂商自己的介绍。

GR00T 的官方流程也是先开环评测（拿录好的数据对答案），再进仿真或真机。模型本身的来历见[机器人基础模型那一章](https://jracademy.ai/wiki/embodied-ai-guide/01-robot-foundation-models)。

## Isaac Lab、RoboCasa、BEHAVIOR-1K 各干什么？

三个名字常一起出现，其实分工不同。点开对比一下。

<!-- figure:sim-tools -->
<div class="jrf" role="group" aria-label="训练框架、厨房场景、家务考卷各管一段"><p class="jrf-t">训练框架、厨房场景、家务考卷各管一段 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-eag02-sim-tools" id="jrf-eag02-sim-tools-1" checked><label for="jrf-eag02-sim-tools-1">Isaac Lab</label><input type="radio" name="jrf-eag02-sim-tools" id="jrf-eag02-sim-tools-2"><label for="jrf-eag02-sim-tools-2">RoboCasa</label><input type="radio" name="jrf-eag02-sim-tools" id="jrf-eag02-sim-tools-3"><label for="jrf-eag02-sim-tools-3">BEHAVIOR</label><div class="t-coral"><b>训练框架</b><span>GPU 加速的开源机器人学习框架。</span><ul><li>强化学习、模仿学习、微调</li><li>相机、激光雷达、接触传感器</li><li>30 多个现成环境</li></ul><em>部分流程需要 Isaac Sim</em></div><div class="t-sky"><b>以厨房为主</b><span>RoboCasa365 是它的最新版本。</span><ul><li>365 个日常任务</li><li>2500 个厨房环境</li><li>支持 Diffusion Policy、π₀、GR00T 等</li></ul></div><div class="t-mint"><b>完整家务</b><span>BEHAVIOR-1K 仿真基准。</span><ul><li>1000 种家务活动</li><li>50 个可交互场景</li><li>10000 多件物品</li></ul><em>活动清单来自对人们需求的调查</em></div></div><p class="jrf-c">点开切换；数字来自各项目官方页面</p></div>
<!-- /figure -->

选法很简单：想自己训练走路或操作策略，看 Isaac Lab；想研究厨房里的操作，看 RoboCasa；想挑战一整件家务那么长的任务，看 BEHAVIOR-1K。

这三样也能搭着用：框架管“怎么练”，场景和任务管“练什么、考什么”。先想清楚你缺哪一块，再决定装哪个。

长任务为什么难，单独放在[能不能做完一整件家务](https://jracademy.ai/wiki/embodied-ai-guide/03-long-horizon-robot-tasks)里讲。

## 视频模型和世界模型能当仿真器吗？

世界模型就是能预测“做了这个动作，画面接下来会怎样”的模型。它不用人手工搭场景，这是它吸引人的地方。

NVIDIA 的 Cosmos-Predict2.5 是一例，它用视频形式预测世界的未来状态，其中有按动作条件生成的机器人版本。官方仓库现在建议用户迁移到更新的 Cosmos 3。

评测方面，Google DeepMind 的研究用 Veo 视频模型搭了一套评测系统。他们用 1600 多次真机实验做验证：8 个策略版本、5 个双臂任务，系统能预测不同策略的相对优劣。

“相对优劣”很关键，意思是能帮你排名次，不等于能告诉你真机成功率是多少。一篇 NVIDIA 研究者的个人综述也认为，学出来的视频仿真器目前太慢、长时间推演容易“编画面”，还换不掉物理引擎。

## 一上真机就变笨，先查什么？

别急着重新训练。假设仿真里放杯子很稳，真机上总是抓偏，可以一层层排查：

- **看画面**：把真机相机图和仿真渲染图并排放，视角、裁剪、颜色对得上吗
- **回放动作**：把仿真里成功的动作在真机上慢速重放，偏了多半是标定或物理参数的事
- **量时间**：记录从拍照到动作发出花了多久，再把同样的延迟加进仿真
- **查格式**：单位、坐标系、关节顺序一致吗

每次只改一个地方，改完用同一组场景重测。一口气改五样，就算变好了也不知道是谁的功劳，跟做饭乱加调料一个道理。

## 想自己动手，路线怎么走？

零硬件也能开始，按这个顺序来：

1. **先评测现成模型**：用 LeRobot 的 `lerobot-eval` 在 LIBERO 或 MetaWorld 上跑几回合，看看失败长什么样
2. **再训一个小任务**：打开 Isaac Lab 的 `notebooks/`，里面有训练行走策略的示例
3. **换场景考一考**：改纹理、光照、物品位置，记录成功率掉了多少
4. **最后才上真机**：从低成本机械臂开始，限速、清空周围、手边留急停

第 3 步特别值得做。亲眼看到分数掉下来，比读十篇文章都管用。

## 常见误区

**“画面做得够逼真，就没有落差了。”** 画面只是一部分，接触、摩擦和延迟同样要命。

**“仿真里成绩很好，真机也差不多。”** 换了环境就要重新测，仿真分数只是入场券。

**“开源仿真框架里什么都能随便商用。”** Isaac Lab 框架是 BSD-3 许可，但依赖 Isaac Sim 的部分流程包含专有许可组件，素材也要分开看。

**“有了世界模型，就不用物理仿真和真机了。”** 现有证据只支持把它当补充。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fembodied-ai-guide-02-robot-simulation-sim2real)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，方便你判断从哪块补起。
- [机器人基础模型是什么](https://jracademy.ai/wiki/embodied-ai-guide/01-robot-foundation-models)
- [机器人能做完一整件家务吗](https://jracademy.ai/wiki/embodied-ai-guide/03-long-horizon-robot-tasks)

今天就能做的：挑一个任务，写下三样在仿真和现实里可能不一样的东西。

## 资料来源

- Domain Randomization 论文：https://arxiv.org/abs/1703.06907
- Isaac Lab README：https://github.com/isaac-sim/IsaacLab
- RoboCasa：https://robocasa.ai/
- BEHAVIOR-1K：https://behavior.stanford.edu/
- Cosmos-Predict2.5 README：https://github.com/nvidia-cosmos/cosmos-predict2.5
- Evaluating Gemini Robotics Policies in a Veo World Simulator：https://arxiv.org/abs/2512.10675
- LeRobot README：https://github.com/huggingface/lerobot
- Isaac GR00T README：https://github.com/NVIDIA/Isaac-GR00T
- Google DeepMind 介绍 Gemini Robotics 2.5：https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/
- State of Robot VLA/WAM Research at ICLR 2027：https://research.nvidia.com/labs/srl/projects/vla-iclr-2027/

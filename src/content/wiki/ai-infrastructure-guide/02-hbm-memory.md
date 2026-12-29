---
title: "HBM 是什么：AI 芯片为什么总卡在内存上"
wiki: "ai-infrastructure-guide"
order: 2
description: "HBM 是高带宽内存，把多层内存芯片叠起来、放在处理器旁边，用很宽的接口传数据。大模型生成文字要反复读取权重，算得再快，数据搬不过来也只能等，所以常卡在内存带宽上。"
---

**快速回答**

HBM（High Bandwidth Memory，高带宽内存）是把多层内存芯片垂直叠在一起，紧挨着处理器放，用很宽的接口传数据。大模型生成文字时要不停读取海量权重，计算单元常常在等数据，所以内存带宽经常是瓶颈。

- 容量决定装不装得下，带宽决定喂得快不快
- HBM 靠“叠高”和“加宽”同时解决这两件事
- 生成文字时一次只处理很少请求，最容易卡带宽
- 量化（用更少字节存每个数）能同时省空间、省搬运

## HBM 到底是什么？

先说权重：模型训练完学到的那一大堆数字。回答任何问题，芯片都得用到它们。它们平时就住在内存里。

HBM 是其中一种特别的内存。Micron 的说法是，把很薄的 DRAM（最常见的那类内存）芯片层层叠起来，再用几千个硅通孔连接。硅通孔可以理解成贯穿楼层的小电梯。

SK hynix 的 HBM4E 就是个例子：8 层版本叠了八颗 32Gb 的 DRAM 芯片，合计 32GB。叠好的一摞叫一个堆栈（stack）。

打个比方：普通内存像郊区的大仓库，HBM 像灶台旁边的多层货架，离得近，还能很多层同时出货。

为什么要费这么大劲叠起来？因为处理器旁边的地方有限。往高处叠，同样的占地能放下更多容量；接口做宽，同一时间能走的数据更多。Micron 提到，HBM4 的总线宽度是对比对象 HBM3E 的两倍。

代价是难造。要叠得准、连得通，还得逐片测试，通过的才能进下一步。HBM 因此是比较难生产的内存品类。

名字里的“高带宽”就是它的卖点。芯片做计算之前，数据得先从 HBM 里搬出来，算完的结果再写回去。这条路有多宽，直接决定计算单元能不能一直有活干。

## 容量和带宽有什么区别？

这两个词总被混着说，其实是两回事。容量是能放多少数据，带宽是每秒能搬多少数据。

水桶装 40 升，是容量；水龙头每秒出多少水，是带宽。桶再大，龙头细，接满照样慢。

以 Micron 的 HBM4 为例，一个 12 层堆栈容量 36GB，带宽超过 2.8 TB/s。容量和上一代一样，带宽是 HBM3E 的两倍多。所以“容量没变”和“快了很多”可以同时成立。

<!-- figure:capacity-vs-bandwidth -->
<div class="jrf" role="group" aria-label="容量管装得下，带宽管喂得快"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">容量管装得下，带宽管喂得快</p><div class="jrf-cards"><div class="t-coral"><b>容量</b><span>能放多少数据</span><ul><li>一摞 36GB</li><li>决定模型装不装得下</li></ul></div><div class="t-sky"><b>带宽</b><span>每秒能搬多少数据</span><ul><li>一摞超过 2.8 TB/s</li><li>决定计算单元要不要干等</li></ul></div></div><p class="jrf-c">数字以 Micron HBM4 的 12 层堆栈为例。</p></div>
<!-- /figure -->

容量这边也在变。SK hynix 原本在推 12 层 48GB 的 HBM4E 样品，量产时先上了 8 层 32GB 版本，理由是客户对容量和层数的需求在变化。可见不是层数越多越好，要看系统怎么搭配。

所以挑硬件时别只问“多少 GB”。更完整的问法是：我的模型占多少，对话还要留多少，这些数据每秒能读几遍。三个答案合起来，才大致知道用起来顺不顺手。

## 为什么大模型推理总卡在带宽上？

推理就是拿训练好的模型生成回答。大模型是一小块一小块（token，大致理解成词或字的片段）往外吐的，每吐一个，都要让数据过一遍模型的权重。

做个假设的简化算术。假设权重是 40GB，内存带宽是 4TB/s，单纯把权重读一遍就要 40 ÷ 4000 = 0.01 秒。

也就是说，只有一个请求时，按这个算法每秒最多约 100 个 token，不管算得多快。这里故意忽略了计算时间、缓存、批处理和各种开销，只是让你感受量级，不能当成实测速度。

<!-- figure:token-steps -->
<div class="jrf" role="group" aria-label="每生成一个 token，都要把权重过一遍"><p class="jrf-t">每生成一个 token，都要把权重过一遍</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>读权重</b><span>40GB 从内存搬出，约 0.01 秒</span></li><li class="t-sky"><span class="jrf-n">2</span><b>做计算</b><span>矩阵乘法得出下一个 token</span></li><li class="t-mint"><span class="jrf-n">3</span><b>记笔记</b><span>更新 KV cache</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>再来一遍</b><span>单个请求时，每秒最多约 100 次</span></li></ol><p class="jrf-c">假设权重 40GB、带宽 4TB/s 的简化算法，不是实测。</p></div>
<!-- /figure -->

这就是那个经典场面：几千个厨师站在灶台前，等一辆送菜的小推车。

换成真实芯片的带宽也能算一算。H100 约 3.35TB/s，读 40GB 约 0.012 秒；B200 约 8TB/s，约 0.005 秒。这仍然是理想化的下限，实际通常拿不满标称带宽。

## 什么时候卡算力，什么时候卡带宽？

看“每搬一个字节的数据，要做多少次计算”。这个比值叫算术强度。比值低，时间花在搬数据上；比值高，时间花在计算上。

How to Scale Your Model 这本书给了个经验值：用 bf16 格式做矩阵乘法时，在多数 TPU 上，一次一起处理的 token 要超过约 240 个，才轮到算力成为瓶颈；GPU 上大约接近 300。

所以服务商喜欢把很多人的请求拼在一起处理（批处理）：权重读一次，大家共用。你一个人在本地跑模型，就享受不到这份“拼单”红利。

除了权重，还有 KV cache，就是模型为已经看过的内容记的笔记。对话越长，笔记越厚，同样要占内存、吃带宽。

所以看到“这颗芯片每秒能算多少”时，顺手问一句：我这个任务，它喂得饱吗？训练时批量大，常常能把计算单元用满；一对一聊天这种场景，更可能是带宽说了算。

## 怎么缓解内存瓶颈？

办法大致分三类。

第一类是让数据变小。bf16 每个参数占 2 字节，int8 占 1 字节。上面假设的 40GB 权重如果从 bf16 换成 int8，大约变成 20GB，读一遍的时间也跟着减半。代价是精度可能受影响，要用自己的任务验一下。

第二类是让数据离计算更近。TPU 上有一块很小但很快的片上内存 VMEM。以 TPU7x 为例，它每颗芯片有 128 MiB，而 HBM 有 192 GiB；VMEM 带宽约是 HBM 的 7 倍。快的地方小，大的地方慢，这是老规律。

第三类是把内存做得更强。SK hynix 在 2026 年 12 月宣布 HBM4E 开始量产，称每个引脚速度超过 16Gbps，能效比上一代 HBM4 提升 20% 以上。这是厂商自己的数据。

芯片的整体结构差异，见 [GPU、TPU、Trainium 有什么区别](https://jracademy.ai/wiki/ai-infrastructure-guide/01-gpu-tpu-trainium)。

## 普通人跑模型要怎么用上这些知识？

假设你想在一张显卡上跑一个开放模型做学习助手。按这个顺序想：

1. 先算装不装得下：权重大小加上给对话留的空间
2. 装不下就换更小的模型，或用量化版本
3. 装得下但慢，看看显卡的内存带宽
4. 长对话越聊越吃力，留意 KV cache 占了多少

显存不够时，可以把一部分数据挪到主机的普通内存里。能跑起来，但搬运要走更窄的路。以 TPU v4 为例，主机和芯片内存之间的 PCIe 通道每个方向 16GB/s，比 HBM 慢将近 100 倍。显卡机器具体差多少要看硬件，方向是一样的：出了高速内存，速度会掉很多。

比如学习助手要陪你刷一晚上题。刚开始回答挺快，聊了很久之后变慢、甚至报内存不足，可以先试试开新对话，或者缩短带进去的历史内容。做法很土，但针对的正是那本越记越厚的笔记。

动手部分可以看[开放模型本地部署](https://jracademy.ai/learn/ai-engineer/open-weight-models-local-deploy)。

<!-- figure:memory-check -->
<div class="jrf" role="group" aria-label="先猜一猜：瓶颈在哪里"><p class="jrf-t">先猜一猜：瓶颈在哪里 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>模型加载时就报内存不足，缺的是什么？</summary><div>容量。换小一点的模型，或用量化版本。</div></details><details><summary>装得下，但单人聊天出字很慢，先查什么？</summary><div>内存带宽，以及是否有数据被挤到了普通内存。</div></details><details><summary>同一份权重读 40GB，带宽从 4TB/s 变 8TB/s，读一遍要多久？</summary><div>40 ÷ 8000 = 0.005 秒。这只是读取时间。</div></details></div><p class="jrf-c">想好答案再点开。</p></div>
<!-- /figure -->

看完上面这些，下次读硬件规格表可以这样读：先找内存容量，再找内存带宽，最后才看算力。两个数字一除，就知道把整块内存读一遍要多久，快慢有了直觉。比如一摞 36GB、2.8 TB/s 的 HBM4，理论上大约 13 毫秒读完。

## 常见误区

**“显存够大就一定快。”** 够大只说明装得下。

**“芯片算力翻倍，回答速度也翻倍。”** 如果卡在带宽上，多出来的算力只是多了几个等菜的厨师。

**“HBM 和普通内存只是名字不同。”** 结构不一样，叠层加宽接口，制造难度也更高。

**“量化只为省空间。”** 要读的字节少了，搬运时间也会跟着降。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-infrastructure-guide-02-hbm-memory)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，看看推理性能这类问题你能不能讲清楚。
- [GPU、TPU、Trainium 有什么区别](https://jracademy.ai/wiki/ai-infrastructure-guide/01-gpu-tpu-trainium)

## 资料来源

- SK hynix：HBM4E 量产公告：https://news.skhynix.com/en/mass-production-hbm4e/
- Micron：HBM4 产品页：https://www.micron.com/products/memory/hbm/hbm4
- How to Scale Your Model：Rooflines：https://jax-ml.github.io/scaling-book/roofline/
- How to Scale Your Model：TPU：https://jax-ml.github.io/scaling-book/tpus/
- How to Scale Your Model：GPU：https://jax-ml.github.io/scaling-book/gpus/

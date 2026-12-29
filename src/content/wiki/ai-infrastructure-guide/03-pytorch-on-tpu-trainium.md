---
title: "PyTorch 代码能换到 TPU、Trainium 上跑吗：TorchTPU 和 TorchNeuron"
wiki: "ai-infrastructure-guide"
order: 3
description: "很多标准 PyTorch 代码可以换：TorchTPU 改成 tpu 设备，TorchNeuron 改成 neuron 设备。但能跑不等于跑得好，自定义 CUDA 算子、动态形状、数值精度和成本都要单独验证。"
---

**快速回答**

不少标准 PyTorch 代码可以换过去：在 TPU 上用 TorchTPU，在 AWS Trainium 上用 TorchNeuron，主要改动是换设备名。但“跑得起来”和“跑得快、结果对、账单划算”是三件事，迁移前要逐项验证。

- TorchTPU：`.to("cuda")` 改成 `.to("tpu")`
- TorchNeuron：`.to('neuron')`，官方文档标注目前是 Beta
- 难点多在自定义 CUDA 算子、动态形状、精度和调试习惯
- 代码能换，不代表值得换

## 换芯片为什么这么难？

因为你用的从来不只是一块硬件。NVIDIA 这边有 CUDA，它是一整套开发环境：GPU 加速库、调试和性能分析工具、C++ 编译器、运行时库。很多项目依赖它而不自知。

打个比方，换芯片像换厨房。灶台能点火只是第一步，你的专用刀具、熟悉的调料位置、定时器的脾气，全得重新适应。

其他厂商也在补这套东西。比如 AMD 的 ROCm 是开放的 GPU 计算软件栈，包含运行时、编译器和数学库，生态里有支持它的 PyTorch。芯片层面的差别，可以先看 [GPU、TPU、Trainium 有什么区别](https://jracademy.ai/wiki/ai-infrastructure-guide/01-gpu-tpu-trainium)。

所以“能不能换”要拆开问：框架认不认这颗芯片？你用到的算子有没有实现？出了问题有没有顺手的工具查？三个都过了，才算真的能换。

<!-- figure:stack-layers -->
<div class="jrf" role="group" aria-label="换芯片，换的是一整层层软件"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">换芯片，换的是一整层层软件</p><ol class="jrf-layers"><li class="t-coral"><b>你的代码</b><span>模型定义和训练循环</span><em>多数可保留</em></li><li class="t-sky"><b>PyTorch</b><span>张量、算子和分布式接口</span><em>共同语言</em></li><li class="t-mint"><b>后端</b><span>CUDA、TorchTPU 或 TorchNeuron</span><em>要换</em></li><li class="t-sunshine"><b>算子与工具</b><span>自定义内核、性能分析、调试</span><em>最费工</em></li><li class="t-bubblegum"><b>芯片</b><span>GPU、TPU 或 Trainium</span><em>硬件</em></li></ol><p class="jrf-c">从上往下看：越靠下，越跟具体芯片绑在一起。</p></div>
<!-- /figure -->

动手前花半小时列一张依赖清单很值：项目里装了哪些带 GPU 加速的库，有没有自己编译的扩展，代码里哪些地方写死了 `cuda`。写死设备名的地方，可以先改成一个变量，以后换哪边都省事。

## TorchTPU 是什么，怎么写？

TorchTPU 是 Google 和 Meta 合作的开源项目，给 TPU 做原生的 PyTorch 后端。后端就是框架和芯片之间那层翻译。Google Cloud 在 2026 年 10 月宣布它开源，PyTorch 博客说它仍在积极开发中，也已用于部分大客户的生产训练和推理。

装好 TorchTPU 的 TPU 机器上，导入 PyTorch 时它会自动加载。官方给的改法是换设备名，编译时指定后端：

```python
device = torch.device("tpu")
model = model.to(device)
compiled_model = torch.compile(model, backend="tpu")
```

多卡训练时，进程组后端从 `nccl` 换成 `tpu_dist`。它支持 eager（写一行跑一行，方便调试）和 `torch.compile`（先把整张计算图编译好再跑）。

TorchTPU 还多了一种叫 DeferAndFuse 的 eager 模式：先攒几个操作，合成大块再执行。官方博客称它可以比逐个执行快 50% 或更多，还能降低内存峰值。这是项目方自己的数据。

Hugging Face 生态这边，Google Cloud 称在 Transformers v5 里传 `device_map="tpu"` 就能把模型部署到 TPU。推理引擎方面也提到了 vLLM 和 SGLang。

## 它和以前的 PyTorch/XLA 有什么不同？

PyTorch/XLA 是 Google 在 2020 年推出的早期方案。官方博客自己总结了它的痛点：要改源码圈出可编译区域，编译等待长，不支持原生的 eager 模式，分布式新功能也跟得慢。

TorchTPU 的目标是把 eager 放在首位，现有代码做很小改动就能跑。官方也提醒了：改一行能跑起来，但模型的形状、切分和算子可能还带着 GPU 的习惯，拿不到 TPU 的最好性能。

## TorchNeuron 是什么，怎么写？

TorchNeuron 是面向 AWS Trainium 的原生 PyTorch 后端。PyTorch 博客的公告说它从 2026 年 10 月 20 日起公开测试，支持 Trainium2 和 Trainium3。AWS 文档目前仍标注 Beta。

最简单的改法是把模型放到 `neuron` 设备上：

```python
torch.compiler.set_default_backend("neuron")
model = MyModel().to('neuron')
model = torch.compile(model)
```

按公告，安装用 `pip install torch-neuronx`，需要从 AWS Neuron 的 pip 源获取。它走 PyTorch 官方留给第三方硬件的扩展接口，`torch.distributed`、`torch.profiler` 这些标准接口可以直接用。

调试阶段用 eager 模式，控制流、打印和断点照常能用。模型稳定后，再用 `torch.compile` 冲性能。公告里还有一种 adaptive eager 模式，目前标为实验性功能。

需要手写高性能算子时，用 NKI（Neuron Kernel Interface），一个能直接控制芯片的 Python 接口。

<!-- figure:two-backends -->
<div class="jrf" role="group" aria-label="两条路写法相似，状态和限制不同"><p class="jrf-t">两条路写法相似，状态和限制不同 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-aig03-two-backends" id="jrf-aig03-two-backends-1" checked><label for="jrf-aig03-two-backends-1">TPU</label><input type="radio" name="jrf-aig03-two-backends" id="jrf-aig03-two-backends-2"><label for="jrf-aig03-two-backends-2">Trainium</label><div class="t-coral"><b>TorchTPU</b><span>Google 与 Meta 合作的开源后端。</span><ul><li>设备名 tpu</li><li>分布式后端 tpu_dist</li><li>自定义内核用 Pallas 或 Helion</li></ul><em>仍在积极开发中</em></div><div class="t-sky"><b>TorchNeuron</b><span>面向 Trainium2、Trainium3 的原生后端。</span><ul><li>设备名 neuron</li><li>用 pip 安装 torch-neuronx</li><li>自定义内核用 NKI</li></ul><em>AWS 文档标注 Beta</em></div></div><p class="jrf-c">状态依据官方博客和文档。</p></div>
<!-- /figure -->

## 调试和性能分析会变吗？

会有一些新习惯要养。eager 模式下体验接近平时写 PyTorch，编译模式下则要多留意第一次编译花的时间，以及形状变化有没有触发重新编译。TorchTPU 用多级编译缓存来减少重复编译。

性能分析上，TorchNeuron 接入了标准的 `torch.profiler`，数据可以在 Neuron Explorer 里看，从一个事件跳回对应的源代码行。

还有个容易踩的坑：TorchNeuron 的自定义 stream 上，错误会在下一个同步点才报出来，不一定指向出事的那一行。看到报错位置奇怪，先别急着怀疑人生。

## 迁移前要检查什么？

假设你有一个在 GPU 上微调小模型的脚本，想挪到 TPU 或 Trainium 省钱。别急着整个搬，先查这几样。

**自定义 CUDA 算子。** 这是最常见的硬骨头。TPU 上要改用现成的高性能算子库，或用 JAX/Pallas、Helion 写；Trainium 上用 NKI 重写，或找 NKI 库里的现成实现。

**动态形状。** 就是每批数据长短不一。TPU 的编译器传统上需要固定形状，形状一变可能重新编译。TorchTPU 的缓解办法还在开发中，现在常用做法是补齐到固定长度。TorchNeuron 的公告写明，首个版本不支持动态和符号形状。

**数值对比。** 默认精度可能不一样。TorchTPU 矩阵乘法默认用 medium 模式（输入转 bf16、用 fp32 累加），而对照的 GPU 默认是纯 FP32。用同一批输入比 loss 和输出，别只看代码没报错。

**算子覆盖。** TorchNeuron 公告承认还有部分算子没有原生实现，稀疏张量等功能首版不支持。

**性能和成本。** 记下编译时间、每步耗时、内存占用和每小时价格，算“完成同一件事花多少钱”。

<!-- figure:migration-checklist -->
<div class="jrf" role="group" aria-label="迁移前先过这六关"><p class="jrf-t">迁移前先过这六关 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-aig03-migration-checklist-1"><label for="jrf-aig03-migration-checklist-1">列出所有自定义 CUDA 算子</label></div><div><input type="checkbox" id="jrf-aig03-migration-checklist-2"><label for="jrf-aig03-migration-checklist-2">确认输入形状是否经常变化</label></div><div><input type="checkbox" id="jrf-aig03-migration-checklist-3"><label for="jrf-aig03-migration-checklist-3">同一批输入对比输出和 loss</label></div><div><input type="checkbox" id="jrf-aig03-migration-checklist-4"><label for="jrf-aig03-migration-checklist-4">检查用到的功能在目标后端是否支持</label></div><div><input type="checkbox" id="jrf-aig03-migration-checklist-5"><label for="jrf-aig03-migration-checklist-5">记录编译时间、每步耗时和内存</label></div><div><input type="checkbox" id="jrf-aig03-migration-checklist-6"><label for="jrf-aig03-migration-checklist-6">按完成同一任务计算总花费</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">用自己的脚本做一个小规模试验，逐项打勾。</p></div>
<!-- /figure -->

具体怎么走呢？先在原来的 GPU 上固定随机种子，跑一小段训练，把 loss 曲线和耗时记下来当基准。换到新芯片后跑同样的数据和步数，两张表并排看。

第一步 loss 就差很远，先查精度和算子。loss 对得上但特别慢，再查是不是一直在重新编译，或者有操作退回到 CPU 上跑了。一次只改一个地方，问题才找得到。

内存不够或很慢时，可以回头看 [HBM 是什么](https://jracademy.ai/wiki/ai-infrastructure-guide/02-hbm-memory)。

## 什么时候不值得换？

如果只是偶尔跑几次小实验，花两天排查问题省下几美元，不划算。

项目里大量依赖手写 CUDA 算子，或依赖首版不支持的功能，也建议先等等。临近交付期限更别拿测试版本冒险。

反过来，长期稳定地训练或推理、代码以标准 PyTorch 为主、手上正好有这类云资源，就值得花一天做个小试验。只做推理的话，还可以先看推理引擎是否支持目标芯片。

还有一个很实在的问题：团队里谁来兜底？新后端出了怪问题，能搜到的经验可能比 CUDA 少。如果只有你一个人维护，又赶着上线，稳一点不丢人。想试就开个小分支，先跑通最小的那段训练，跑不通随时退回来。

换不换的结论最好写下来：测了什么、卡在哪、花了多少。过一阵子后端更新了，照着这份记录重跑一遍就行。今天的“暂时不换”，不等于以后也不换，留着记录，下次做判断就会快很多。

## 常见误区

**“改一行就迁移完了。”** 改一行可能能启动，性能和数值要另外验。

**“TorchTPU 就是换个名字的 PyTorch/XLA。”** 两者设计不同，新的以原生 eager 为首要目标。

**“开源了就等于成熟了。”** 要看每个功能的状态，有的还在开发、预览或测试中。

**“厂商说支持几千个模型，我的肯定行。”** 你的模型加你的自定义代码，只有跑过才知道。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-infrastructure-guide-03-pytorch-on-tpu-trainium)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里，顺便查查训练和部署这块的底子。
- [GPU、TPU、Trainium 有什么区别](https://jracademy.ai/wiki/ai-infrastructure-guide/01-gpu-tpu-trainium)
- [HBM 是什么](https://jracademy.ai/wiki/ai-infrastructure-guide/02-hbm-memory)
- [开放模型本地部署](https://jracademy.ai/learn/ai-engineer/open-weight-models-local-deploy)

## 资料来源

- PyTorch：Introducing TorchTPU：https://pytorch.org/blog/introducing-torchtpu/
- Google Cloud：TorchTPU is now open source：https://cloud.google.com/blog/topics/ai-infrastructure/torchtpu-is-now-open-source-run-native-pytorch-on-tpus
- PyTorch：Introducing TorchNeuron：https://pytorch.org/blog/introducing-torchneuron-native-pytorch-backend-for-aws-trainium/
- AWS Neuron 文档：https://awsdocs-neuron.readthedocs-hosted.com/en/latest/
- NVIDIA CUDA Toolkit：https://developer.nvidia.com/cuda
- AMD ROCm：https://rocm.docs.amd.com/en/latest/what-is-rocm.html

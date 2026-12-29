---
title: "自己的电脑能跑什么 AI 模型：内存怎么算，量化怎么选"
wiki: "open-models-guide"
order: 3
description: "本地模型的内存大致等于参数量乘每个参数占的字节，再加上下文缓存和运行开销。16GB 可从约 20B 的量化模型试起，32GB 和 64GB 选择更多，先算再下载。"
---

**快速回答**

能跑什么，先看内存（独立显卡看显存）。粗算方法是参数量乘每个参数占的字节，再给上下文和运行程序留余量。量化（用更少的位数存参数）能把体积压小几倍，代价是可能损失一点准确度。

- 内存 ≈ 权重 + 上下文缓存 + 运行开销
- MoE 模型按总参数算内存，别按激活参数
- 新手可以从 4-bit 左右的量化版本试起
- 上下文开得越长，吃得越多

## 内存到底花在哪？

三个地方。第一是权重，也就是模型本体，下载多大，装进内存大致就要多少。

第二是上下文缓存（KV cache）。模型读过的内容要记在手边，聊得越长，记的越多。第三是运行程序自己要用的缓冲区。

像搬家租车：权重是家具，上下文缓存是不断往车上添的纸箱，运行开销是司机坐的位置。车厢刚好塞下家具，是开不走的。

## 权重占多少，怎么算？

先分清两个词：参数是模型里学到的一个个数值，位数是存每个数值用多少个 0 和 1。位数越多，存得越细，占地方也越大。

公式很短：**权重大小 ≈ 参数量 × 每个参数的位数 ÷ 8**。单位上，10 亿个参数每个占 1 字节，大约是 1GB。

每个参数几位，看量化档位。llama.cpp 官方文档拿 Llama-3.1-8B 量过：`F16` 约 16 位，`Q8_0` 约 8.5 位，`Q4_K_M` 约 4.89 位。

拿 27B 的 Qwen3.8-27B 当例子，借用上面的位数估一下：

| 版本 | 算式 | 权重约 |
|---|---|---|
| `F16` | 27×16÷8 | 54GB |
| `Q8_0` | 27×8.5÷8 | 29GB |
| `Q4_K_M` | 27×4.89÷8 | 16.5GB |

这是按公式估的，只含权重。不同模型打包出来会有出入，以实际文件大小为准。

所以同一个 27B，`F16` 版让 32GB 电脑直接出局，`Q4_K_M` 版就有戏了。

下载页面通常会列出好几个文件，名字里带着档位。别急着点最大的那个，先看文件大小，再跟你的可用内存比一比。硬盘也要留地方，多试几个版本很快就堆起来了。

## 量化档位怎么选？

<!-- figure:quant-bars -->
<div class="jrf" role="group" aria-label="位数减半，内存大致减半"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">位数减半，内存大致减半</p><div class="jrf-bars"><div><span>16-bit</span><b>26.7GB</b><i><s style="width:89.0%"></s></i></div><div><span>8-bit</span><b>13.4GB</b><i><s style="width:44.7%"></s></i></div><div><span>4-bit</span><b>6.7GB</b><i><s style="width:22.3%"></s></i></div></div><p class="jrf-c">Gemma 4 12B 的官方近似值（GB），含约 20% 加载开销，不含上下文。</p></div>
<!-- /figure -->

图里是 Google 给 Gemma 4 12B 的官方估算，含约 20% 的加载开销，不含上下文。从 16-bit 到 4-bit，需要的内存降到原来的四分之一左右。

llama.cpp 的文档说得很直白：量化让模型变小、可能变快，也可能带来准确度损失。

实用做法是先下 4-bit 左右的版本，用你的真实题目试。哪里答得不行，再换位数更高的版本对比。

有些厂商在训练时就考虑了量化。比如 Gemma 的 QAT（量化感知训练）版本，gpt-oss 的 MXFP4。官方有现成量化版的话，优先试它。

## MoE 模型为什么容易算错？

MoE（混合专家）像一家大医院，科室很多，每个病人只去几个。看病的人少不代表医院可以盖得小。

Gemma 4 26B A4B 每个 token 只激活约 40 亿参数，但全部 260 亿都要装进内存。官方估算 4-bit 版要 14.4GB，而 4B 的 E4B 只要 4.5GB。

所以记住：算内存看总参数，激活参数主要影响速度。有些模型卡还另列了附加部分，比如 Qwen4-35B-A3B 除了 35B（激活 3B），还标了 20B 的 n-gram embedding 和 2B 的 MTP，算的时候别只盯着一个数。

## 8、16、32、64GB 能跑什么？

下面的档位把官方说法和公式估算分开写。Gemma 的数字官方指的是 GPU 或 TPU 显存。Mac 这类内存共用的电脑，系统和其他软件也要占一份，得多留余量。

<!-- figure:ram-tiers -->
<div class="jrf" role="group" aria-label="内存分四档，先挑装得下还有余量的"><p class="jrf-t">内存分四档，先挑装得下还有余量的 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-omg03-ram-tiers" id="jrf-omg03-ram-tiers-1" checked><label for="jrf-omg03-ram-tiers-1">8GB</label><input type="radio" name="jrf-omg03-ram-tiers" id="jrf-omg03-ram-tiers-2"><label for="jrf-omg03-ram-tiers-2">16GB</label><input type="radio" name="jrf-omg03-ram-tiers" id="jrf-omg03-ram-tiers-3"><label for="jrf-omg03-ram-tiers-3">32GB</label><input type="radio" name="jrf-omg03-ram-tiers" id="jrf-omg03-ram-tiers-4"><label for="jrf-omg03-ram-tiers-4">64GB</label><div class="t-coral"><b>从小模型开始</b><span>以练手和轻任务为主。</span><ul><li>官方：Gemma 4 E2B 的 4-bit 版约 2.9GB</li><li>官方：E4B 的 4-bit 版约 4.5GB</li></ul><em>以上不含上下文和系统占用。</em></div><div class="t-sky"><b>可以试 20B 左右</b><span>上下文别开太长。</span><ul><li>官方：gpt-oss-20b 可在 16GB 内存内运行</li><li>官方：Gemma 4 12B 的 8-bit 版约 13.4GB，很挤</li><li>官方：26B A4B 的 4-bit 版约 14.4GB，几乎占满</li></ul></div><div class="t-mint"><b>选择明显变多</b><span>可以跑为本地设计的智能体模型。</span><ul><li>官方：Inkling 2 Mini 支持至少 32GB 的 Mac</li><li>官方：Muse Glimmer 1.5 量化版称 32GB 足够放 100 万 token 上下文</li><li>估算：27B 的 4-bit 版权重约 16.5GB</li></ul></div><div class="t-sunshine"><b>可以用更高精度</b><span>同样的模型换更多位数。</span><ul><li>官方：Gemma 4 31B 的 8-bit 版约 34.9GB</li><li>估算：27B 的 8-bit 版权重约 29GB</li></ul></div></div><p class="jrf-c">点你的内存大小；“官方”是来源页面原话，“估算”是按公式推的。</p></div>
<!-- /figure -->

更大的模型也有。gpt-oss-120b 官方说可放进单张 80GB GPU，那已经是服务器级别的硬件了。该不该自己部署，看[开放权重模型怎么选](https://jracademy.ai/wiki/open-models-guide/01-how-to-choose-open-models)。

## 上下文开多长合适？

模型卡写支持 100 万 token，是说它能处理，不是说你的电脑装得下。

Meta 给的例子很说明问题：Muse Glimmer 1.5 的 INT4 版，权重加 100 万 token 的 4-bit KV 缓存约 22.1 GiB，另外还有约 2.5–3.5 GiB 的运行缓冲没算在内。24 GiB 的显卡官方说能放 512K 上下文。

缓存占多少和模型架构、缓存精度都有关，别把这组数套到别的模型上。做简历修改、写小脚本，用不着一上来就拉满。先按你手头最长的那份材料来开，不够再加。

token 是模型读写文字的小单位，可以粗略理解成字词的碎片。一份简历和一整个代码仓库，需要的上下文差得远。

## 一台 32GB 电脑，具体怎么挑？

假设你要在 32GB 内存的笔记本上做一个简历修改助手，资料不出本机。可以这样走一遍。

**先扣掉别人占的。** 浏览器、编辑器、系统都在用内存。打开系统的活动监视器或任务管理器，看看平时干活时还剩多少，用剩下的数做预算，别用 32。

**再挑候选。** 按上面的公式，27B 模型的 `Q4_K_M` 版权重约 16.5GB，`Q8_0` 版约 29GB。前者还有余地放上下文，后者几乎没有。官方页面明确支持 32GB Mac 的 Inkling 2 Mini，也可以放进候选。

**然后实测。** 用同一份长简历跑一遍，盯着内存占用和等待时间。如果系统开始明显卡顿，多半是内存不够、在拿磁盘顶了，换小一号。

**最后记下来。** 模型名、量化档位、上下文长度、占了多少内存，各写一行。下次换模型，直接对着比。

## llama.cpp 和 Ollama 怎么起步？

两个都是在本机跑模型的常用工具。Ollama 上手省心，llama.cpp 可调的东西多。

Ollama 在 macOS 和 Linux 上的官方安装命令如下，不想跑脚本的话，官网也有安装包和手动安装说明：

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

装好后跑一个模型。16GB 左右的机器可以试 `gpt-oss-20b`：

```bash
ollama pull gpt-oss:20b
ollama run gpt-oss:20b
```

llama.cpp 的官方快速开始是这样，第二条直接从 Hugging Face 下载一个很小的模型来对话，第三条开一个兼容 OpenAI 格式的本地接口：

```bash
curl -LsSf https://llama.app/install.sh | sh
llama cli -hf ggml-org/Qwen3.5-0.8B-GGUF
llama serve -hf ggml-org/Qwen3.5-0.8B-GGUF
```

第一次下载要等一会儿，别急着关窗口。先用小模型把流程跑通，再换大的。卡在安装、下载还是内存上，小模型一试就能分清。下载前看一眼磁盘空间。想跟着做完整一遍，可以看[开放模型本地部署](https://jracademy.ai/learn/ai-engineer/open-weight-models-local-deploy)。

## 跑起来以后，怎么接到自己的程序里？

在终端里聊天只是第一步。Ollama 带一个本地接口，你的程序发请求给它就行。官方示例长这样：

```bash
curl http://localhost:11434/api/chat -d '{
  "model": "gemma4",
  "messages": [{
    "role": "user",
    "content": "Why is the sky blue?"
  }],
  "stream": false
}'
```

`localhost` 指你自己这台电脑，`model` 换成你实际下载的名字。简历助手的界面只要调这个地址，资料就可以留在本机处理。前提是你接的其他工具没有另外把内容发出去，有联网功能的插件要逐个看一眼。

### 跑不动怎么办？

按这个顺序减：先缩短上下文，再换位数更低的量化版，再换参数更少的模型。每改一样测一次，才知道是哪一步起了作用。

减到很小还是答不好，说明这台机器暂时接不住这个任务，不用硬扛。反过来，偶尔用一次大模型的话，调接口比买硬件划算得多。要求稳定给很多人用，也该考虑服务器上的推理框架。

## 常见误区

**“文件 16GB，内存 16GB，正好。”** 还有上下文、运行缓冲和系统本身要占。

**“A4B 就是按 4B 算内存。”** 那是激活参数。

**“量化版和原版一模一样。”** 可能有损失，用自己的题目验。

**“内存越大回答越好。”** 内存只决定装得下什么，好不好要看模型和任务。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fopen-models-guide-03-run-models-locally)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [开放权重模型怎么选](https://jracademy.ai/wiki/open-models-guide/01-how-to-choose-open-models)
- [开放模型的许可证怎么看](https://jracademy.ai/wiki/open-models-guide/02-open-model-licenses)
- [近期开放模型对照](https://jracademy.ai/wiki/open-models-guide/04-open-model-families)

现在就做一件小事：查一下你电脑的内存，套一遍公式，算算 4-bit 下大概能放多大的模型。

## 资料来源

- llama.cpp README：https://github.com/ggml-org/llama.cpp
- llama.cpp 量化说明：https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md
- Ollama README：https://github.com/ollama/ollama
- Gemma 模型总览与内存要求：https://ai.google.dev/gemma/docs/core
- gpt-oss-20b 模型卡：https://huggingface.co/openai/gpt-oss-20b
- Qwen3.8-27B 模型卡：https://huggingface.co/Qwen/Qwen3.8-27B
- Qwen4-35B-A3B 模型卡：https://huggingface.co/Qwen/Qwen4-35B-A3B
- Inkling 2 Mini 发布页：https://thinkingmachines.ai/news/inkling-2-mini/
- Muse Glimmer 1.5 发布页：https://research.meta.ai/blog/muse-glimmer-1-5

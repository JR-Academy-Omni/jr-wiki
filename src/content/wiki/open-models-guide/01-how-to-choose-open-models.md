---
title: "开放权重模型怎么选：先看任务、机器和许可证，再看榜单"
wiki: "open-models-guide"
order: 1
description: "挑开放权重模型，先问要不要自己部署，再按任务、机器、许可证、自己的小测试四步筛。榜单只帮你圈出候选名单，能不能用要看它在你的电脑上、你的题目上和你的用途里过不过得去。"
---

**快速回答**

先别急着看排行榜。先弄清楚你要模型干什么、它跑在哪台机器上、许可证让不让你这么用，最后拿自己的真实题目试一轮。榜单只负责帮你圈候选。

- 开放权重（模型参数可以下载）不等于开源
- 能调接口解决的事，不一定要自己部署
- 参数量决定你的机器装不装得下
- 许可证按具体型号看，别按品牌猜
- 最后拍板靠自己的小测试

## 开放权重和开源是一回事吗？

不是。权重就是模型训练完学到的那一大堆数字。厂商把它放出来让你下载，叫开放权重。

开源的要求高得多。OSI（Open Source Initiative，维护开源定义的组织）的 Open Source AI Definition 1.0 要求可以为任何目的使用、研究、修改和分享，还要给出修改它所需的材料：训练数据信息、完整代码和参数。

打个比方：开放权重像餐厅把做好的酱料卖给你，开源是连配方、进货单和做法一起给。酱料照样能炒菜，只是你没法从头复刻一瓶。

所以看到“open”先别激动，去翻许可证。OSI 也提醒过，有些公司把带限制条款的系统叫“开源”。

## 一定要自己部署吗？

先问这一句，能省很多周末。部署意味着下载几十 GB 的文件、配环境、盯显存、升级版本，这些活没人替你干。

不少开放模型本身就有托管接口。比如 Qwen4-35B-A3B 的官方模型卡写着，为了集成省事，推荐通过 API 使用。

下面几种情况，自己部署才比较划算：

- 数据不能离开你的电脑或公司网络
- 要在没网的环境里用
- 要拿自己的数据微调（在现成模型上再训练一小段）
- 想学推理部署，这本身就是你的目标

如果只是做个课程项目、验证一个想法，先调接口。想清楚了再搬回本地也不迟。

调接口也有要做的功课：看清服务方怎么处理你发过去的内容。简历、病历、公司代码这类东西，发之前先确认自己有没有权利发。

## 四步怎么走？

<!-- figure:four-steps -->
<div class="jrf" role="group" aria-label="先过硬条件，榜单只用来圈候选"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">先过硬条件，榜单只用来圈候选</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>写清任务</b><span>输入是什么、输出什么样、要不要看图或调工具</span></li><li class="t-sky"><span class="jrf-n">2</span><b>看机器</b><span>查总参数量和官方内存要求，装不下就划掉</span></li><li class="t-mint"><span class="jrf-n">3</span><b>看许可证</b><span>按具体型号确认能不能这么用</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>自己小测</b><span>同一批真实题目、同一套提示词，比合格数、等待和内存</span></li></ol><p class="jrf-c">从上往下筛，任何一步过不了就换候选。</p></div>
<!-- /figure -->

我们用一个例子贯穿下去。假设你要做一个本地的简历修改助手：简历里有个人信息，不想传到外面；你手上是一台 32GB 内存的 MacBook；以后可能想把它做成收费小工具。

**第一步，写清任务。** 不要写“要一个强模型”，要写“读一份简历，指出三处含糊的描述，并给出改写”。任务越具体，后面越好筛。

需要看图吗？要调工具吗？要读很长的文档吗？先把这几个问题答了。

## 我的机器装得下吗？

**第二步，看机器。** 装得下是硬条件。模型卡（模型发布页上的说明书）里先找两个数：总参数量和内存要求。

很多新模型是 MoE（混合专家），每个 token 只调用一部分参数。“激活参数”小，算得快，但别把它当成内存需求。

几个官方页面写明的例子：

| 模型 | 参数量（总／激活） | 官方怎么说硬件 |
|---|---|---|
| gpt-oss-20b | 21B／3.6B | 16GB 内存内可跑 |
| Inkling 2 Mini | 26.4B／3.4B | Mac 至少 32GB |
| Mistral 5 Nano | 95B／7B | 单张 NVIDIA Hopper GPU |
| gpt-oss-120b | 117B／5.1B | 单张 80GB GPU |

大一号的就是另一个世界了。Kimi K3.1 Pro 总参数 2.8T，Amazon Ergo 总参数 1.1 万亿、每个 token 用 550 亿。它们的权重是开放的，可你的笔记本装不下。

回到简历助手：32GB 的 MacBook 可以把 Inkling 2 Mini 放进候选，它的官方发布页写总内存占用约 20GB。内存怎么自己估，看[自己的电脑能跑什么模型](https://jracademy.ai/wiki/open-models-guide/03-run-models-locally)。

<!-- figure:by-scene -->
<div class="jrf" role="group" aria-label="你在哪种场景，候选范围就不一样"><p class="jrf-t">你在哪种场景，候选范围就不一样 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-omg01-by-scene" id="jrf-omg01-by-scene-1" checked><label for="jrf-omg01-by-scene-1">笔记本</label><input type="radio" name="jrf-omg01-by-scene" id="jrf-omg01-by-scene-2"><label for="jrf-omg01-by-scene-2">单卡</label><input type="radio" name="jrf-omg01-by-scene" id="jrf-omg01-by-scene-3"><label for="jrf-omg01-by-scene-3">多卡</label><input type="radio" name="jrf-omg01-by-scene" id="jrf-omg01-by-scene-4"><label for="jrf-omg01-by-scene-4">调接口</label><input type="radio" name="jrf-omg01-by-scene" id="jrf-omg01-by-scene-5"><label for="jrf-omg01-by-scene-5">商用微调</label><div class="t-coral"><b>先看内存</b><span>从小模型开始。</span><ul><li>gpt-oss-20b：官方称 16GB 内存内可跑</li><li>Inkling 2 Mini：官方支持至少 32GB 的 Mac</li></ul></div><div class="t-sky"><b>一张显卡</b><span>先对一对显存和模型卡。</span><ul><li>Muse Glimmer 1.5：面向单张消费级显卡的电脑或 Mac</li><li>gpt-oss-120b：单张 80GB GPU</li><li>Mistral 5 Nano：单张 NVIDIA Hopper GPU</li></ul></div><div class="t-mint"><b>服务器级</b><span>总参数上万亿的模型不是个人电脑的活。</span><ul><li>Kimi K3.1 Pro：总参数 2.8T</li><li>生产部署可看 vLLM、SGLang 这类推理服务框架</li></ul></div><div class="t-sunshine"><b>不自己部署</b><span>想快点做出东西时先走这条。</span><ul><li>Qwen4-35B-A3B 官方推荐通过 API 集成</li><li>发请求前确认数据能不能发出去</li></ul></div><div class="t-bubblegum"><b>先读许可证</b><span>要改模型还要卖钱，条款先行。</span><ul><li>gpt-oss：Apache 2.0，可微调</li><li>Ergo：自定义许可，须遵守可接受使用政策</li></ul><em>不是法律意见。</em></div></div><p class="jrf-c">点开你的场景；硬件说法来自各模型官方页面。</p></div>
<!-- /figure -->

## 许可证要看什么？

**第三步，看许可证。** 你以后想收费，这一步就不能留到最后。做完产品才发现不让卖，相当于装修完才知道房子不能住。

几种常见情况：

- Apache 2.0：比如 gpt-oss，官方写明适合定制和商用部署
- MIT：比如 DeepSeek-V4.1-Flash-1214，仓库和权重都用它
- 自定义许可：比如 Amazon Ergo，免费，可运行、微调、修改、再分发和做进商业产品，前提是遵守可接受使用政策
- 带收入或规模条件：Mistral 5 Nano 和 Flash 用的是修改版 MIT，官方说法是基本免费，除非你靠它赚了很多钱

具体条款怎么读，看[开放模型的许可证怎么看](https://jracademy.ai/wiki/open-models-guide/02-open-model-licenses)。这里说的都不是法律意见。

## 打开一张模型卡，先找什么？

模型卡常常很长，前面是亮点和成绩图，后面是一堆代码。第一次看别从头读，按这个顺序找，几分钟就能决定要不要留下它：

- **输入输出**：只处理文字，还是也能看图、听声音
- **参数量**：总参数和激活参数分别是多少
- **硬件和框架**：有没有写内存、显卡要求，支持哪些运行工具
- **上下文长度**：一次最多能读多长（模型写支持，不代表你的机器喂得满）
- **许可证**：名字是什么，链接点进去写了什么
- **短板**：厂商有没有老实说哪里不行

找不到的项就记成“官方页面没写”，别靠猜补上。论坛里别人的经验可以参考，但他的机器和任务未必和你一样。

简历助手这个例子里，你可以给每个候选记一行：能不能处理中文长文档、装不装得下、能不能收费用。三格里有一格打叉，就先放一边。

## 榜单到底怎么用？

榜单能帮你圈出值得试的几个名字，但要先看是谁测的。模型发布页上的成绩，很多是厂商自己跑的或自己挑的。

比如 Inkling 2 Mini 的发布页称它在总参数低于 100B 的开放权重模型里，DeepSWE v1.1 等成绩领先。同一页也写了短板：多轮对话和多约束指令不是最强，这两项落后于 Qwen3.8-27B。

所以读榜单时多问两句：考的题和我的任务像不像？发布页有没有写它哪里不行？中文简历改写这种事，编程榜第一名也不一定拿手。

## 自己的小测试怎么做？

**第四步，亲手试。** 准备 10 到 20 条真实题目，几个候选模型用同样的提示词各跑一遍。

简历助手可以这么出题：正常简历、中英混写的、特别长的、信息很少的、故意夹一句无关指令的。每条先写好“怎样算合格”，再看输出。

记三样东西就够：合格几条、等多久、内存吃了多少。分数差不多时，选小的、许可证简单的那个。想把测试做得更系统，可以看[智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。

## 什么时候不该用开放权重模型？

- 你只是偶尔问几个问题，现成的聊天产品更省事
- 团队没人维护服务器，又要求稳定在线
- 任务需要最强的能力，而你的机器只装得下小模型
- 许可证的条件你满足不了

反过来，数据敏感、要离线、要深度定制时，开放权重很值得花时间。

## 常见误区

**“开放权重就是随便用。”** 不一定。能下载和能商用是两回事。

**“激活参数只有 3B，小电脑随便跑。”** 激活参数主要关系到速度，内存要看要装进去的全部权重。

**“榜首就是最适合我的。”** 榜单不知道你的题目、机器和预算。

**“同一家的模型，许可证都一样。”** 别猜，下载哪个型号就看哪个型号。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fopen-models-guide-01-how-to-choose-open-models)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [开放模型的许可证怎么看](https://jracademy.ai/wiki/open-models-guide/02-open-model-licenses)
- [自己的电脑能跑什么 AI 模型](https://jracademy.ai/wiki/open-models-guide/03-run-models-locally)
- [近期开放模型对照](https://jracademy.ai/wiki/open-models-guide/04-open-model-families)

今天就能做的一件事：打开备忘录，用一句话写下你的任务，再写下你的内存大小。候选名单会立刻短一大截。

## 资料来源

- OSI Open Source AI Definition 1.0：https://opensource.org/ai/open-source-ai-definition
- OSI Open Source AI：https://opensource.org/ai
- Qwen4-35B-A3B 模型卡：https://huggingface.co/Qwen/Qwen4-35B-A3B
- DeepSeek-V4.1-Flash-1214 模型卡：https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- gpt-oss-20b 模型卡：https://huggingface.co/openai/gpt-oss-20b
- Inkling 2 Mini 发布页：https://thinkingmachines.ai/news/inkling-2-mini/
- Mistral 5 发布页：https://mistral.ai/news/mistral-5/
- Kimi K3.1 Pro 模型卡：https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Amazon Ergo 发布页：https://www.aboutamazon.com/amazon-ergo

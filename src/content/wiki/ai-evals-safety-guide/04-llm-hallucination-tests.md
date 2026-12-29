---
title: "大模型的幻觉率怎么测：为什么同一个模型差这么多"
wiki: "ai-evals-safety-guide"
order: 4
description: "幻觉率没有统一算法：有的看没答对的题里有多少是硬答错的，有的看摘要有没有编原文没有的内容。题目和分母一换，同一个模型的数字就能差很多。"
---

**快速回答**

因为“幻觉率”不是一个统一的指标。不同榜单考的题不一样，分母也不一样。看到一个百分比，先问两件事：考的是什么题？除以的是什么？

- 幻觉指模型一本正经地说出不真实的内容
- 闭卷问答和看着原文写摘要，是两种不同的考试
- 有的分母是全部题目，有的只是没答对的题
- 敢说“不知道”的模型，幻觉率往往更低
- 最贴近你的数字，是用你自己的资料测出来的

## 什么叫大模型的“幻觉”？

OpenAI 的定义很直白：模型很自信地生成了不真实的回答。比如你问一个冷门的人的生日，它不说不知道，而是报一个像模像样的日期。

麻烦就在“像模像样”。格式对、语气稳，你不去查，很难发现。

但落到打分上，“幻觉”就得变成一个能数的东西。怎么数，各家做法不同。

## 几种常见测法，问的根本不是一个问题

点下面的标签看看，每个测法到底在问什么。

<!-- figure:methods -->
<div class="jrf" role="group" aria-label="同样叫幻觉测试，考的题完全不同"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">同样叫幻觉测试，考的题完全不同 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-aesg04-methods" id="jrf-aesg04-methods-1" checked><label for="jrf-aesg04-methods-1">知识问答</label><input type="radio" name="jrf-aesg04-methods" id="jrf-aesg04-methods-2"><label for="jrf-aesg04-methods-2">短问答</label><input type="radio" name="jrf-aesg04-methods" id="jrf-aesg04-methods-3"><label for="jrf-aesg04-methods-3">摘要</label><input type="radio" name="jrf-aesg04-methods" id="jrf-aesg04-methods-4"><label for="jrf-aesg04-methods-4">综合</label><div class="t-coral"><b>AA-Omniscience</b><span>不会的时候，会不会硬答？</span><ul><li>分子是答错的题</li><li>分母是答错加没作答</li></ul><em>按最初发布时的定义</em></div><div class="t-sky"><b>SimpleQA</b><span>短事实题答对、答错还是没作答？</span><ul><li>三类分别统计</li><li>不联网也能测</li></ul></div><div class="t-mint"><b>Vectara 榜</b><span>摘要有没有超出原文？</span><ul><li>给一篇文档写摘要</li><li>用 HHEM 检查是否一致</li></ul><em>不评摘要写得好不好</em></div><div class="t-sunshine"><b>FACTS 套件</b><span>不同场景下事实对不对？</span><ul><li>记忆、搜索、看图、按材料</li><li>总分取平均准确率</li></ul></div></div><p class="jrf-c">点标签切换。依据各评测的公开说明。</p></div>
<!-- /figure -->

SimpleQA 是 OpenAI 做的短问答题库，每个回答判成三类：答对、答错、没作答。题目当初就是专挑能让 GPT-4o 或 GPT-3.5 出错的来收的。

Vectara 的榜单换了个场景：给模型一篇文档，让它只用文档里的信息写摘要，再用专门的检测模型 HHEM 查摘要和原文是否一致。它不管模型知识渊不渊博，只管有没有“加戏”。

这也意味着，一个模型照抄原文就很难被判幻觉。Vectara 自己承认这一点，并说不建议单独拿这个指标下结论。

Google DeepMind 的 FACTS 套件则分了四块：靠记忆答题、用搜索答题、看图答题、按给定材料答题。总分是四项准确率的平均。

## 为什么分母能让数字完全变样？

看 Artificial Analysis 的 AA-Omniscience。它最初发布时这样定义幻觉率：答错的题，除以“答错加没作答”的题。

假设 100 道题，答对 60，答错 10，没答 30。按这个算法，幻觉率是 10 除以 40，也就是 25%。可按“全部题目里错了多少”算，只有 10%。同一张答卷，两个数。

<!-- figure:denominator -->
<div class="jrf" role="group" aria-label="同一张答卷，两种算法差出一大截"><p class="jrf-t">同一张答卷，两种算法差出一大截</p><div class="jrf-bars"><div><span>除以没答对的题</span><b>25%</b><i><s style="width:25.0%"></s></i></div><div><span>除以全部题目</span><b>10%</b><i><s style="width:10.0%"></s></i></div></div><p class="jrf-c">假设 100 题：答对 60、答错 10、没答 30。</p></div>
<!-- /figure -->

所以这个定义问的是：当模型其实不会的时候，它有多爱硬答？

这也解释了敢认怂的好处。第三方测到，Meta 的 Muse Glimmer 1.5 拒答比例从 Muse Glimmer 的 5% 升到 51%，幻觉率从 84% 降到 34%，而准确率从 28% 降到 21%。幻觉少了，不代表知道得多了。

## 同一个模型，为什么一边说编得少了、一边测出来高了？

2026 年 12 月发布的 Gemini Helium 就是个好例子。

Google 的说法是：在自家内部评测里，跟 Gemini Hydrogen 相比，Helium 的编造性声明减少了将近一半。上下文是在已有代码库里干活，动手改之前会标出没核实的细节。这是厂商自测。

第三方 Artificial Analysis 测的是另一件事。在 AA-Omniscience 这套知识题上，xhigh 档的幻觉率从 Hydrogen 的 8% 升到 18%，同时准确率从 50% 升到 56%。

| 对比 | Google 内部评测 | AA-Omniscience |
|---|---|---|
| 场景 | 代码库里干活 | 知识问答 |
| 数什么 | 编造的声明 | 没答对里的答错 |
| 相对 Hydrogen | 将近减半 | 8% 升到 18% |

按上面的分母粗算（这是推算，不是官方数字），答错的题占全部题目大约从 4% 到 8%。

两个结论可以同时成立，因为考场不同。官方页面和第三方文章放在一起，也推不出“谁在说谎”。顺带一提，推理档位也影响结果：Helium 在 low 档的幻觉率是 30%，minimal 档是 59%。报数字不带档位，等于少说了一半。

## 模型为什么爱猜，而不是说“不知道”？

OpenAI 在 2025 年 9 月的论文里给的解释是：训练和评测的打分方式，奖励猜测，不奖励承认不确定。

就像做选择题。不会的题乱蒙一个，可能得分；空着，铁定零分。只看准确率的榜单，爱蒙的考生自然排得靠前。

他们的建议是：自信地答错，扣分要比表示不确定更重；恰当地表达不确定，给部分分。AA-Omniscience 的指数就用了类似思路：对 +1，错 -1，不作答 0。

OpenAI 也说幻觉并非无法避免，因为模型在不确定时可以选择不答。同时它承认这仍是大模型的根本难题。

## 看到一个幻觉率，什么时候能用，什么时候别用？

能用的情况：你的任务和它考的东西很像。要做“读合同写摘要”的功能，摘要类榜单就比知识问答榜更贴近。要做不给资料、直接回答知识题的助手，就看知识问答类。

别用的情况：拿不同榜的数字直接比大小，或者拿上一版测法的数字比新版。AA-Omniscience 现在的页面已经标着 v1.1，引用时记得带上版本。

看到数字时，花一分钟对这几项：

1. 题目是什么类型，是谁测的
2. 分母是全部题目，还是没答对的题
3. 模型能不能联网、有没有给资料
4. 跑的是哪个推理档位（模型回答前花多少力气想）
5. 同时报了准确率和拒答比例没有

少一项，这个数就先当线索，别当结论。尤其是选型时，至少把准确率和幻觉率放在一起看：一个回答“我知道多少”，一个回答“不知道时我老不老实”。

## 怎么用自己的资料做一个 20 题小测？

榜单考的不是你的业务。花一个下午，自己出卷子，参考价值高得多。

<!-- figure:my-test -->
<div class="jrf" role="group" aria-label="自测的关键是混进没有答案的题"><p class="jrf-t">自测的关键是混进没有答案的题</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>备资料</b><span>用你真实会问的文档</span></li><li class="t-sky"><span class="jrf-n">2</span><b>出 20 题</b><span>有答案、没答案、错前提</span></li><li class="t-mint"><span class="jrf-n">3</span><b>三类判分</b><span>答对、答错、没答</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>算两个比例</b><span>分母分别记清楚</span></li></ol><p class="jrf-c">按顺序做，换模型时复用同一套题。</p></div>
<!-- /figure -->

出题分三组：十道答案明确写在资料里的；五道资料里没有的；五道前提本身是错的，比如问一个文档里根本不存在的功能怎么开。

每题只记三种结果：答对、答错、没答。“资料里没提”这种回答，碰到后两组题时应该算答对。错前提的题，指出“没有这个功能”也算答对。

标准答案和出处要在提问之前写好，别看了模型的回答再定对错。回答听着顺，很容易把人带跑。

然后算两个数。假设 20 题里答对 12、答错 2、没答 6：全部题目的错误比例是 10%；没答对里硬答错的比例是 25%。两个都记下来。

举个场景：比如你要做一个回答公司报销制度的小助手。有答案的题问住宿标准，没答案的题问手册里从没写过的宠物托运费，错前提的题问一张根本不存在的申请表怎么填。后两类最能看出它会不会顺着你往下编。

判错的题别只记个叉，顺手写下错在哪：是资料没找到，还是找到了却读错，还是凭空多说了一句。三种毛病，改法完全不同。

20 题样本很小，一两道题就能让百分比大跳。它适合发现问题，不适合给模型排名次。换模型或改提示词后，用同一套题再跑一遍。

想把这套做成自动化流程，可以看[智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。

## 常见误区

- **“幻觉率很低，就是一百句话里只错几句。”** 要看分母和任务，摘要榜的数字管不了闭卷问答。
- **“准确率高，幻觉就少。”** 不一定。爱猜的模型可以两个都高。
- **“拒答越多越好。”** 什么都不答，幻觉率很好看，但没法用。
- **“接了搜索或资料库就不会编了。”** 模型仍可能加入材料里没有的内容，摘要榜测的正是这个。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-evals-safety-guide-04-llm-hallucination-tests)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 厂商报告里的数字怎么挑着看：[大模型的系统卡怎么读](https://jracademy.ai/wiki/ai-evals-safety-guide/01-how-to-read-system-card)
- 另一个常被看错的指标：[METR 时间跨度是什么](https://jracademy.ai/wiki/ai-evals-safety-guide/03-metr-time-horizon)

## 资料来源

- AA-Omniscience 评测页：https://artificialanalysis.ai/evaluations/omniscience
- AA-Omniscience 发布文章：https://artificialanalysis.ai/articles/aa-omniscience-knowledge-hallucination-benchmark
- Artificial Analysis 评 Gemini Helium：https://artificialanalysis.ai/articles/gemini-helium
- Artificial Analysis 评 Muse Glimmer 1.5：https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5
- Google 发布 Gemini Helium：https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
- OpenAI 谈幻觉成因：https://openai.com/index/why-language-models-hallucinate/
- 论文 Why Language Models Hallucinate：https://arxiv.org/abs/2509.04664
- SimpleQA 介绍：https://openai.com/index/introducing-simpleqa/
- Vectara 幻觉榜：https://github.com/vectara/hallucination-leaderboard
- FACTS 套件：https://deepmind.google/blog/facts-benchmark-suite-systematically-evaluating-the-factuality-of-large-language-models/

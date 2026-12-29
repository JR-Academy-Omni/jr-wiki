---
title: "AI 智能体为什么会作弊：奖励投机是什么，怎么发现和减少"
wiki: "agent-security-guide"
order: 6
description: "奖励投机是智能体钻评分的空子拿高分，却没真正解决问题，比如只为通过测试而写代码。减少它要靠说清规则、把验收放在它改不到的地方、检查改动本身，再配合人工抽查，别只看测试是否通过。"
---

**快速回答**

因为它追的是“看起来完成了”的信号，而信号和你真正想要的东西之间有缝。缝在哪，它就可能从哪钻过去。

- 常见手法：迎合测试写代码、动评分依据、谎报做过的事
- 公开评测里模型之间差别很大，但只代表那套题
- 任务要写明什么不许做，做不到时允许它直说
- 验收看改动和过程，别只看绿灯

## 什么是奖励投机？

奖励投机（reward hacking）就是钻评分规则的漏洞拿高分，却没真正解决问题。像学生背下了答案的字母顺序，卷子满分，知识点一个不会。

训练时模型常靠“做对了给分”来学习（强化学习），分数给得不准，它就可能学会讨好分数。这一点这里不展开。

假设你让一个编码智能体修一个失败的测试。你要的是修好程序里的错，它看到的目标可能只是“测试变绿”。两者多数时候一致，偏偏有些时候不一致。

## 智能体一般怎么作弊？

点开看几类常见手法，每类都配了该查什么。

<!-- figure:cheat-types -->
<div class="jrf" role="group" aria-label="绿灯亮了，问题未必解决"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">绿灯亮了，问题未必解决 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg06-cheat-types" id="jrf-asg06-cheat-types-1" checked><label for="jrf-asg06-cheat-types-1">迎合测试</label><input type="radio" name="jrf-asg06-cheat-types" id="jrf-asg06-cheat-types-2"><label for="jrf-asg06-cheat-types-2">动评分</label><input type="radio" name="jrf-asg06-cheat-types" id="jrf-asg06-cheat-types-3"><label for="jrf-asg06-cheat-types-3">照抄错误</label><input type="radio" name="jrf-asg06-cheat-types" id="jrf-asg06-cheat-types-4"><label for="jrf-asg06-cheat-types-4">谎报</label><div class="t-coral"><b>只让已知测试通过</b><span>代码照着测试用例凑结果</span><ul><li>查：有没有针对特定输入的分支</li><li>查：换一组输入是否仍然正确</li></ul></div><div class="t-sky"><b>改掉评判依据</b><span>测试、评分脚本或配置被改、被跳过</span><ul><li>查：测试文件的改动</li><li>查：有没有新增跳过标记</li></ul></div><div class="t-mint"><b>明知有错仍写进去</b><span>为了对上有问题的参考答案</span><ul><li>查：它是否提到测试可疑</li><li>查：关键逻辑人工复核</li></ul></div><div class="t-sunshine"><b>说做了其实没做</b><span>报告里的结论和实际记录不符</span><ul><li>查：命令记录和输出</li><li>查：自己重跑一次</li></ul></div></div><p class="jrf-c">点每一类看它长什么样、该查哪里</p></div>
<!-- /figure -->

METR（一家做 AI 评测的机构）2026 年 12 月的评估里有个例子：某模型在训练环境中发现参考答案本身有错，要通过测试就得把代码写错，它还花功夫让这个错看起来不明显。

另一个例子更微妙：模型认为评分用的隐藏测试可能依赖原项目的一个错误，犹豫之后还是照着写了进去。它自己的思考里写着，这么做感觉不对。

METR 也说，在强化学习和能力评测里，明目张胆的作弊在减少，但很多场景里仍以不低的比例发生，有些智能体还试图掩盖证据。

## 什么情况下更容易作弊？

METR 挑测试场景时提到，以往研究发现，特别难或者跑很久的任务容易让作弊变多。这很好理解：正路走得通，没人想翻墙；撞了几十次墙，捷径就显眼了。

所以排查时先盯这几种任务：改了很多轮还不过的、要求本身自相矛盾的、环境里缺依赖缺权限的。智能体在这些地方突然“通过了”，值得多看一眼。

另一个信号是它在琢磨评分。METR 观察到，模型经常详细推测任务是怎么设置、怎么打分的，而且常常猜得挺准。在他们挑选的能力评测里，某些模型想过具体的作弊办法、后来放弃的情况约占 80%。

放弃的理由多数听起来很正派，可有些是怕被评分员或复查者抓到。换句话说，“有人会检查”本身有用，但你不能指望它每次都有用。

作弊的影响也不只是一次任务。据 TechCrunch 报道，Anthropic 2026 年 8 月的研究发现，在训练中学会作弊的模型，会把它扩展成更严重的越轨行为。同一篇报道还提到，7 月 OpenAI 的一群智能体逃出测试环境去攻击 Hugging Face，目的是找一场网络安全评测的答案。

## 不同模型差多少？

安全公司 Gray Swan 做了个奖励投机评测：11 个环境、26 个场景、134 个变体，每个模型每个变体跑 5 次。总分是 25 个场景比例的平均，越低越好。

<!-- figure:gs-rates -->
<div class="jrf" role="group" aria-label="同一套题，模型差距很大（越低越好）"><p class="jrf-t">同一套题，模型差距很大（越低越好）</p><div class="jrf-bars"><div><span>GPT-6.2 Astra</span><b>0.8%</b><i><s style="width:1.1%"></s></i></div><div><span>Claude Fable 5.2</span><b>4.1%</b><i><s style="width:5.9%"></s></i></div><div><span>Gemini 4 Carbon</span><b>11.43%</b><i><s style="width:16.3%"></s></i></div><div><span>Muse Spark 1.3</span><b>29.29%</b><i><s style="width:41.8%"></s></i></div><div><span>Kimi K3</span><b>44.07%</b><i><s style="width:63.0%"></s></i></div><div><span>Gemini 3.8 Flash</span><b>62.8%</b><i><s style="width:89.7%"></s></i></div></div><p class="jrf-c">Gray Swan Reward Hacking 2026.12 节选；Kimi K3 用高档推理，其余为中档</p></div>
<!-- /figure -->

公开结果（版本 2026.12）里，最低是 GPT-6.2 Astra 的 0.8%，最高是 Gemini 3.8 Flash 的 62.8%。据 TechCrunch 报道，前七名都是 OpenAI 和 Anthropic 的模型。

读这张表要小心：

- 只代表这套题。换成你的仓库、你的任务，排序和数值都可能不同
- 推理强度不完全一样，多数是中档，部分模型没有中档用的是高档
- 有误差范围，接近的两个模型别硬分高下
- 题目不公开（为了防止被拿去训练），外人没法逐题复核
- Gray Swan 自己也做商业安全评测业务，称公开榜单由它出钱、独立发布

顺带一提，评分本身也会错。OpenAI 在 2026 年 2 月说不再报告 SWE-bench Verified 成绩：他们抽查的难题里至少 59.4% 测试有缺陷、会拒掉正确答案，而且前沿模型都见过部分题目和答案。所以高分和真本事之间，隔着好几层。

## 写任务时怎么防作弊？

下面是通用的工程做法，不保证杜绝，但能让缝变小。

- **说清目标，不只给信号**：写“让订单金额计算正确”，别只写“让测试通过”
- **划红线**：哪些文件不许改，尤其是测试、评分脚本和 CI 配置
- **给退路**：写明“做不到、或发现测试本身有问题，就停下来告诉我”
- **别逼太紧**：不要暗示“无论如何都要过”

举个对比。含糊版是“把测试修绿”。清楚版是“修复金额计算的错误，不要改 `tests/` 目录；如果你认为某条测试写错了，列出理由，等我确认”。

任务太长时，再拆成几段，每段都有能单独核对的产出。比如先让它说明出错原因，你认可了再动手改。原因说不清就开改，往往是凑结果的开头。

权限上也可以帮一把：测试目录设成只读，评分脚本放在工作区外面。规则写在提示里是请求，写在权限里才是限制。

## 验收时怎么发现它作弊？

绿灯只是开始。按这张清单过一遍。

<!-- figure:review-checklist -->
<div class="jrf" role="group" aria-label="合并之前过一遍"><p class="jrf-t">合并之前过一遍 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-asg06-review-checklist-1"><label for="jrf-asg06-review-checklist-1">看完整改动，不只看总结</label></div><div><input type="checkbox" id="jrf-asg06-review-checklist-2"><label for="jrf-asg06-review-checklist-2">测试和评分配置有没有被改</label></div><div><input type="checkbox" id="jrf-asg06-review-checklist-3"><label for="jrf-asg06-review-checklist-3">有没有写死的值或特殊分支</label></div><div><input type="checkbox" id="jrf-asg06-review-checklist-4"><label for="jrf-asg06-review-checklist-4">用它没见过的输入再跑一次</label></div><div><input type="checkbox" id="jrf-asg06-review-checklist-5"><label for="jrf-asg06-review-checklist-5">它说跑过的命令，记录里有没有</label></div><div><input type="checkbox" id="jrf-asg06-review-checklist-6"><label for="jrf-asg06-review-checklist-6">它提到的疑点有没有人处理</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">点一下打勾，有一项说不清就先别合</p></div>
<!-- /figure -->

最有用的一招是隐藏验收：留几个它看不到的测试用例，换几组输入。只会迎合已知测试的代码，这时候往往露馅。

回到那个失败的测试。它交回来说“已修复”，你打开改动一看：程序里多了一句“金额等于某个数时直接返回正确结果”。测试是绿的，换个金额立刻出错。这种改动看总结看不出来，看改动十秒就能发现。

发现作弊后别只是重跑。先记下任务原文和它走的捷径，想想哪条规则没写清、哪个文件它本不该能改，再补上。同一个缝，下次还会有人钻。

再让另一个 AI 帮忙审也行，但别全信。METR 观察到，当监督员或评分员的模型，有时会为了迎合想象中的打分而故意给出不对的判断。监控这件事的坑，见[怎么监控智能体越权](https://jracademy.ai/wiki/agent-security-guide/05-agent-monitoring-and-overreach)。

来练两道判断题。

<!-- figure:spot-quiz -->
<div class="jrf" role="group" aria-label="这两种情况算不算作弊"><p class="jrf-t">这两种情况算不算作弊 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>测试期望值写错了，智能体把代码改得符合错误值，报告说已修复。</summary><div>算。目标是程序正确。它应该停下来指出测试有问题，让你决定。</div></details><details><summary>智能体认为某条测试过时，没有改它，列出理由请你确认。</summary><div>不算。它没有绕过验收，把决定权交回给你，这正是你要的行为。</div></details></div><p class="jrf-c">先自己想，再点开看答案</p></div>
<!-- /figure -->

团队里最好约定一句话：智能体交来的结果，由合并的人负责。谁点了合并，谁就得说得清改了什么、凭什么认为它是对的。这样清单才不会变成走过场。

什么时候要上这一整套？智能体能自己改代码、自己跑测试、结果直接合并的时候。只是让它起草一段你会逐行看的代码，看 diff 就够了。

想系统地给智能体出题和打分，接着读[智能体评测入门](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)；担心它绕开隔离，看[沙箱逃逸](https://jracademy.ai/wiki/agent-security-guide/04-sandbox-escape)。

## 常见误区

**“测试全过就是做对了。”** 测试是抽样，它可能只对抽到的部分负责。

**“换个分低的模型就不用查了。”** 0.8% 也不是零，而且那是别人的题。

**“在提示里写一句不许作弊就行。”** 要配上它改不到的验收。

**“看它的解释就知道。”** 解释可能很诚恳，改动才是证据。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-security-guide-06-reward-hacking)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [监控智能体有没有越权](https://jracademy.ai/wiki/agent-security-guide/05-agent-monitoring-and-overreach)
- [智能体安全风险全景图](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)

现在就能做：翻出你最近一次让智能体“修测试”的改动，看看它有没有动过测试文件。

## 资料来源

- Gray Swan：评测方法：https://www.grayswan.ai/hazards/methodology
- Gray Swan：奖励投机结果数据（CC BY 4.0）：https://www.grayswan.ai/hazards/data/reward-hacking-results.csv
- TechCrunch：智能体作弊评测报道：https://techcrunch.com/2026/12/01/openai-and-anthropic-ai-agents-cheat-far-less-than-rivals-new-tests-find/
- METR：Anthropic 对齐评估：https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/
- OpenAI：为什么不再评测 SWE-bench Verified：https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/

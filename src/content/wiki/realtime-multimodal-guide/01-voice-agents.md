---
title: "AI 语音智能体怎么做：实时语音和“转文字再回答”怎么选"
wiki: "realtime-multimodal-guide"
order: 1
description: "要对话自然、能随时打断，选实时语音模型；要在中间检查文字、逐段替换组件，选识别、智能体、合成串联。本章讲清两条路线、一通电话的流程、打断处理、延迟成本估法和告知义务。"
---

**快速回答**

想让通话像聊天一样自然、能随时插话，选实时语音模型。想在每一步之间看到文字、做检查、换组件，选“语音转文字，智能体处理，文字转语音”的串联。两条路都能查资料、调工具，差别主要在声音怎么接到大脑上。

- 实时语音：一个会话里听、想、说
- 串联管线：每一段都看得见、换得掉
- 还有一种分工做法：前台模型陪聊，后台智能体干活
- 先定音频架构，再像做文字智能体那样设计流程
- 上线前要告知对方、拿到该拿的同意

## AI 语音智能体到底是什么？

说白了，就是用户开口说话，它能听懂、回答，还能顺手把事办了的程序。办事靠的是“工具调用”，也就是模型按需要去调你写好的函数，比如查空档、改预约。

咱们全章用一个例子：假设你要给一家牙科诊所做电话助手，病人打来说“我想把周四的洗牙改到下周”。它得听清日期，核对身份，查空档，改记录，再把结果念回去。

听起来简单吧？难的是病人会停顿、会改口、背景里还有小孩在喊。文字聊天里打错了能回头改，电话里一句听岔，可能就约到了别的日子。

所以做语音助手，一半功夫在“聊得舒服”，另一半在“事情办对”。

## 实时语音和“转文字再回答”差在哪？

实时语音（speech-to-speech）是模型直接处理声音，自己维持对话状态，也能调工具。OpenAI 的 Realtime API 就是这一类，Google 的 Gemini Live API 也提供低延迟的实时语音。

串联管线像接力赛，分三棒：语音转文字、智能体处理、文字转语音。中间交接的是文字，你可以存下来、过一遍规则，等答案确认没问题了再念出去。

OpenAI 的文档还列了第三种：GPT-Live。它是全双工的，意思是能一边听一边说，像打电话，不像对讲机。推理和工具交给单独的后台，后台干活时用户可以继续讲。

<!-- figure:three-ways -->
<div class="jrf" role="group" aria-label="三种接法的差别，在于谁负责想"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">三种接法的差别，在于谁负责想</p><div class="jrf-cards"><div class="t-coral"><b>实时语音</b><span>一个模型听、想、说</span><ul><li>适合自然对话</li><li>支持打断和调工具</li></ul></div><div class="t-sky"><b>串联管线</b><span>转文字、处理、转语音</span><ul><li>中间文字可检查</li><li>每段可单独替换</li></ul></div><div class="t-mint"><b>GPT-Live</b><span>前台对话，后台干活</span><ul><li>全双工</li><li>可沿用现有文字流程</li></ul></div></div><p class="jrf-c">依据 OpenAI 语音智能体文档对三种架构的划分。</p></div>
<!-- /figure -->

## 什么时候该选哪一种？

先问自己一句：我最怕出什么错？

怕对话别扭、反应慢、插不上话，就从实时语音开始。OpenAI 建议需要打断、首段声音要快、轮流说话要自然的场景用 Realtime API。

怕说错话、要留文字记录、想在回答前做合规检查，就用串联。哪一段不好用，单独换掉就行。

手里已经有一套跑得好的文字智能体，可以看看 GPT-Live 的做法：原来的业务逻辑和工具留着，语音只当新的入口。

诊所这个例子里，如果改预约的规则很严，串联更让人睡得着。如果病人多是边想边说，实时语音的体验会舒服很多。拿不准就两条都做个小样，用同一批场景比。

反过来，如果用户只是发一段录音、不急着等回话，就没必要上实时会话，录音转文字再处理就够了。

## 一通电话从接起到挂断，发生了什么？

以实时会话为例。浏览器里的常见流程是：你的服务器先生成一个短期密钥，前端用它建立会话，浏览器走 WebRTC（专为实时音视频设计的连接方式），服务器端走 WebSocket（一条保持不断的双向通道）。

接电话线路的话，可以看服务器对服务器的连法。Google 文档提到，这种方式适合电话网关和在服务端执行工具。正式的 API 密钥留在后端，别塞进前端代码。

<!-- figure:one-call -->
<div class="jrf" role="group" aria-label="改预约的电话里，先改成功，再开口确认"><p class="jrf-t">改预约的电话里，先改成功，再开口确认</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">病人</i><u aria-label="发给">→</u><i class="t-sky">语音助手</i></span><span>想把周四的洗牙改到下周</span></li><li><span class="jrf-who"><i class="t-sky">语音助手</i><u aria-label="发给">→</u><i class="t-coral">病人</i></span><span>说明自己是 AI，核对身份</span></li><li><span class="jrf-who"><i class="t-sky">语音助手</i><u aria-label="发给">→</u><i class="t-mint">预约系统</i></span><span>查询下周空档</span></li><li><span class="jrf-who"><i class="t-mint">预约系统</i><u aria-label="发给">→</u><i class="t-sky">语音助手</i></span><span>返回可选时间</span></li><li><span class="jrf-who"><i class="t-coral">病人</i><u aria-label="发给">→</u><i class="t-sky">语音助手</i></span><span>插话：周二不行，要周三</span></li><li><span class="jrf-who"><i class="t-sky">语音助手</i><u aria-label="发给">→</u><i class="t-mint">预约系统</i></span><span>按周三修改预约</span></li><li><span class="jrf-who"><i class="t-mint">预约系统</i><u aria-label="发给">→</u><i class="t-sky">语音助手</i></span><span>返回修改成功</span></li><li><span class="jrf-who"><i class="t-sky">语音助手</i><u aria-label="发给">→</u><i class="t-coral">病人</i></span><span>复述新时间并确认</span></li></ol><p class="jrf-c">从上往下读，这是牙科诊所场景的一种接法。</p></div>
<!-- /figure -->

注意倒数第二步：它说“改好了”之前，系统里得真的改好了。OpenAI 的评测建议也专门提到，要核对口头确认和实际完成的动作是否一致。

权限和业务记录由你的应用管，别指望模型自觉。说话风格写进语音模型的提示词，业务规则放在后台。

### 打断和静音检测怎么处理？

打断（barge-in）就是机器正说着，用户插话，它得停下来听。静音检测常叫 VAD（语音活动检测），负责判断“这人说完了没有”。

判得太急，病人刚说“下周……”喘口气就被抢话。判得太慢，电话里一片安静，对方会以为断线了。

Gemini Live 1 支持自动或手动 VAD。GPT-Live-1.2 给了一个 `speech_eagerness` 参数，调高接话更快，调低给用户更多思考时间。

测的时候别只在安静的房间里对着好麦克风念稿。换口音、加噪声、中途改口、报一串号码，这些才是真实电话。

还有个小细节：查空档要几秒时，先说一句“我查一下”能缓解尴尬。但这句应答不算回答，计时要分开记。

## 成本和延迟怎么估？

这里不报单价，价格会变，以各家定价页为准。先看清计费单位：同一页文档里，Gemini Live 1 按 token（模型计量文本和音频的小单位）算，Gemini Live Duplex 1 按会话分钟数加思考 token 算。

估算可以这么做：录几通有代表性的测试对话，记下时长和实际用量，乘上定价页单价，再乘每月通话量。串联管线要把三段分别算。别忘了工具接口、电话线路这些模型之外的开销。

延迟要量用户的体感：从说完到听见有用的回答隔多久。看中位数，也看第 95 百分位，也就是最慢那一小撮电话的门槛。

优化时一次只改一个变量。快了之后，回头查任务成功率和工具调用有没有变差。更系统的做法见[智能体评测](https://jracademy.ai/wiki/ai-agent-guide/section/production/evals)。

### 怎么知道它做得好不好？

OpenAI 建议把“对话”和“任务”分开看。对话顺不顺是一回事，预约有没有存对是另一回事。每个测试场景先写好预期结果、该调哪个工具、允许做什么。

测试可以分三步加难度。先用合成语音说单句，输入固定，方便反复比较。再放真人录音，看不同嗓音、麦克风和停顿的影响。最后找一个模拟来电的程序连续聊，中途追问、改需求、打断。

分数之外，一定要找人戴上耳机听几通。名字念得对不对、语气赶不赶、停顿别不别扭，耳朵一听就知道。

音频、事件记录、工具返回和系统最终状态都存好。出问题时，你才分得清是没听清、想错了，还是工具挂了。涉及真实来电人的录音，先确认拿到了同意。

## 要不要告诉对方这是 AI？录音呢？

建议开场就说清楚：先报上自己是 AI 助手，会不会录音，想转人工怎么办。

OpenAI 在 Realtime 文档里写明，使用者要自己负责合规，包括取得必要的同意、遵守拒接来电名单、呼叫时段和退订要求，以及做出必要的披露。

具体哪些地方要求什么、录音要几方同意，本章用的官方页面没写，各地规则不同。这不是法律意见，上线前按来电人和你公司所在地去查，可以从[澳洲的 AI 规则](https://jracademy.ai/wiki/ai-rules-for-developers/03-australia-ai-rules)这类章节起步。

<!-- figure:go-live -->
<div class="jrf" role="group" aria-label="上线前逐项打勾，漏一项都可能出事"><p class="jrf-t">上线前逐项打勾，漏一项都可能出事 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-rmg01-go-live-1"><label for="jrf-rmg01-go-live-1">开场说明对方是 AI</label></div><div><input type="checkbox" id="jrf-rmg01-go-live-2"><label for="jrf-rmg01-go-live-2">录音和数据处理的同意已确认</label></div><div><input type="checkbox" id="jrf-rmg01-go-live-3"><label for="jrf-rmg01-go-live-3">呼叫时段、拒接名单和退订要求已核对</label></div><div><input type="checkbox" id="jrf-rmg01-go-live-4"><label for="jrf-rmg01-go-live-4">用户随时能转人工</label></div><div><input type="checkbox" id="jrf-rmg01-go-live-5"><label for="jrf-rmg01-go-live-5">密钥只在后端，前端用短期密钥</label></div><div><input type="checkbox" id="jrf-rmg01-go-live-6"><label for="jrf-rmg01-go-live-6">口头确认和系统记录一致</label></div><div><input type="checkbox" id="jrf-rmg01-go-live-7"><label for="jrf-rmg01-go-live-7">噪声、口音、改口都测过</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">点一下可以勾选。合规要求以当地规则为准。</p></div>
<!-- /figure -->

## 常见误区

- **实时语音一定更好。** 它胜在自然，串联胜在可控，看你怕什么错。
- **能说得顺就算做好了。** 预约有没有存对，要单独验。
- **打断只是体验问题。** 用户改口时后台可能还在按旧要求干活，这种情况要测。
- **中文效果和英文一样。** Gemini Live Duplex 1 文档写明主要针对英文优化，其他语言表现可能不同。选型前用你的语言实测。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Frealtime-multimodal-guide-01-voice-agents)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 想让助手同时看见画面，读[实时视觉模型怎么用](https://jracademy.ai/wiki/realtime-multimodal-guide/02-realtime-vision)。
- 想让它去操作软件，读[AI 操作电脑是怎么做到的](https://jracademy.ai/wiki/realtime-multimodal-guide/03-computer-use-agents)。
- 工具接入的常用协议见 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。

今天就能做的一件事：写下五句病人最可能说的话，其中两句带改口，留着当第一批测试用例。

## 资料来源

- OpenAI Voice agents：https://developers.openai.com/api/docs/guides/voice-agents
- OpenAI Realtime API 入门：https://developers.openai.com/api/docs/guides/realtime
- Google Gemini Live API 概览：https://ai.google.dev/gemini-api/docs/live
- OpenAI GPT-Live-1.2 发布文章：https://openai.com/index/introducing-gpt-live-1-2/

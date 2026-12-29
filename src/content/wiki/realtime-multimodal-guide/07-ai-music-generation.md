---
title: "AI 音乐生成怎么用：从一段录音到能用的配乐，版权要看哪里"
wiki: "realtime-multimodal-guide"
order: 7
description: "写清曲风、情绪、速度、结构和乐器，可以从自己的录音起步，再分段、分轨修改。商用前查清套餐条款、下载要求和发布平台规则，纯靠提示词生成的内容在美国难获版权保护。"
---

**快速回答**

用 AI 做配乐，抓住四件事：把要求写具体、有录音就拿录音当起点、按段落和乐器改、发布前查条款。能生成和能商用是两件事。这里讲的是规则梳理，不是法律意见。

- 提示词写曲风、情绪、速度、结构、乐器，不写“模仿某歌手”
- 上传录音前确认你有权使用，各家能收的音频类型也不同
- 免费档和付费档的使用权可能完全不一样
- 版权保护看人做了多少，只打提示词在美国不够

## AI 音乐生成能做到什么程度？

现在的工具能生成带人声或纯器乐的完整曲子，还能回头改某一段。比如 Google 的 Lyria 4，官方写的长度是约 45 秒到 5 分钟，48kHz 立体声。

它会先做一份带时间戳的歌曲规划：前奏、主歌、副歌、桥段，再到速度和配器。所以你能说“只改副歌”，不用整首重抽。

全章用一个例子：假设你要给自己的教学短视频配一段轻快的背景音乐，手上只有一段手机录的吉他。

## 什么时候适合用，什么时候别用？

适合的：短视频和课件的背景乐、游戏原型的占位音乐、把一段哼得出来的想法快速听成小样。这些场景要的是“气氛对”，改几版也不心疼。

要慎重的：品牌主题曲这种需要长期独占的声音，打算靠版权维权的作品，还有任何想听起来“像某位歌手”的东西。前两个卡在版权能不能成立，最后一个容易被拦或惹麻烦。

拿教学视频来说，它属于第一类。配乐的任务是垫在旁白下面，别抢戏。如果听完你记住了旋律却没记住讲了什么，那这版就太满了。

## 怎么描述你想要的音乐？

别只写“好听的背景音乐”。这就像跟理发师说“剪好看点”，结果全凭缘分。Lyria 的最佳实践是点名乐器、BPM、调式、情绪和结构。

- **曲风**：民谣、电子、R&B，可以加年代
- **情绪**：温暖、紧张、轻松
- **速度**：BPM 就是每分钟多少拍，数字越大越赶
- **结构**：几秒进鼓、哪里到高潮
- **乐器**：木吉他、钢琴、沙锤，写具体
- **人声**：要不要唱；做背景乐就明确写纯器乐

例子可以这样写：“轻快的木吉他民谣，纯器乐，中速偏快，前 5 秒只有吉他，之后加轻打击乐，适合教学视频旁白，不抢人声。”

想写歌词的话，用 `[Verse]`、`[Chorus]`、`[Bridge]` 标出段落。想指定某个歌手的味道，改成描述风格：年代、配器、嗓音特点。Lyria 文档说模仿特定艺人或现成歌曲的请求可能被拦。

## 能不能从自己的一段录音开始？

可以，但先看清你用的是哪个入口。这里官方说法有个时间差。

Google 的发布文章介绍了从哼唱、人声片段起步的玩法。可接口文档写的是：Lyria 4 API 只收纯器乐，带唱、说话或哼唱的上传会被拦。发布文章也注明 API 的人声上传是后续功能。

做接口开发以接口文档为准。吉他录音没问题，一次传一段 WAV 或 MP3，最短 3 秒。

ElevenLabs 的做法叫 Audio Reference：传一段大约 30 秒以内的参考音频，影响音色、配器、速度和情绪。官方写明它不复制也不混音原曲，出来的是新作品，付费套餐可用。

如果你用它的接口，留意一下型号：`music_v1` 已弃用，计划在 2027 年 1 月 31 日移除。

顺手提一句，ChatGPT 和 Codex 里的声音生成只做器乐，不做歌曲和演唱，也不接受音频输入。想从录音起步得换工具。

### 生成之后怎么分轨和修改？

分轨（stem）就是把一首歌拆开看：鼓是一条、贝斯是一条、人声是一条。改哪条动哪条。

<!-- figure:workflow -->
<div class="jrf" role="group" aria-label="从一段吉他录音到能发布的配乐"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">从一段吉他录音到能发布的配乐</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>备素材</b><span>录一段自己弹的吉他。</span></li><li class="t-sky"><span class="jrf-n">2</span><b>写要求</b><span>曲风、情绪、速度、结构、乐器。</span></li><li class="t-mint"><span class="jrf-n">3</span><b>生成初版</b><span>听整体方向对不对。</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>分段分轨改</b><span>换鼓、改结尾、删多余乐器。</span></li><li class="t-bubblegum"><span class="jrf-n">5</span><b>查条款</b><span>确认套餐、下载和发布规则。</span></li></ol><p class="jrf-c">每一轮只改一件事，改完听一遍</p></div>
<!-- /figure -->

Lyria 4 支持改某个时间段、续写和插入段落，也能隔离、删除、增加或替换一条乐器轨。接口每次只处理一条分轨，返回的是一条立体声音轨，要改多处就一轮轮接着改。

官方也承认，密集混音里很短的局部微调、细的混音处理、复杂的拍号变化和部分语言的发音还在改进。精修还是得进音频软件。

## 商用前要看哪几条条款？

先问自己：我是哪个套餐，这首歌是怎么拿到手的。以 Suno 为例，它的服务条款写得很细。

<!-- figure:terms -->
<div class="jrf" role="group" aria-label="在 Suno，免费和付费能做的事差很多"><p class="jrf-t">在 Suno，免费和付费能做的事差很多</p><div class="jrf-cards"><div class="t-coral"><b>免费或基础档</b><ul><li>输出只能个人、非商业使用</li></ul></div><div class="t-sky"><b>Pro 或 Premier</b><ul><li>Suno 把它拥有的输出权利转给你</li><li>商用需先按额度下载</li><li>不保证产生版权</li><li>已下载内容的商用权不因退订失效</li></ul></div><div class="t-mint"><b>Remix</b><ul><li>和二创者共同拥有</li><li>只限个人、非商业</li><li>付费档也一样</li></ul></div></div><p class="jrf-c">依据 Suno 服务条款，2026 年 9 月 3 日生效版</p></div>
<!-- /figure -->

“下载”这一步容易漏。按 Suno 条款，商业使用的前提是通过它认可的渠道取得下载；录屏、抓流拿到的不算。

另外，条款里你还给了 Suno 一份范围很广、永久且不可撤销的内容使用许可。上传的东西如果敏感，先想清楚。

ElevenLabs 的文档称 Eleven Music 适用于几乎所有商业用途，具体各套餐怎么算，要看它的音乐条款。“几乎所有”不等于全部。

同一套问题可以拿去问任何一家：

<!-- figure:check -->
<div class="jrf" role="group" aria-label="发布前勾一遍，缺一项就先别发"><p class="jrf-t">发布前勾一遍，缺一项就先别发 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-rmg07-check-1"><label for="jrf-rmg07-check-1">生成时的套餐允许我这个用途</label></div><div><input type="checkbox" id="jrf-rmg07-check-2"><label for="jrf-rmg07-check-2">按平台要求下载了成品</label></div><div><input type="checkbox" id="jrf-rmg07-check-3"><label for="jrf-rmg07-check-3">上传过的录音和歌词我有权使用</label></div><div><input type="checkbox" id="jrf-rmg07-check-4"><label for="jrf-rmg07-check-4">没有模仿真实歌手的声音</label></div><div><input type="checkbox" id="jrf-rmg07-check-5"><label for="jrf-rmg07-check-5">保存了提示词、原始录音和修改记录</label></div><div><input type="checkbox" id="jrf-rmg07-check-6"><label for="jrf-rmg07-check-6">看过发布平台的 AI 音乐规则</label></div><div><input type="checkbox" id="jrf-rmg07-check-7"><label for="jrf-rmg07-check-7">按要求保留元数据并标明 AI 生成</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">适用于任何 AI 音乐工具</p></div>
<!-- /figure -->

## 纯 AI 生成的歌有版权吗？

拿到平台的使用权，和这首歌受版权保护，是两回事。Suno 自己的帮助页就写了：授予商用权不保证有版权保护。

美国版权局 2025 年 1 月发布的报告认为：只有人类决定了足够的表达性内容时，AI 产出才能受保护。单纯提供提示词不够。

可能算数的情况包括：你自己创作的部分在成品里听得出来，或者你对产出做了有创意的编排和修改。用 AI 辅助创作本身，不会让整件作品失去资格。

这是美国的立场，别的国家和地区要单独查。想多看一点，读 [AI 训练数据和版权](https://jracademy.ai/wiki/ai-rules-for-developers/05-copyright-and-training-data)。

实用建议：留好原始录音、每一版提示词、你改过什么。以后要说明“这部分是我做的”，拿得出东西。

### 发到 YouTube 要注意什么？

YouTube 在 2026 年 12 月 4 日宣布了三项变化，和 AI 音乐直接相关：

- 正在逐步把完全由 AI 生成的歌曲排除在订阅收入分成之外
- AI 起了重要作用的歌曲，会在 YouTube 和 YouTube Music 上打标签
- 推出歌声检测工具，参与的艺人可以申请移除模仿自己声音的内容

注意第一条说的是订阅分成。广告等其他收入怎么算，那篇公告没写。

配乐类视频也别藏着掖着。Lyria 输出带 SynthID 水印和 C2PA 元数据，文档要求分发时保留元数据，并告诉听众这是 AI 生成。标识的门道见 [AI 生成内容要怎么标](https://jracademy.ai/wiki/ai-rules-for-developers/06-ai-content-labels)。

## 常见误区

**“我付过费，以前做的歌也能商用了。”** 别这么假设。按条款区分歌是在什么档位下生成和下载的。

**“能商用就是我有版权。”** 使用权来自合同，版权来自法律，要分开核对。

**“点名模仿某位歌手更容易出效果。”** 可能直接被拦，发布后还可能被投诉。描述风格就好。

**“Suno 上的二创，付费用户可以随便卖。”** Suno 的 Remix 是双方共有，并且只限个人非商业用途，什么套餐都一样。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Frealtime-multimodal-guide-07-ai-music-generation)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 配乐要配画面，看 [AI 视频生成和世界生成怎么选](https://jracademy.ai/wiki/realtime-multimodal-guide/06-video-and-world-generation)
- 想做会开口说话的应用，看 [AI 语音智能体怎么做](https://jracademy.ai/wiki/realtime-multimodal-guide/01-voice-agents)
- 今天就能做的一件事：录 10 秒你想要的节奏，再按上面六项写一版提示词

## 资料来源

- Google Lyria 4 发布文章：https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/
- Gemini API 音乐生成文档：https://ai.google.dev/gemini-api/docs/music-generation
- ElevenLabs Eleven Music 文档：https://elevenlabs.io/docs/overview/capabilities/music
- Suno 服务条款：https://suno.com/terms
- Suno 付费订阅权利说明：https://help.suno.com/en/articles/9601665
- OpenAI 声音生成帮助页：https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex
- YouTube 官方博客：https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/
- 美国版权局公告：https://www.copyright.gov/newsnet/2025/1060.html

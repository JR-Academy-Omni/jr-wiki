---
title: "AI 生成内容要怎么标：可见标识、C2PA 和 SynthID 各能证明什么"
wiki: "ai-rules-for-developers"
order: 6
description: "AI 内容标识分三层：看得见的标签、文件里的内容凭证、藏在像素和声音里的水印。它们各有丢失的方式，没检测到也不代表是真的。欧盟、中国和加州的要求对象也不一样，发布前要按角色逐条核对。"
---

**快速回答**

靠一层不够。给人看的用可见标签，给机器读的用 C2PA 内容凭证和水印，发布后再回读检查。标识能说明内容和某个工具或记录有关系，不能证明内容是真的；没有标识，同样不能证明它不是 AI 做的。

- 可见标签最直观，也最容易被裁掉
- C2PA 信息详细、能发现改动，但截图或转格式可能整个丢掉
- 水印跟着像素和声音走，扛得住一些改动，扛不住大改
- 欧盟、中国、加州的义务落在不同角色身上

本文不是法律意见，上线前请按目标市场核对原文。

## AI 内容标识到底有哪几层？

想象你寄一个包裹。外面贴的快递单是给人看的，箱子里的发货清单记着来龙去脉，商品上的暗记则是拆了箱也还在。

AI 内容标识差不多就是这三层。下面用一个例子串起来：假设你要做一个给小店生成海报和宣传短视频的工具。

<!-- figure:three-layers -->
<div class="jrf" role="group" aria-label="三层标识各管一段，叠着用才稳"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">三层标识各管一段，叠着用才稳</p><ol class="jrf-layers"><li class="t-coral"><b>可见标识</b><span>画面文字、语音提示、页面说明，给人看</span><em>人</em></li><li class="t-sky"><b>内容凭证 C2PA</b><span>文件里带签名的生成和编辑记录，给工具读</span><em>元数据</em></li><li class="t-mint"><b>水印</b><span>信号做进像素、声音或用词里，靠专门检测器</span><em>内容本身</em></li></ol><p class="jrf-c">越靠下越不显眼。每层都有丢失或失效的可能。</p></div>
<!-- /figure -->

可见标识就是画面上的“AI 生成”字样、语音提示、页面上的说明。它的好处是谁都看得懂，坏处是裁一刀可能就没了。

## C2PA 内容凭证能证明什么？

C2PA 是一套开放标准，用它写下的记录叫 Content Credentials，可以理解成文件的“履历”：用什么工具生成、做过哪些编辑，并用数字签名封起来。

内容或记录被改过，加密指纹就对不上，能被发现。相机厂商和新闻机构也在用它，所以它不是 AI 专用。

它的边界要记牢。C2PA 的说明写得很直白：光靠来源信息，判断不了内容是否真实、准确。它能告诉你记录是否完整、签名是否来自信任名单上的一方。

另外，履历可以被撕掉。截图、转格式、平台处理都可能让元数据消失。C2PA 的办法叫持久凭证：再配水印或指纹匹配，把丢掉的记录找回来。

### 水印和 SynthID 又是怎么回事？

水印是把信号直接做进内容本身，人看不出、听不出，检测器能认。SynthID 是 Google DeepMind 的一种水印技术，覆盖图片、音频、文字和视频。

文字水印的思路很巧：模型写字时本来就在几个候选词之间挑，水印悄悄调整挑法，整段看下来形成可检测的规律。

Google 自己称，图片水印的设计目标是扛住裁剪、滤镜、有损压缩等改动。这是厂商说法。

OpenAI 的帮助页面说得更保守：它用到的水印能扛常见改动，但大幅裁剪、压缩、大段改写或翻译，都可能让水印检测不出来。短文本和代码也很难检测。

两家的检测工具也有范围。OpenAI 的工具只认和它自家工具相关的信号，别家模型的内容不在设计范围内。

<!-- figure:how-lost -->
<div class="jrf" role="group" aria-label="每一层都有自己的丢法"><p class="jrf-t">每一层都有自己的丢法 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-arfd06-how-lost" id="jrf-arfd06-how-lost-1" checked><label for="jrf-arfd06-how-lost-1">可见标识</label><input type="radio" name="jrf-arfd06-how-lost" id="jrf-arfd06-how-lost-2"><label for="jrf-arfd06-how-lost-2">C2PA</label><input type="radio" name="jrf-arfd06-how-lost" id="jrf-arfd06-how-lost-3"><label for="jrf-arfd06-how-lost-3">水印</label><div class="t-coral"><b>裁掉或遮住</b><span>看得见，也就改得着</span><ul><li>裁剪画面</li><li>只转发其中一段</li></ul><em>页面说明和文件内标识要同时有。</em></div><div class="t-sky"><b>元数据丢失</b><span>记录可以和文件分离</span><ul><li>截图</li><li>转格式</li><li>平台处理上传文件</li></ul><em>可配合水印或指纹找回记录。</em></div><div class="t-mint"><b>检测不出</b><span>扛常见改动，扛不住大改</span><ul><li>大幅裁剪或压缩</li><li>大段改写或翻译</li><li>文本太短或是代码</li></ul><em>依据 OpenAI 对自家水印的说明。</em></div></div><p class="jrf-c">点开看什么操作会让它失效，以及还能怎么补。</p></div>
<!-- /figure -->

## 没检测到标识，是不是就说明是真的？

不是。这是最容易掉进去的坑。

查不到信号，可能是内容生成得比功能上线早、用了不支持的产品、元数据在传输中被删，或者水印被改坏了。也可能它本来就出自另一家模型。

查到了也别想多。它只说明这份内容经过某个工具处理，不说明改了多少、谁拥有版权、内容是否属实。

所以对用户的文案要克制。写“检测到某某来源信号”可以，写“已认证为真实”不行。

版权那部分看 [训练数据和版权](https://jracademy.ai/wiki/ai-rules-for-developers/05-copyright-and-training-data)。

<!-- figure:quiz -->
<div class="jrf" role="group" aria-label="检测结果只能说明一部分事情"><p class="jrf-t">检测结果只能说明一部分事情 <small>先自己想，再点开看</small></p><div class="jrf-reveal"><details><summary>图片查不到任何标识，是实拍吧？</summary><div>不能这么说。标识可能被剥掉、水印被改坏，或来自不支持的工具。</div></details><details><summary>查到了 AI 工具的水印，整张图都是 AI 画的？</summary><div>不一定。只说明经过该工具处理，看不出改了多少。</div></details><details><summary>C2PA 验证通过，图里的事就是真的？</summary><div>不是。它验证记录和签名，不判断内容是否属实。</div></details></div><p class="jrf-c">先自己判断，再点开看。</p></div>
<!-- /figure -->

## 欧盟对谁有要求？

看 AI 法案第 50 条，它把角色分成两类：提供方（做出生成系统的人）和部署方（拿系统来用的机构或个人）。

- 提供方：生成的音频、图片、视频、文字要做机器可读标记，可被检测出来
- 提供方：直接和人对话的系统要让人知道对面是 AI，除非情况本来就一眼能看出
- 部署方：发布深度伪造（像真人真事、会让人误以为真的图音视频）要披露
- 部署方：发布向公众通报公共事务的 AI 文字也要披露；经过人工审核并有人承担编辑责任的除外

第 50 条从 2026 年 8 月 2 日起适用。后来的简化法案给了个缓冲：2026 年 8 月 2 日之前已上市的系统，标记义务推迟到 2026 年 12 月 2 日。这个日子现在也过了。

明显属于艺术创作或讽刺类的作品，深度伪造的披露方式可以放轻，不破坏观看体验。另有一份自愿签署的透明度行为准则，但第 50 条本身是法律义务。

## 中国的标识办法要求什么？

《人工智能生成合成内容标识办法》自 2025 年 9 月 1 日起施行，适用于符合算法推荐、深度合成、生成式 AI 相关规定情形的网络信息服务提供者。

它把标识分成两种：用户能明显感知的显式标识，和写进文件数据的隐式标识。

- 生成服务：在文件元数据里加隐式标识；属于深度合成规定指明的情形时，还要加显式标识
- 传播平台：核验元数据，结合用户声明和检测结果，在内容旁做提示
- 应用商店：上架审核时核验 AI 应用的标识材料
- 用户：发布生成内容要主动声明；任何人不得恶意删除、篡改、伪造标识

数字水印是鼓励，官方答记者问说明不作强制要求。同时还发布了一项强制性国家标准，做具体方法要一起看。

更多背景看 [中国的 AI 规则](https://jracademy.ai/wiki/ai-rules-for-developers/02-china-ai-rules)。

### 加州呢？

加州 AI Transparency Act 在 2026 年 9 月 30 日经 SB 1000 修订。据 Latham & Watkins 律所解读，公开可用的生成系统提供者，不再看用户数门槛。

要求的重点是机器可读的隐藏标识，针对图片、视频、音频，内容包括提供者名称、系统名称和版本信息、时间、唯一标识等。可见标识选项不再是强制项。提供者还要给出验证工具。

月独立用户超过 200 万的大型平台另有义务：让用户能查看来源信息，不得故意剥除。修订条款 2027 年 1 月 1 日生效。

留意一点：网上的委员会分析文件是法案通过前的版本，读的时候别把“拟修改”当成现行条文。

## 发布流程该怎么做？

回到海报工具。比较稳的做法是在生成那一刻就打标，而不是发布前人工补。

你用的模型接口可能已经带了信号。比如 OpenAI 说，用它 API 生成的图片带 Content Credentials 和 SynthID。但你的后端一压缩、一转格式，元数据可能就没了，所以要在最终成品上回读。

<!-- figure:release-checklist -->
<div class="jrf" role="group" aria-label="发布前后各查一遍，别只信生成时打过标"><p class="jrf-t">发布前后各查一遍，别只信生成时打过标 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-arfd06-release-checklist-1"><label for="jrf-arfd06-release-checklist-1">列出目标市场和自己的角色</label></div><div><input type="checkbox" id="jrf-arfd06-release-checklist-2"><label for="jrf-arfd06-release-checklist-2">生成时写入机器可读标记</label></div><div><input type="checkbox" id="jrf-arfd06-release-checklist-3"><label for="jrf-arfd06-release-checklist-3">需要披露的内容加可见标识</label></div><div><input type="checkbox" id="jrf-arfd06-release-checklist-4"><label for="jrf-arfd06-release-checklist-4">转码压缩后回读元数据</label></div><div><input type="checkbox" id="jrf-arfd06-release-checklist-5"><label for="jrf-arfd06-release-checklist-5">发布后下载成品再检测一次</label></div><div><input type="checkbox" id="jrf-arfd06-release-checklist-6"><label for="jrf-arfd06-release-checklist-6">记录模型、时间、稿件版本和文件哈希</label></div><div><input type="checkbox" id="jrf-arfd06-release-checklist-7"><label for="jrf-arfd06-release-checklist-7">不向用户承诺检测结果等于真假</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">工程建议清单，具体义务以目标市场原文为准。</p></div>
<!-- /figure -->

什么时候可以从简？纯内部草稿、不对外发布时，标清楚文件名和版本就够用。只要对公众发布，尤其涉及真人形象、声音或公共事务，就按目标市场的规则走完整流程。

## 常见误区

**“加了角落里的小字就合规了。”** 有些规则还要机器可读标记，可见文字代替不了。

**“有 C2PA 就代表内容可信。”** 它保证记录没被偷改，不保证画面里的事是真的。

**“水印永远去不掉。”** 厂商自己都说明了会检测失败的情形。

**“我只是调接口，标识和我无关。”** 你可能是部署方、服务提供者或发布者，义务要按角色查。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-rules-for-developers-06-ai-content-labels)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 欧盟的整体时间表看 [欧盟 AI 法案](https://jracademy.ai/wiki/ai-rules-for-developers/01-eu-ai-act)
- 美国各层规则看 [美国的 AI 规则](https://jracademy.ai/wiki/ai-rules-for-developers/04-us-ai-rules)

今天就能做的事：拿你产品导出的一张图，走一遍压缩、截图、上传再下载，看看标签和元数据还剩什么。

## 资料来源

- C2PA 规范说明：https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html
- C2PA 常见问题：https://c2pa.org/faqs/
- Google DeepMind SynthID：https://deepmind.google/models/synthid/
- OpenAI 来源信号帮助页：https://help.openai.com/en/articles/8912793-c2pa-in-chatgpt-images
- 欧盟 AI 法案第 50 条：https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50
- 欧盟 AI 内容透明度行为准则：https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content
- 欧洲议会 AI 简化法案进度页：https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-omnibus-on-ai
- 人工智能生成合成内容标识办法：https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm
- 标识办法答记者问：https://www.cac.gov.cn/2025-03/14/c_1743654685896173.htm
- Latham & Watkins 加州 AI 法律解读：https://www.lw.com/admin/upload/SiteAttachments/Newest-Slate-of-AI-Laws-Keeps-California-at-the-Forefront-of-US-Regulation.pdf
- 加州众议院委员会 SB 1000 分析：https://apcp.assembly.ca.gov/media/1177

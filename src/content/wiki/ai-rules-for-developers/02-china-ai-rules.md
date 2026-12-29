---
title: "中国的 AI 规则有哪些：人工智能法草案、生成式 AI 办法和内容标识"
wiki: "ai-rules-for-developers"
order: 2
description: "现在要遵守的主要是生成式人工智能服务管理暂行办法和人工智能生成合成内容标识办法，以及配套强制性国家标准。人工智能法还只是草案，刚提请初次审议，尚未生效。本章讲清适用范围和要做的事。"
---

**快速回答**

面向中国境内公众提供生成式 AI 服务，现在主要看两份已经施行的办法：《生成式人工智能服务管理暂行办法》和《人工智能生成合成内容标识办法》。《人工智能法》目前只是草案。

- 《暂行办法》自 2023 年 8 月 15 日起施行
- 《标识办法》和配套强制性国家标准自 2025 年 9 月 1 日起实施
- 《人工智能法（草案）》2026 年 12 月 28 日提请初次审议，还不是法律
- 只做内部研发、不向境内公众提供服务，《暂行办法》不适用

本章只讲这几份文件，帮开发者建立地图，不是法律意见。上线前请让懂中国法规的律师看一遍，个人信息、网络安全、数据安全等法律也要另查。

## 中国现在有哪些 AI 规则？

最容易搞混的是“新闻里的法”和“今天要守的规定”。一张图分清：

<!-- figure:layers -->
<div class="jrf" role="group" aria-label="今天要守的是两份办法和一份国家标准"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">今天要守的是两份办法和一份国家标准</p><ol class="jrf-layers"><li class="t-coral"><b>人工智能法（草案）</b><span>2026 年 12 月 28 日提请初次审议</span><em>未生效</em></li><li class="t-sky"><b>生成式 AI 暂行办法</b><span>管向境内公众提供的生成服务</span><em>已施行</em></li><li class="t-mint"><b>内容标识办法</b><span>管显式标识和隐式标识</span><em>已施行</em></li><li class="t-sunshine"><b>标识方法国家标准</b><span>强制性标准，规定具体怎么打标</span><em>已实施</em></li></ol><p class="jrf-c">从上到下：还在审议的草案，到已经实施的具体要求</p></div>
<!-- /figure -->

打个比方：办法和国家标准是已经立起来的路牌，草案是还在开会讨论的新路规划图。你可以提前看图，但开车得按路牌走。

本章贯穿的例子：假设你做了一个写作助手，能生成文章和配图，打算给中国境内的用户注册使用。

## 人工智能法草案是什么状态？

据新华社 2026 年 12 月 28 日报道，《中华人民共和国人工智能法（草案）》当天提请十四届全国人大常委会第二十六次会议初次审议。草案共 6 章 81 条。

报道里介绍的方向包括：促进发展、分级分类治理、监管体系、国际合作，以及对不履行安全义务等行为明确法律责任。

我们查到的资料只有内容概述，没看到条文全文。所以别急着照着传言改产品，也别相信“新法已经规定你必须怎样”。初次审议之后内容还可能改，什么时候通过、什么时候施行，资料里都没写。

## 生成式 AI 办法管谁？

《暂行办法》第二条划得很清楚：利用生成式 AI 技术，向中华人民共和国境内公众提供生成文本、图片、音频、视频等内容的服务，适用本办法。

“提供者”也包括通过开放接口（API）提供服务的组织和个人。也就是说，你没做网页，只卖接口给别人调用，一样可能是提供者。

下面这些情形要分开看：

<!-- figure:scope -->
<div class="jrf" role="group" aria-label="关键看有没有向境内公众提供生成服务"><p class="jrf-t">关键看有没有向境内公众提供生成服务 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-arfd02-scope" id="jrf-arfd02-scope-1" checked><label for="jrf-arfd02-scope-1">公开服务</label><input type="radio" name="jrf-arfd02-scope" id="jrf-arfd02-scope-2"><label for="jrf-arfd02-scope-2">内部研发</label><input type="radio" name="jrf-arfd02-scope" id="jrf-arfd02-scope-3"><label for="jrf-arfd02-scope-3">境外服务</label><input type="radio" name="jrf-arfd02-scope" id="jrf-arfd02-scope-4"><label for="jrf-arfd02-scope-4">特定行业</label><div class="t-coral"><b>适用</b><span>向境内公众提供生成文字、图片、音视频的服务。</span><ul><li>网页和应用都算</li><li>通过接口提供也算</li></ul></div><div class="t-sky"><b>暂行办法不适用</b><span>研发、应用但没有向境内公众提供服务。</span><ul><li>企业、高校、科研机构等</li><li>其他法律仍要看</li></ul></div><div class="t-mint"><b>也有规定</b><span>来源于境外、向境内提供且不符合规定的，会被采取措施处置。</span><ul><li>见第二十条</li></ul></div><div class="t-sunshine"><b>另有规定从其规定</b><span>新闻出版、影视制作、文艺创作等活动。</span><ul><li>同时查行业规定</li></ul></div></div><p class="jrf-c">点开看四种情形</p></div>
<!-- /figure -->

公司在境外也别以为自动安全。第二十条规定，来源于境外、向境内提供的服务如果不符合规定，国家网信部门应当通知有关机构采取技术措施等予以处置。

## 提供者要做哪些事？

拿写作助手来说，大致分三块。

**数据这一块（第七条）**：使用有合法来源的数据和基础模型；不侵害他人知识产权；涉及个人信息要取得同意或符合法定情形；还要想办法提高训练数据质量。做数据标注的，要有清晰可操作的标注规则并抽样核验。

**用户这一块**：和注册用户签服务协议；公开适用人群、场合和用途；防范未成年人过度依赖或沉迷；不收集非必要个人信息；设投诉举报入口，并公布处理流程和反馈时限。

**内容这一块**：提供者依法承担网络信息内容生产者责任。发现违法内容要停止生成、停止传输、消除，整改并报告。发现用户拿服务干违法的事，要警示、限制功能或停止服务，保存记录并报告。

还有一道额外的门槛：服务如果具有舆论属性或者社会动员能力，要按国家规定开展安全评估，并办理算法备案手续。你的产品算不算，别自己拍脑袋，找律师判断。

违反办法的，依照网络安全法、数据安全法、个人信息保护法等处罚；法律、行政法规没规定的，可警告、通报批评、限期改正，拒不改正或情节严重的暂停服务。构成犯罪的追究刑事责任。

## AI 生成内容要怎么标识？

《标识办法》适用于算法推荐、深度合成、生成式 AI 三份规定情形下的网络信息服务提供者。它把标识分成两种：

<!-- figure:labels -->
<div class="jrf" role="group" aria-label="一个给人看，一个写进文件里"><p class="jrf-t">一个给人看，一个写进文件里</p><div class="jrf-cards"><div class="t-coral"><b>显式标识</b><span>用户能明显感知</span><ul><li>文字、声音、图形提示</li><li>在办法指定的情形下添加</li><li>下载导出的文件里也要有</li></ul></div><div class="t-sky"><b>隐式标识</b><span>藏在文件数据里</span><ul><li>写进文件元数据</li><li>含提供者名称或编码、内容编号</li><li>数字水印是鼓励项</li></ul></div></div><p class="jrf-c">按《标识办法》第三至五条</p></div>
<!-- /figure -->

显式标识不是所有输出一刀切：办法写的是，服务属于《互联网信息服务深度合成管理规定》第十七条第一款情形时按要求添加。按答记者问的说法，那一款针对的是可能导致公众混淆或者误认的情形。

隐式标识写在文件元数据里（元数据就是藏在文件头部的说明信息），要包含生成合成内容属性、服务提供者名称或编码、内容编号等。数字水印是鼓励做，不强制。

回到写作助手：用户点“导出”下载配图时，如果属于要加显式标识的情形，导出的文件里也得带着标识，不能只在网页上飘一行提示。

用户想要不带显式标识的版本？可以，但要在用户协议里写明用户的标识义务和使用责任，并依法留存提供对象信息等日志，不少于六个月。

具体的字怎么打、角标放哪、元数据怎么写，看强制性国家标准《网络安全技术 人工智能生成合成内容标识方法》。技术层面的原理可以看 [AI 生成内容要怎么标](https://jracademy.ai/wiki/ai-rules-for-developers/06-ai-content-labels)。

### 除了生成方，平台和用户要做什么？

内容传播平台要核验文件元数据里有没有隐式标识，并按“是、可能是、疑似”几种情况在内容周边加提示。应用商店在上架审核时，要问清应用是否提供 AI 生成合成服务，并核验标识相关材料。

用户在平台发布生成内容，应当主动声明。任何组织和个人都不得恶意删除、篡改、伪造、隐匿标识，也不得为此提供工具或服务。所以“一键去标识”这种功能，别做。

## 上线前怎么自查？

照着这张清单过一遍，勾不上的就是待办：

<!-- figure:checklist -->
<div class="jrf" role="group" aria-label="面向境内用户上线前过这几项"><p class="jrf-t">面向境内用户上线前过这几项 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-arfd02-checklist-1"><label for="jrf-arfd02-checklist-1">确认是否向中国境内公众提供生成服务</label></div><div><input type="checkbox" id="jrf-arfd02-checklist-2"><label for="jrf-arfd02-checklist-2">训练数据和基础模型的来源查得清</label></div><div><input type="checkbox" id="jrf-arfd02-checklist-3"><label for="jrf-arfd02-checklist-3">有用户服务协议，并写明标识方法</label></div><div><input type="checkbox" id="jrf-arfd02-checklist-4"><label for="jrf-arfd02-checklist-4">公开适用人群和用途，有防沉迷措施</label></div><div><input type="checkbox" id="jrf-arfd02-checklist-5"><label for="jrf-arfd02-checklist-5">有投诉举报入口和反馈时限</label></div><div><input type="checkbox" id="jrf-arfd02-checklist-6"><label for="jrf-arfd02-checklist-6">导出文件带元数据标识，需要时带显式标识</label></div><div><input type="checkbox" id="jrf-arfd02-checklist-7"><label for="jrf-arfd02-checklist-7">问过律师是否需要安全评估和算法备案</label></div><p class="jrf-count" data-total="7"><span>已勾选</span></p></div><p class="jrf-c">点击勾选；这是起步清单，不是完整合规审查</p></div>
<!-- /figure -->

什么时候可以先不投入太多？产品只在公司内部研发和使用、不向境内公众提供生成服务时，《暂行办法》不适用。但这不代表其他法律也不用看，涉及个人信息的话，个人信息保护法要另查。

如果产品还要进欧盟，规则结构完全不同，看 [欧盟 AI 法案](https://jracademy.ai/wiki/ai-rules-for-developers/01-eu-ai-act)。

## 常见误区

- **“人工智能法已经出台了。”** 出来的是草案，刚进入初次审议。
- **“只调别人的大模型接口，不算提供者。”** 利用生成式 AI 向境内公众提供服务，就在办法的范围里。
- **“页面写一句 AI 生成就行。”** 还有文件里的隐式标识，以及下载导出时的要求。
- **“海外公司不受影响。”** 第二十条对境外向境内提供的服务有专门规定。
- **“做科研也得全套备案。”** 研发、应用但未向境内公众提供服务的，不适用《暂行办法》。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fai-rules-for-developers-02-china-ai-rules)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 训练数据这块想细看，读 [AI 训练数据和版权](https://jracademy.ai/wiki/ai-rules-for-developers/05-copyright-and-training-data)。
- 在澳洲做产品，接着读 [澳洲的 AI 规则走到哪一步](https://jracademy.ai/wiki/ai-rules-for-developers/03-australia-ai-rules)。

现在就能做：导出你产品生成的一个文件，打开它的元数据，看看里面有没有生成标记和内容编号。

## 资料来源

- 生成式人工智能服务管理暂行办法：https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm
- 人工智能生成合成内容标识办法：https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm
- 《人工智能生成合成内容标识办法》答记者问：https://www.cac.gov.cn/2025-03/14/c_1743654685896173.htm
- 光明网转载新华社报道（人工智能法草案）：https://legal.gmw.cn/2026-12/28/content_39178387.htm
- China Daily 关于本次常委会议程的报道：https://global.chinadaily.com.cn/a/202612/22/WS6b29d148e4b03ebf851a3ab0.html

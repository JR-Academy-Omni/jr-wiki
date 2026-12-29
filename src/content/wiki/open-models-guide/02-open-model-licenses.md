---
title: "开放模型的许可证怎么看：Apache、MIT 和“自定义许可”差在哪"
wiki: "open-models-guide"
order: 2
description: "Apache 和 MIT 条件少，自定义许可常带收入、月活或业务类型门槛。看任何开放模型的许可证，都要查商用、规模、地区、署名、输出能否训练别的模型和版本变化这六件事。"
---

**快速回答**

Apache 2.0 和 MIT 是大家熟悉的宽松许可，条件少。自定义许可常常长得很像它们，后面却多了几条门槛，比如收入超过多少要另签协议。看的时候别只认名字，要读完条件部分。

- 查六件事：商用、规模门槛、地区、署名、输出能否训练别的模型、会不会改
- 按具体型号看，同一系列也可能不一样
- “只是自己用”和“对外提供服务”经常是两套规则
- 下载那天把许可证全文存一份

下面是帮你读懂条款的科普，不是法律意见。要拿去做生意，请找律师看。

## 许可证到底在管什么？

许可证就是权利人跟你说的“可以用，但是……”。重点全在“但是”后面。

开放权重只说明文件能下载，能拿它干什么由许可证决定。OSI 的开源 AI 定义要求可以为任何目的使用、不用另行申请，带业务限制的条款和这个要求是有距离的。

贯穿全章的例子：假设你要用开放模型做一个简历修改工具，先自己用，再开放给别人付费用。每看一份许可证，都问它这两步过不过得去。

## 看许可证要找哪六件事？

<!-- figure:six-checks -->
<div class="jrf" role="group" aria-label="下载前把这六项逐个打勾"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">下载前把这六项逐个打勾 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-omg02-six-checks-1"><label for="jrf-omg02-six-checks-1">能不能商用：有没有只限研究、个人或评估的说法</label></div><div><input type="checkbox" id="jrf-omg02-six-checks-2"><label for="jrf-omg02-six-checks-2">规模门槛：收入、月活、业务类型超过哪条线要另谈</label></div><div><input type="checkbox" id="jrf-omg02-six-checks-3"><label for="jrf-omg02-six-checks-3">地区：有没有排除某些国家或地区，适用哪里的法律</label></div><div><input type="checkbox" id="jrf-omg02-six-checks-4"><label for="jrf-omg02-six-checks-4">署名：界面要不要标模型名，再分发要带哪些文件</label></div><div><input type="checkbox" id="jrf-omg02-six-checks-5"><label for="jrf-omg02-six-checks-5">输出：能不能拿生成内容训练别的模型</label></div><div><input type="checkbox" id="jrf-omg02-six-checks-6"><label for="jrf-omg02-six-checks-6">会不会改：版本和网址记下来，全文存一份</label></div><p class="jrf-count" data-total="6"><span>已勾选</span></p></div><p class="jrf-c">对着你要用的那个具体型号的 LICENSE 文件查，有一项看不懂就先别上线。</p></div>
<!-- /figure -->

前两项决定你能不能做这件事，中间两项决定做的时候要带上什么，后两项决定以后会不会出意外。顺序别反，先把能不能做搞清楚。

打开 LICENSE 文件，别从第一行啃到最后。直接找 `subject to the following conditions`、`Additional Commercial Terms`、`Limitations` 这类标题或句子，门槛多半藏在那附近。

读到 `Model as a Service`（MaaS，把模型推理或微调能力开放给第三方调用）时停一下。你的产品是“内置了一个 AI 功能”，还是“把模型接口卖给别人”，结果可能完全不同。

## Apache 和 MIT 宽松在哪？

Apache 2.0 给的版权许可写明是永久、全球、免版税、不可撤销的，还带专利许可。再分发时要附上许可证、给改过的文件做标记、保留版权和署名声明。

有一条容易漏：如果你发起专利诉讼，主张这个作品侵权，你拿到的专利许可会终止。

MIT 更短。DeepSeek-V4.1-Flash-1214 的仓库和权重就用 MIT。gpt-oss 和 Qwen4-35B-A3B 用的是 Apache 2.0。

对简历工具来说，这两类许可下收费一般没有额外门槛。版权声明和许可文本记得带上。

宽松也不等于什么都包了。许可证管的是权利人给你什么权利，模型答错了、生成内容侵犯了别人，这些风险还得你自己兜着。上面几份许可证大多写明按“现状”提供，不做保证。

## 自定义许可的门槛长什么样？

好几份自定义许可开头很像 MIT，一路 `free of charge`，条件部分才见真章。

<!-- figure:licenses -->
<div class="jrf" role="group" aria-label="长得像 MIT，门槛各不相同"><p class="jrf-t">长得像 MIT，门槛各不相同 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-omg02-licenses" id="jrf-omg02-licenses-1" checked><label for="jrf-omg02-licenses-1">GLM-5.4</label><input type="radio" name="jrf-omg02-licenses" id="jrf-omg02-licenses-2"><label for="jrf-omg02-licenses-2">Kimi</label><input type="radio" name="jrf-omg02-licenses" id="jrf-omg02-licenses-3"><label for="jrf-omg02-licenses-3">Qwen</label><input type="radio" name="jrf-omg02-licenses" id="jrf-omg02-licenses-4"><label for="jrf-omg02-licenses-4">Hy4.1</label><input type="radio" name="jrf-omg02-licenses" id="jrf-omg02-licenses-5"><label for="jrf-omg02-licenses-5">MNPL</label><div class="t-coral"><b>GLM-5.4 License</b><span>门槛针对大型 MaaS 业务。</span><ul><li>经营 MaaS 且连续 12 个月总收入超过 10 亿美元</li><li>商用前须通过 Z.AI 安全审查</li></ul></div><div class="t-sky"><b>Kimi K3.1-Pro License</b><span>收入线更低，另有署名要求。</span><ul><li>MaaS 且 12 个月收入超过 2000 万美元：另签协议</li><li>月活超 1 亿或月收入超 2000 万美元：界面标模型名</li></ul><em>内部使用和官方或认证渠道不受这两条约束。</em></div><div class="t-mint"><b>Qwen Community 1.0</b><span>用于 Qwen3.8-Flash-Next。</span><ul><li>MaaS 或 AI Work Assistant 业务：商用前另取许可</li><li>月活超 1 亿或月收入超 2000 万美元：标模型名</li></ul></div><div class="t-sunshine"><b>Tencent Hy License</b><span>从 Apache 2.0 改来，但不是 Apache。</span><ul><li>MaaS 且 12 个月收入超过 5000 万美元：另取许可</li><li>MaaS 产品月活超过 1 亿：另取许可</li></ul><em>纯内部使用且输出不给第三方时不适用。</em></div><div class="t-bubblegum"><b>Mistral 非生产许可</b><span>只限非生产环境。</span><ul><li>测试、研究、个人、评估</li><li>商业活动中提供模型，免费也不行</li></ul></div></div><p class="jrf-c">只摘主要商用条件，以许可证全文为准；不是法律意见。</p></div>
<!-- /figure -->

几句原文值得亲眼看看。GLM-5.4 的门槛是：经营 MaaS 业务，且连续 12 个月总收入超过 10 亿美元，商用前要 `pass Z.AI's security review`（通过 Z.AI 的安全审查）。

Kimi K3.1 Pro 同样针对 MaaS 业务，线是 2000 万美元，超过要 `enter into a separate agreement with Moonshot AI`（另签协议）。另外，商业产品月活超过 1 亿或月收入超过 2000 万美元，界面上要显著标出 “Kimi K3.1-Pro”。内部使用，以及通过 Moonshot 官方产品或认证推理伙伴使用，不受这两条约束。

Qwen3.8-Flash-Next 用的是 Qwen Community License 1.0。做 MaaS 或 AI Work Assistant（主打编程或办公效率的独立 AI 助手）业务的，商用前要向 Qwen 另外取得许可，这一条没设收入线。

Hy4.1 flash 用 Tencent Hy License 1.0，从 Apache 2.0 改来，原文自己写明 `This License is not the Apache License`。MaaS 业务在 12 个月收入超过 5000 万美元，或产品月活超过 1 亿时，要另取书面许可。

简历工具如果只是把模型藏在“改简历”这个功能里，在 GLM、Kimi、Hy 的定义里，这类终端产品不算 MaaS。如果改成让客户自由调用模型接口，就得重新对条款。

## “非商用”是什么意思？

Mistral AI Non-Production License（MNPL）是一个典型。它只允许在非生产环境里做测试、研究、个人使用或评估。

注意它的范围很严：商业活动里提供模型，收不收费都不行。公司员工在日常工作中使用，也不算“个人使用”。

简历工具自己在家试可以，一对外给用户用就超出范围了，要另外向 Mistral 申请许可。

这不代表 Mistral 的模型都这样。Mistral 5 Nano Preview 用的是另一份 Mistral 5 Ecosystem Open-Weight License，模型页称它是修改版 MIT，可商用和非商用；经营 MaaS 业务，或年收入超过 10 亿美元的组织使用，需要另签协议。

## 同一家、同一系列会不一样吗？

会。Qwen4-35B-A3B 和 Qwen3.8-27B 标的是 Apache 2.0，Qwen3.8-Flash-Next 却是 Qwen Community License。

Gemma 也要分开看。Gemma 4 用 Apache 2.0；另有一份 Gemma Terms of Use，适用于它附录里列出的模型。后者带禁止用途政策，还写明违约时 Google 可以终止协议，你得删掉手里的模型和衍生版本。

所以别记“某某家很宽松”。记型号，记版本。

## 能拿模型输出去训练另一个模型吗？

这件事各家写法不同，要单独查。

- Gemma Terms：用 Gemma 生成的合成数据训练别的模型、让它表现得像 Gemma，算“模型衍生品”，要受协议约束
- Hy License：蒸馏（让小模型学大模型的做法）出来的权重版本算衍生作品
- MNPL：输出本身不算衍生品，但使用仍要守协议

GLM-5.4、Kimi K3.1 Pro 和 Qwen3.8-Flash-Next 的许可证里，我们没看到专门讲“用输出训练别的模型”的条款。没看到不等于保证可以，接口服务的使用条款也可能另有规定。

## 地区限制和改版怎么查？

上面引用的这几份许可证原文里，没看到按国家或地区排除使用的条款。有的写了管辖地，比如 MNPL 适用法国法，Gemma Terms 适用美国加州法律。多份许可还要求你遵守适用法律。别的模型可能不同，每次都搜一下 `territory`、`jurisdiction`。

改版也要留意。新型号可能换许可证，旧条款页面也可能更新。下载时做三件事：

- 把 LICENSE 全文和模型权重放在一起
- 记下模型的完整名字、版本和下载网址
- 升级型号时重新读一遍，别沿用上次结论

## 用简历工具走一遍，结果会怎样？

假设工具分三个阶段，每个阶段拿同一份许可证重新对一遍。

**自己在家用。** Apache 和 MIT 没什么好担心的。MNPL 在“纯个人、非商业”的范围里也可以，但要是拿它处理公司的工作，就不算个人使用了。

**做成网页收费。** Apache 和 MIT 照常带好声明。MNPL 到这里就停了。GLM、Kimi、Hy、Qwen Community License 要先判断你算不算 MaaS 或对应的业务类型，再看收入和月活。

**公司要收购或合作。** 规模门槛里有的按“你和关联方”的总收入算，GLM 和 Kimi 就是这样。原来够不着的线，换了东家可能就够着了，这时要重查。

每个阶段写一行记录：用的哪个型号、看的哪份许可证、结论是什么、哪里还没想清楚。以后有人问起，你拿得出来。拿不准的地方，可以直接发邮件问许可证里留的联系邮箱，把回复也存下来。

## 常见误区

**“写着 free of charge 就能随便商用。”** 免费和无条件是两回事，看条件部分。

**“个人开发者不用看。”** 非商用条款跟你公司大小没关系。

**“微调过就是我的了。”** 衍生版本通常仍受原许可证约束，MNPL 和 Hy License 都写得很明白。

**“模型卡上的标签就够了。”** 标签只是简称，`license: other` 更是等于让你自己点进去读。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fopen-models-guide-02-open-model-licenses)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [开放权重模型怎么选](https://jracademy.ai/wiki/open-models-guide/01-how-to-choose-open-models)
- [自己的电脑能跑什么 AI 模型](https://jracademy.ai/wiki/open-models-guide/03-run-models-locally)
- [AI 训练数据和版权](https://jracademy.ai/wiki/ai-rules-for-developers/05-copyright-and-training-data)

现在就能做：打开你正在用的那个模型的页面，点开 LICENSE，搜一下 `revenue` 和 `commercial`。

## 资料来源

- GLM-5.4 License：https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- Kimi K3.1-Pro License：https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Qwen3.8-Flash-Next LICENSE：https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Qwen4-35B-A3B LICENSE：https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Qwen3.8-27B 模型卡：https://huggingface.co/Qwen/Qwen3.8-27B
- Tencent Hy License（Hy4.1 flash）：https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- NemoChonk Nano 模型卡：https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Mistral AI Non-Production License：https://mistral.ai/static/licenses/MNPL-0.1.md
- Gemma Terms of Use：https://ai.google.dev/gemma/terms
- Apache License 2.0（Gemma 页面）：https://ai.google.dev/gemma/apache_2
- gpt-oss-20b 模型卡：https://huggingface.co/openai/gpt-oss-20b
- DeepSeek-V4.1-Flash-1214 模型卡：https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- OSI Open Source AI Definition 1.0：https://opensource.org/ai/open-source-ai-definition

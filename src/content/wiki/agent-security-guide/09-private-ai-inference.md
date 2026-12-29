---
title: "AI 私有推理是什么：云上的模型怎么做到看不到你的数据"
wiki: "agent-security-guide"
order: 9
description: "AI 私有推理是让云上的模型在处理你的请求时，服务商也读不到内容。靠的是硬件隔离的机密计算加远程证明，它和不拿去训练、不留存数据是三件不同的事。"
---

**快速回答**

私有推理，是指模型在云上算你的请求时，连运营服务的公司也看不到内容。常见做法是在硬件隔离的环境里解密和计算，发数据前先让服务器出示“我跑的是哪套软件”的证明。

- 不训练、不留存、算时看不到，是三个不同级别的承诺
- 远程证明让你的设备先验货，再交数据
- Apple、Google 已有相关系统，OpenAI 的 Private Inference 还在预览和试点
- 证明“答案来自哪个模型”是另一件事，叫 provable inference

## 数据发给云端模型，会经过什么？

推理（inference）就是模型拿你的输入算出回答。传输路上可以加密，但普通云服务里，模型要算，就得看到明文。

Apple 在介绍自家系统时点出了难处：传统做法下，服务商说“不记录”，外部研究者通常没法验证。一次排查故障时多打了几行日志，你的内容就可能留在那儿。

所以问题变成了：除了模型本身，还有哪些人、哪些系统碰得到这段明文？运维工程师、日志系统、负载均衡，都在要数的名单里。

好比把病历交给一个代写员。他答应不外传，你信他；但你看不见他桌上有没有复印机。

## “不训练、不留存、看不到”有什么区别？

这三句话常被混着说，其实层层递进。

<!-- figure:three-levels -->
<div class="jrf" role="group" aria-label="三种承诺一层比一层严"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">三种承诺一层比一层严</p><ol class="jrf-layers"><li class="t-coral"><b>不拿去训练</b><span>数据不用来改进模型，仍可能被保存</span><em>合同</em></li><li class="t-sky"><b>不留存</b><span>返回后不落盘保存内容，要看例外条款</span><em>配置和审批</em></li><li class="t-mint"><b>算时也看不到</b><span>硬件隔离，先验证明再交数据</span><em>技术强制</em></li></ol><p class="jrf-c">从上往下越来越难做到，拿到其中一层不代表有下一层。</p></div>
<!-- /figure -->

先说训练。OpenAI 的文档写明，2023 年 3 月 1 日起，API 数据默认不用于训练，除非你主动选择共享。个人版聊天产品规则不同：据 The Decoder 报道，ChatGPT 消费者对话默认会用于训练，用户可以退出。

再说留存。不训练不等于不保存。OpenAI API 默认会生成滥用监控日志，最长保留 30 天，法律要求等情况除外。

零数据留存（ZDR）要另外申请，OpenAI 写明需要事先批准，而且部分接口和功能仍可能保存应用状态。

Anthropic 的 API 文档也有边界：有些指定模型默认要求保留 30 天；即使签了 ZDR，因法律要求或被安全系统标记的内容仍可能保留，被标记的最长 2 年。

所以听到“我们是零留存”，接着问一句：哪个接口、哪个模型、什么例外。

## 机密计算和远程证明是怎么工作的？

机密计算就是用芯片划出一间上锁的屋子，内存加密，屋外的系统和管理员看不进去。数据只在屋里解开。

光有屋子不够，你得确认门后真是那间屋。远程证明（remote attestation）就是服务器出示一份由硬件背书的“体检报告”，说明它启动了哪些软件。

<!-- figure:attestation -->
<div class="jrf" role="group" aria-label="先验明服务器，再交出数据"><p class="jrf-t">先验明服务器，再交出数据</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">你的设备</i><u aria-label="发给">→</u><i class="t-sky">云端节点</i></span><span>请出示运行证明</span></li><li><span class="jrf-who"><i class="t-sky">云端节点</i><u aria-label="发给">→</u><i class="t-coral">你的设备</i></span><span>硬件背书的软件度量值</span></li><li><span class="jrf-who"><i class="t-coral">你的设备</i><u aria-label="发给">→</u><i class="t-mint">公开记录</i></span><span>这套软件登记过吗</span></li><li><span class="jrf-who"><i class="t-mint">公开记录</i><u aria-label="发给">→</u><i class="t-coral">你的设备</i></span><span>对得上</span></li><li><span class="jrf-who"><i class="t-coral">你的设备</i><u aria-label="发给">→</u><i class="t-sky">云端节点</i></span><span>发送加密请求</span></li><li><span class="jrf-who"><i class="t-sky">云端节点</i><u aria-label="发给">→</u><i class="t-coral">你的设备</i></span><span>隔离环境内计算后返回</span></li></ol><p class="jrf-c">简化示意，各家的密钥和证明流程有差别。</p></div>
<!-- /figure -->

Anthropic 2025 年 6 月发过一篇 Confidential Inference 研究，讲的正是这套：敏感数据除了处理那一刻都保持加密，密钥服务器验过证明才交出解密钥匙。

文章也很坦白：当时这是早期研究，还说不准最后会做成什么功能；加速芯片的支持也不齐，物理机房等部分仍要依赖云供应商。

GPU 这边，NVIDIA 提供了 Confidential Computing 方案，让工作负载在交出密钥前，先核对硬件和安全配置。

## Apple、Google 和 OpenAI 是怎么做的？

**Apple Private Cloud Compute。** 按 Apple 2024 年 6 月的说明，数据只用于完成这次请求，返回后不保留，连有管理权限的员工也拿不到。

它的特别之处是可验证：设备只把请求密钥交给证明结果和公开软件记录对得上的节点。Apple 承诺公开生产版本的软件镜像供研究者检查。

**Google Private AI Compute。** Google 在 2025 年 11 月发布，用远程证明和加密把你的设备连到硬件保护的云端环境。官方称连 Google 也访问不到，当时的例子是 Pixel 手机上的功能。

**OpenAI Private Inference。** OpenAI 的意向登记页写的是预览版。据 The Decoder 2026 年 11 月报道，公司正和首批企业客户试点，目前面向商业客户。

滥用检查怎么办？据同一报道，OpenAI 另有一套 Private Safety Processing：扫描滥用但不存客户数据，被标记的内容加密后放在客户自己的云里。

以上都是各家自己的说明。能不能用在你的场景，要看产品文档、合同和地区，别只看发布稿。

## provable inference 解决的又是什么？

私有推理管“别人看不看得到”。provable inference 管的是另一头：回答到底是不是你选的那个模型算的。

比如你通过第三方路由服务买了某个大模型，中间悄悄换成便宜的小模型，光看回答很难发现。独立评测机构也有同样的需求：得确认自己测的和用户用的是同一个模型。

Anthropic 研究者 2026 年 11 月发布了开源原型 FlashProve：服务方先对模型权重做一个承诺（类似封存指纹），再给出密码学证明。验证的人不需要拿到权重。

代价不小。作者自己在 Llama 4 Maverick 上测试，生成证明占用的 GPU 时间约是运行模型本身的 70 到 95 倍，目前只支持到 1,024 个 token 的上下文。

它还只证明整数版模型的贪心解码结果（每步都取最可能的词）。作者称这是研究原型；TechCrunch 报道说，还没有在 Anthropic 或其他实验室部署的计划。

## 我需要做到哪一级？

假设你在做一个帮人改简历的工具，和一个帮诊所整理病历的工具。两者的要求显然不一样。

拿改简历的工具走一遍。先删掉身份证号、住址这类模型用不上的字段，这一步不花钱，效果立竿见影。

再确认供应商默认不训练、留存多久。然后看自己这边：原始简历有没有被完整写进应用日志。很多时候漏的是这里，不是模型。

换成整理病历，光靠承诺就偏薄了。要先问清能不能申请零留存、有没有可验证的隔离环境，拿不到就评估本地部署。

<!-- figure:which-level -->
<div class="jrf" role="group" aria-label="按数据敏感度选级别"><p class="jrf-t">按数据敏感度选级别 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-asg09-which-level" id="jrf-asg09-which-level-1" checked><label for="jrf-asg09-which-level-1">公开内容</label><input type="radio" name="jrf-asg09-which-level" id="jrf-asg09-which-level-2"><label for="jrf-asg09-which-level-2">个人资料</label><input type="radio" name="jrf-asg09-which-level" id="jrf-asg09-which-level-3"><label for="jrf-asg09-which-level-3">高敏数据</label><input type="radio" name="jrf-asg09-which-level" id="jrf-asg09-which-level-4"><label for="jrf-asg09-which-level-4">要验模型</label><div class="t-coral"><b>不训练就基本够用</b><span>泄露了影响很小，比如公开网页的改写。</span><ul><li>确认默认不训练</li><li>知道留存期限</li></ul></div><div class="t-sky"><b>加上少留存</b><span>比如简历，里面有姓名和经历。</span><ul><li>发送前删掉不需要的字段</li><li>查 ZDR 的适用范围和例外</li></ul></div><div class="t-mint"><b>考虑机密计算或本地跑</b><span>比如病历或商业机密。</span><ul><li>要求可验证的远程证明</li><li>评估本地部署</li></ul></div><div class="t-sunshine"><b>这是另一条线</b><span>担心模型被悄悄替换时才需要。</span><ul><li>推理证明目前还在研究阶段</li><li>先靠合同和评测抽查</li></ul></div></div><p class="jrf-c">点开和你最像的一类；行业法规要另行确认。</p></div>
<!-- /figure -->

什么时候不用上机密计算？处理公开资料、营销文案草稿这类内容，合同约定不训练、加上合理的留存期限，往往就够了。

什么时候该认真考虑？数据泄露会伤到具体的人，或者合规要求“服务商也不能接触”。也可以考虑根本不出门：用 [开放模型本地部署](https://jracademy.ai/learn/ai-engineer/open-weight-models-local-deploy) 在自己机器上跑。

另外，私有推理只管模型这一段。你的应用日志、数据库、第三方插件照样可能漏，可以对照 [智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security) 过一遍。

## 问供应商哪些问题？

拿着下面这张单子去问，重点是让对方指到具体文档。销售口头说的“支持”，和你账号里实际开通的，可能不是一回事。

<!-- figure:vendor-questions -->
<div class="jrf" role="group" aria-label="问供应商的八个问题"><p class="jrf-t">问供应商的八个问题 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-asg09-vendor-questions-1"><label for="jrf-asg09-vendor-questions-1">我的数据默认会用于训练吗</label></div><div><input type="checkbox" id="jrf-asg09-vendor-questions-2"><label for="jrf-asg09-vendor-questions-2">默认保留多久，日志里有什么</label></div><div><input type="checkbox" id="jrf-asg09-vendor-questions-3"><label for="jrf-asg09-vendor-questions-3">零留存覆盖哪些接口和模型</label></div><div><input type="checkbox" id="jrf-asg09-vendor-questions-4"><label for="jrf-asg09-vendor-questions-4">什么情况下内容仍会被保存或人工查看</label></div><div><input type="checkbox" id="jrf-asg09-vendor-questions-5"><label for="jrf-asg09-vendor-questions-5">计算时哪些人和系统能读到明文</label></div><div><input type="checkbox" id="jrf-asg09-vendor-questions-6"><label for="jrf-asg09-vendor-questions-6">远程证明能不能由我这边验证</label></div><div><input type="checkbox" id="jrf-asg09-vendor-questions-7"><label for="jrf-asg09-vendor-questions-7">功能是正式可用、预览还是试点</label></div><div><input type="checkbox" id="jrf-asg09-vendor-questions-8"><label for="jrf-asg09-vendor-questions-8">经过云平台时，谁是数据处理方</label></div><p class="jrf-count" data-total="8"><span>已勾选</span></p></div><p class="jrf-c">让对方给文档链接，不要只给口头答复。</p></div>
<!-- /figure -->

答不上来，或只回一句“我们非常重视隐私”，就当作还没有证据。

## 常见误区

- **“API 不训练，所以没人看得到。”** 不训练和不保存、不可访问是三回事。
- **“有 HTTPS 就是私有推理。”** HTTPS 保护路上，不保护服务器里计算的那一刻。
- **“用了机密计算就绝对安全。”** 它仍要信任硬件和实现，你自己的程序漏了它管不到。
- **“有推理证明就代表隐私受保护。”** 它证明的是哪个模型算的，不是谁看过你的数据。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-security-guide-09-private-ai-inference)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 传输中的数据也要想长远：[后量子加密迁移是什么](https://jracademy.ai/wiki/agent-security-guide/08-post-quantum-migration)
- 回到全景图：[AI 智能体安全风险有哪些](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)

今天就能做的一件小事：打开你正在用的那个模型 API 的数据政策页，找出默认留存多少天。

## 资料来源

- Apple：Private Cloud Compute：https://security.apple.com/blog/private-cloud-compute/
- Google：Private AI Compute：https://blog.google/technology/ai/google-private-ai-compute/
- Anthropic：Confidential Inference via trusted VMs：https://www.anthropic.com/research/confidential-inference-trusted-vms
- Anthropic：Progress on provable inference：https://www.anthropic.com/research/provable-inference
- TechCrunch：Anthropic 的模型身份证明系统：https://techcrunch.com/2026/11/03/anthropic-is-working-on-a-system-to-prove-ai-models-identity/
- The Decoder：OpenAI Private Inference 报道：https://the-decoder.com/openai-wants-companies-to-trust-it-with-sensitive-work-by-promising-not-to-look-at-their-data/
- OpenAI：Private Intelligence 意向登记页：https://openai.com/de-DE/form/private-intelligence-interest/
- NVIDIA：Confidential Computing 文档：https://docs.nvidia.com/confidential-computing/index.html
- OpenAI API 数据控制文档：https://developers.openai.com/api/docs/guides/your-data
- Anthropic API 数据留存文档：https://platform.claude.com/docs/en/build-with-claude/zero-data-retention

---
title: "后量子加密迁移是什么：开发者现在要做什么，不用慌什么"
wiki: "agent-security-guide"
order: 8
description: "后量子加密迁移，是把会被未来量子计算机攻破的 RSA 和椭圆曲线换成新标准。开发者现在要做的是盘点用了哪些算法、升级 TLS 和 SSH、别自己写加密，不必恐慌。"
---

**快速回答**

后量子加密迁移，就是在强大的量子计算机出现之前，把它能攻破的那批算法换掉。你多半不用自己实现任何算法，要做的是找出哪里在用、升级依赖库和服务器、确认新算法真的生效了。

- 先动“密钥协商”，因为今天被录下的流量将来可能被解开
- ML-KEM 管商量密钥，ML-DSA 管数字签名
- 2026 年 12 月的相关声明说：后量子标准不受那批新发现影响
- 澳洲建议 2030 年底前完成，英国的目标是 2035 年

## 为什么要换掉现在的加密？

你访问网站、用 SSH 登服务器，背后常用的是 RSA 或椭圆曲线这类公钥算法。公钥算法就是“公开一把锁，只有自己有钥匙”那套办法。

它们安全，是因为普通计算机解不动背后的数学题。足够强的量子计算机换了一种解题方式，这些题就可能被解开。

OpenSSH 官方页面说，这样的量子计算机还没造出来。估计到来时间从 5 到 20 年不等，很多观察者预期在 2030 年代中期。

所以这事像换老房子的电线：今天灯还亮着，但整栋楼换一遍很慢，得趁早排期。

## “先存后解”是什么意思？

英文叫 store now, decrypt later。攻击者今天把你的加密流量原样录下来，看不懂没关系，存着。等哪天有了够强的量子计算机，再回头解。

好比有人复印了你上锁的日记，现在打不开，但他不急。

所以判断要不要赶紧动，问一句就行：这份数据多年以后还怕被人看到吗？病历、身份信息、长期商业机密，答案多半是怕。

<!-- figure:store-now -->
<div class="jrf" role="group" aria-label="今天录走的密文，将来可能被解开"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">今天录走的密文，将来可能被解开</p><ol class="jrf-flow"><li class="t-coral"><span class="jrf-n">1</span><b>今天录下</b><span>攻击者保存你的加密流量</span></li><li class="t-sky"><span class="jrf-n">2</span><b>长期存着</b><span>现在解不开也不丢</span></li><li class="t-mint"><span class="jrf-n">3</span><b>量子机器出现</b><span>时间未知，目前还没有</span></li><li class="t-sunshine"><span class="jrf-n">4</span><b>回头解密</b><span>当年的秘密这时曝光</span></li></ol><p class="jrf-c">从左到右看时间顺序；换后量子密钥协商要赶在“录下”之前。</p></div>
<!-- /figure -->

签名的情况不一样。OpenSSH 指出，将来伪造签名并不会让过去录下的流量曝光。只要在能攻破它的机器出现前把旧签名密钥退役就行。

不过这个节奏也在提前。Cloudflare 在 2026 年 12 月说，AI 加速了密码研究，它因此要加紧做后量子身份认证。

## ML-KEM 和 ML-DSA 分别管什么？

NIST（美国国家标准与技术研究院）在 2024 年 8 月发布了主要的几份后量子标准。开发者最常碰到的是下面两个。

<!-- figure:two-standards -->
<div class="jrf" role="group" aria-label="ML-KEM 保密，ML-DSA 验明身份"><p class="jrf-t">ML-KEM 保密，ML-DSA 验明身份</p><div class="jrf-cards"><div class="t-coral"><b>ML-KEM</b><span>FIPS 203，密钥封装</span><ul><li>让双方安全地得到同一把密钥</li><li>对付先存后解</li><li>优先迁移</li></ul></div><div class="t-sky"><b>ML-DSA</b><span>FIPS 204，数字签名</span><ul><li>证明消息或对方身份</li><li>用于证书和认证</li><li>旧签名密钥要提前退役</li></ul></div></div><p class="jrf-c">两块分别迁移，看清自己开启的是哪一块。</p></div>
<!-- /figure -->

一个管“悄悄话怎么说”，一个管“怎么证明是你本人”。两件事要分开迁移，别以为开了一个就全好了。

另外还有一份签名标准叫 SLH-DSA。NIST 表示这几个标准现在就可以用，也应该用起来。

对称加密（双方用同一把钥匙的那种，比如 TLS 里的数据加密部分）情况好很多。Cloudflare 的文档认为对称密码已经能扛量子攻击，要迁的是密钥协商和签名两块。

## 2026 年 12 月的声明到底说了什么？

那阵子传言很多，容易读串。其实是两件事。

第一件：美国政府 12 月 2 日发声明说，AI 公司披露的发现影响到一些“目前在用”的密码技术的安全。当前评估是，这些进展没有构成紧迫且大范围的威胁，但要加快升级。

OpenAI 和 Anthropic 随后的联合声明写得更具体：这些弱点不影响 NIST 的后量子标准，对公众也不是紧迫威胁。两家没有公开弱点细节和方法。

注意，这不等于“现在用的加密全都没事”。原话是有些在用的密码受影响，后量子新标准不在其中。

第二件：Anthropic 在 11 月 30 日另外发表了关于格密码的论文。格密码正是 ML-KEM 和 ML-DSA 的数学基础。联合声明说，这和上面那些弱点无关。

密码学家组成的评审小组 CIRG 认为，论文里的攻击远远达不到攻破现行 NIST 标准的程度。它需要大规模量子计算机，计算量还比已知攻击更大得多。

小组也没有打包票。它写道，预计这个攻击近期还会被改进，建议继续迁移、尽量选高安全级别，并把系统设计成方便换算法。

## 各国的时间表是怎样的？

<!-- figure:country-timeline -->
<div class="jrf" role="group" aria-label="主要节点落在 2026 到 2035 年"><p class="jrf-t">主要节点落在 2026 到 2035 年</p><ol class="jrf-time"><li><b>2026 年底</b><span>澳洲：应有细化的迁移计划</span></li><li><b>2028</b><span>英国：完成盘点评估；澳洲：年底前开始迁移关键系统</span></li><li><b>2030 年底</b><span>澳洲：完成后量子迁移</span></li><li><b>2031</b><span>英国：完成最高优先级迁移</span></li><li><b>2035</b><span>英国：完成迁移；美国 NIST：弃用并移除易受攻击算法</span></li></ol><p class="jrf-c">澳洲看 ASD 指引，英国看 NCSC 指引，美国看 NIST 项目页。</p></div>
<!-- /figure -->

- **美国：** NIST 网站写的是到 2035 年从标准中弃用并最终移除易受量子攻击的算法，高风险系统要早得多。背后的 NIST IR 8547 是 2024 年的初稿，它的页面现在标着 Withdrawn，引用前去官网看最新版本。
- **英国：** NCSC（国家网络安全中心）给了 2028、2031、2035 三个节点。
- **澳洲：** ASD（信号局）建议到 2030 年底停用传统非对称密码，并完成后量子迁移。

这些是各机构给各类组织的指引，约束力和适用对象不同，不是法律意见。做政府或受监管行业的项目，要看合同和主管部门的具体要求。

企业自己也在提速。Cloudflare 把全面后量子化的目标从 2029 年提前到 2027 年；OpenAI 和 Anthropic 说计划在 2027 年上半年迁完自家系统。这些是计划，还没完成。

## 开发者现在要做什么？

假设你维护一个小型 SaaS：一个网站、几台云服务器、用 SSH 部署，登录用 JWT（一种带签名的登录凭证）。

先别急着改代码。画一张表，写下每个地方用了什么算法、谁负责升级。

按上面这个小团队来说，表里至少有四行：访客到网站、网站到数据库或源站、部署用的 SSH、登录凭证的签名。

每一行再补两列：数据要保密多久，这一段是你能改的，还是得等供应商。要保密得久、又能自己动手的，排最前面。

<!-- figure:dev-checklist -->
<div class="jrf" role="group" aria-label="开发者的迁移自查清单"><p class="jrf-t">开发者的迁移自查清单 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-asg08-dev-checklist-1"><label for="jrf-asg08-dev-checklist-1">列出用到 RSA 和椭圆曲线的地方</label></div><div><input type="checkbox" id="jrf-asg08-dev-checklist-2"><label for="jrf-asg08-dev-checklist-2">标出需要长期保密的数据和传输链路</label></div><div><input type="checkbox" id="jrf-asg08-dev-checklist-3"><label for="jrf-asg08-dev-checklist-3">把 TLS 库升到支持 ML-KEM 的维护版本</label></div><div><input type="checkbox" id="jrf-asg08-dev-checklist-4"><label for="jrf-asg08-dev-checklist-4">升级 SSH 服务器，处理后量子警告</label></div><div><input type="checkbox" id="jrf-asg08-dev-checklist-5"><label for="jrf-asg08-dev-checklist-5">问清 CDN、云服务和供应商的时间表</label></div><div><input type="checkbox" id="jrf-asg08-dev-checklist-6"><label for="jrf-asg08-dev-checklist-6">单独盘点证书和 JWT 签名</label></div><div><input type="checkbox" id="jrf-asg08-dev-checklist-7"><label for="jrf-asg08-dev-checklist-7">实测握手结果，确认没有退回旧算法</label></div><div><input type="checkbox" id="jrf-asg08-dev-checklist-8"><label for="jrf-asg08-dev-checklist-8">让算法可配置，方便以后替换</label></div><p class="jrf-count" data-total="8"><span>已勾选</span></p></div><p class="jrf-c">先盘点再升级，最后实测。</p></div>
<!-- /figure -->

**TLS 库。** OpenSSL 3.5 在 2025 年 4 月发布，支持 ML-KEM、ML-DSA 和 SLH-DSA，是长期支持版，维护到 2030 年 4 月 8 日。官方公告写明，3.0 的安全修复到 2026 年 9 月 7 日为止。还停在 3.0 的项目，这次正好一起升。

**SSH。** 从 OpenSSH 10.1 起，如果连接没用后量子密钥协商，客户端会警告你。看到警告，最好的办法是升级服务器，而不是关掉提示。

**网站。** 用 CDN 的话，先查它支持到哪一段。以 Cloudflare 为例，访客到它这段支持后量子密钥协商，但前提是访客的浏览器也支持。

它到你源站那一段，还要看源站支不支持。另外，登录用的 JWT 签名和 TLS 是两回事，要单独盘点。

## 什么不用慌，什么不要做？

不用连夜把系统推倒重写。浏览器、云服务和常见协议库会替你做掉很大一部分。

不要自己写加密算法，也不要照着论文手搓一个 ML-KEM。用维护中的库和协议默认值。

不要只换不验。英国 NCSC 提醒，配置错了服务可能照常运行，却悄悄退回传统算法。要实际检查协商出来的是什么。

混合方案值得优先考虑，也就是新旧两种算法一起上，一种意外失手，另一种还能顶着。比如 `mlkem768x25519-sha256` 把新算法和经典算法叠在一起用，就像门上装两把原理不同的锁。

## 常见误区

- **“量子计算机还没来，以后再说。”** 要长期保密的数据，现在传输就有被录下的风险。
- **“网站有 HTTPS 就安全了。”** 要看握手用的是哪种密钥协商。
- **“开了后量子加密就迁完了。”** 证书和签名是另一块工作。
- **“AI 把后量子算法破解了。”** 联合声明和 CIRG 的说法都不支持这个结论。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-security-guide-08-post-quantum-migration)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- 看看眼前更急的威胁：[代理式攻击怎么防](https://jracademy.ai/wiki/agent-security-guide/07-defend-agentic-attacks)
- 数据在云端处理时谁能看到：[AI 私有推理是什么](https://jracademy.ai/wiki/agent-security-guide/09-private-ai-inference)

今天就能做的一件小事：在常用的那台机器上运行 `ssh -V`，看看版本够不够新。

## 资料来源

- CIRG：格密码新发现的初步评估：https://cirg.org/statements/1/
- CISA：密码与网络安全能力联合声明：https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- OpenAI 与 Anthropic 联合声明：https://openai.com/index/joint-statement-recent-advances-cryptography
- Cloudflare：Post-quantum cryptography is still safe：https://blog.cloudflare.com/pq-is-still-safe/
- Cloudflare：Project Quantum Leap：https://blog.cloudflare.com/project-quantum-leap/
- Cloudflare 文档：Post-quantum cryptography：https://developers.cloudflare.com/ssl/post-quantum-cryptography/
- NIST：Post-Quantum Cryptography 项目页：https://csrc.nist.gov/projects/post-quantum-cryptography
- NIST IR 8547 初稿页面：https://csrc.nist.gov/pubs/ir/8547/ipd
- NIST FIPS 203：https://csrc.nist.gov/pubs/fips/203/final
- NIST FIPS 204：https://csrc.nist.gov/pubs/fips/204/final
- OpenSSH：Post-Quantum Cryptography：https://www.openssh.org/pq.html
- OpenSSL 3.5 发布公告：https://openssl-library.org/post/2025-04-08-openssl-35-final-release/
- 英国 NCSC：后量子迁移时间表：https://www.ncsc.gov.uk/guidance/pqc-migration-timelines
- 澳洲 ASD：后量子迁移规划：https://www.cyber.gov.au/business-government/secure-design/planning-for-post-quantum-cryptography

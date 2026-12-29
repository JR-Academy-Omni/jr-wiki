---
title: "AI 智能体怎么登录和授权：身份、委托和最小权限"
wiki: "agent-protocols-guide"
order: 7
description: "别让智能体拿着你的长期密钥假装是你。给它自己的身份，用 OAuth 做限范围、限对象的委托，每个令牌只对一个服务有效，需要时再加权限，出事能单独停掉并查到记录。"
---

**快速回答**

智能体登录别人的系统，要分清三件事：它是谁、它代表谁、它能做什么。稳妥的做法是给它自己的身份，由用户或公司明确授权给它，发的令牌只对指定服务有效、权限尽量小。

- 不要把同一个长期密钥交给智能体，让它“以你的名义”随便干活
- 代表用户访问工具，主流路子是 OAuth，MCP 的授权规范就建在它上面
- 令牌要绑定受众（audience，也就是“这张票给哪家用”），拿到别处应当被拒
- 网站想认出来的是哪家机器人，可以看 Web Bot Auth，不过它还是草案
- 公司里可以让统一身份系统决定谁能用哪个工具，离职时在一处停发

## 智能体登录到底难在哪？

人登录很简单：账号、密码、短信验证码，屏幕前坐着一个活人。智能体不一样，它可能半夜跑任务，可能同时开很多个，中间还会再叫别的服务。

比如你要让一个智能体帮你排会：读你的日历，找同事的空档，订一间会议室，再发邀请。最偷懒的办法，是把你的账号密钥直接贴给它。

这就像把家里总钥匙、车钥匙和保险柜密码串在一起，交给临时帮忙浇花的人。花是浇上了，可你说不清他还开过哪扇门。日志里看到的全是“你”干的。

所以先把问题拆开问：

<!-- figure:three-questions -->
<div class="jrf" role="group" aria-label="登录问题其实是三个问题"><style>.jrf { margin: 32px 0; padding: 20px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 20px; background: var(--jc-canvas-pure, #fff); color: var(--jc-ink, #1f1b2d); font-size: 15px; line-height: 1.7; } .jrf * { box-sizing: border-box; } .jrf ol, .jrf ul { list-style: none; margin: 0; padding: 0; } .jrf li + li { margin-top: 0; } .jrf b { font-weight: 700; } .jrf em, .jrf i, .jrf u, .jrf s { font-style: normal; text-decoration: none; } .jrf p.jrf-t { margin: 0 0 14px; font-size: 17px; font-weight: 700; line-height: 1.5; } .jrf .jrf-t small { display: inline-block; margin-left: 6px; color: var(--jc-slate, #6b6478); font-size: 13px; font-weight: 400; } .jrf p.jrf-c { margin: 14px 0 0; color: var(--jc-slate, #6b6478); font-size: 13px; line-height: 1.7; } .jrf .t-coral { --f: var(--jc-coral, #ff7a66); --w: var(--jc-wash-coral, #ffefe9); --d: var(--jc-coral-deep, #c63d29); } .jrf .t-sky { --f: var(--jc-sky, #5daeff); --w: var(--jc-wash-sky, #e8f2ff); --d: var(--jc-sky-deep, #2563d6); } .jrf .t-mint { --f: var(--jc-mint, #3dd9a9); --w: var(--jc-wash-mint, #dcf6ec); --d: var(--jc-mint-deep, #0f7a57); } .jrf .t-sunshine { --f: var(--jc-sunshine, #ffd43b); --w: var(--jc-wash-sunshine, #fff7d6); --d: var(--jc-sunshine-deep, #8a5f00); } .jrf .t-bubblegum { --f: var(--jc-bubblegum, #ff6ba9); --w: var(--jc-wash-bubblegum, #ffeaf3); --d: var(--jc-bubblegum-deep, #c2185b); } .jrf .jrf-flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; } .jrf .jrf-flow li { display: flex; flex-direction: column; gap: 4px; padding: 14px; border-radius: 14px; background: var(--w); } .jrf .jrf-n { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 50%; background: var(--d); color: #fff; font-size: 13px; font-weight: 700; } .jrf .jrf-layers { display: grid; gap: 8px; } .jrf .jrf-layers li { display: grid; grid-template-columns: minmax(120px, 190px) 1fr auto; gap: 4px 16px; align-items: center; padding: 12px 16px; border-left: 6px solid var(--f); border-radius: 12px; background: var(--w); } .jrf .jrf-layers em { padding: 2px 10px; border-radius: 99px; background: #fff; color: var(--d); font-size: 13px; } .jrf .jrf-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; } .jrf .jrf-cards > div { padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-cards b, .jrf .jrf-tabs > div b { display: block; margin-bottom: 4px; color: var(--d); font-size: 16px; } .jrf .jrf-cards ul li, .jrf .jrf-tabs ul li { position: relative; margin-top: 6px; padding-left: 16px; } .jrf .jrf-cards ul li::before, .jrf .jrf-tabs ul li::before { content: ""; position: absolute; left: 0; top: .65em; width: 7px; height: 7px; border-radius: 50%; background: var(--d); } .jrf .jrf-seq li { display: grid; grid-template-columns: minmax(210px, 270px) 1fr; gap: 4px 16px; align-items: center; padding: 10px 0; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-seq li:first-child { border-top: 0; } .jrf .jrf-who { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; } .jrf .jrf-who i { padding: 2px 10px; border-radius: 99px; background: var(--w); color: var(--d); font-size: 13px; font-weight: 700; } .jrf .jrf-tabs { display: flex; flex-wrap: wrap; gap: 8px; } .jrf .jrf-tabs > input { position: absolute; width: 1px; height: 1px; margin: 0; opacity: 0; } .jrf .jrf-tabs > label { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border: 1px solid var(--jc-hairline, #efe8da); border-radius: 99px; background: var(--jc-surface, #fff8ee); cursor: pointer; font-size: 14px; font-weight: 600; line-height: 1.4; } .jrf .jrf-tabs > input:checked + label { border-color: var(--jc-ink, #1f1b2d); background: var(--jc-ink, #1f1b2d); color: #fff; } .jrf .jrf-tabs > input:focus-visible + label, .jrf .jrf-check input:focus-visible, .jrf summary:focus-visible { outline: 3px solid var(--jc-focus, #2563d6); outline-offset: 2px; } .jrf .jrf-tabs > div { display: none; flex: 1 0 100%; padding: 16px; border-radius: 14px; background: var(--w); } .jrf .jrf-tabs > div em { display: block; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--f); font-size: 14px; } .jrf .jrf-tabs > input:nth-of-type(1):checked ~ div:nth-of-type(1), .jrf .jrf-tabs > input:nth-of-type(2):checked ~ div:nth-of-type(2), .jrf .jrf-tabs > input:nth-of-type(3):checked ~ div:nth-of-type(3), .jrf .jrf-tabs > input:nth-of-type(4):checked ~ div:nth-of-type(4), .jrf .jrf-tabs > input:nth-of-type(5):checked ~ div:nth-of-type(5), .jrf .jrf-tabs > input:nth-of-type(6):checked ~ div:nth-of-type(6) { display: block; } .jrf .jrf-check { counter-reset: jrf-done; } .jrf .jrf-check > div { display: flex; align-items: flex-start; gap: 10px; border-top: 1px dashed var(--jc-hairline, #efe8da); } .jrf .jrf-check > div:first-child { border-top: 0; } .jrf .jrf-check input { flex: none; width: 20px; height: 20px; margin: 14px 0 0; accent-color: var(--jc-mint-deep, #0f7a57); } .jrf .jrf-check input:checked { counter-increment: jrf-done; } .jrf .jrf-check label { flex: 1; padding: 11px 0; cursor: pointer; } .jrf .jrf-check p.jrf-count { margin: 8px 0 0; padding: 8px 14px; border-radius: 12px; background: var(--jc-wash-mint, #dcf6ec); color: var(--jc-mint-deep, #0f7a57); font-weight: 700; } .jrf .jrf-count::after { content: " " counter(jrf-done) " / " attr(data-total); } .jrf .jrf-reveal details { padding: 0 16px; border-radius: 12px; background: var(--jc-surface, #fff8ee); } .jrf .jrf-reveal details + details { margin-top: 8px; } .jrf .jrf-reveal summary { padding: 11px 0; cursor: pointer; font-weight: 600; } .jrf .jrf-reveal details > div { padding: 0 0 14px; } .jrf .jrf-time li { display: grid; grid-template-columns: 150px 1fr; gap: 2px 16px; padding: 10px 0 10px 18px; border-left: 3px solid var(--jc-sky, #5daeff); } .jrf .jrf-time b { color: var(--jc-sky-deep, #2563d6); } .jrf .jrf-bars { display: grid; gap: 12px; } .jrf .jrf-bars > div { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; } .jrf .jrf-bars i { grid-column: 1 / -1; display: block; height: 12px; border-radius: 99px; background: var(--jc-hairline-soft, #f5efe3); overflow: hidden; } .jrf .jrf-bars s { display: block; height: 100%; border-radius: 99px; background: var(--jc-sky-deep, #2563d6); } @media (max-width: 600px) { .jrf { padding: 16px; } .jrf .jrf-flow { grid-template-columns: 1fr; } .jrf .jrf-layers li, .jrf .jrf-seq li, .jrf .jrf-time li { grid-template-columns: 1fr; } .jrf .jrf-layers em { justify-self: start; } }</style><p class="jrf-t">登录问题其实是三个问题 <small>点上面的按钮切换</small></p><div class="jrf-tabs"><input type="radio" name="jrf-apg07-three-questions" id="jrf-apg07-three-questions-1" checked><label for="jrf-apg07-three-questions-1">它是谁</label><input type="radio" name="jrf-apg07-three-questions" id="jrf-apg07-three-questions-2"><label for="jrf-apg07-three-questions-2">它代表谁</label><input type="radio" name="jrf-apg07-three-questions" id="jrf-apg07-three-questions-3"><label for="jrf-apg07-three-questions-3">它能做什么</label><div class="t-coral"><b>身份</b><span>这个请求是哪个程序或智能体发出的。</span><ul><li>给智能体单独的身份</li><li>工作负载身份，如 SPIFFE</li><li>网站认机器人，可看 Web Bot Auth 草案</li></ul><em>别和员工账号混用</em></div><div class="t-sky"><b>委托</b><span>它在替哪个人或哪个组织办事。</span><ul><li>用户在授权页同意</li><li>令牌里区分动手的人和授权的人</li><li>企业里由身份系统决定</li></ul><em>委托不等于冒充</em></div><div class="t-mint"><b>权限</b><span>对哪个服务、能做哪些动作、多久有效。</span><ul><li>令牌绑定受众</li><li>scope 从小开始</li><li>过期和撤销</li></ul><em>服务端自己也要检查</em></div></div><p class="jrf-c">点开每一项，看它靠什么回答。</p></div>
<!-- /figure -->

这三个问题对应不同的技术，没有哪一个协议一口气全包了。想先看各协议分工，可以翻 [智能体协议地图](https://jracademy.ai/wiki/agent-protocols-guide/01-agent-protocols-map)。

## 它是谁：智能体要不要有自己的身份？

要。机器身份说白了，就是给程序发的“工牌”：它证明“我是哪个服务”，和某个员工的账号分开。

这件事在服务器世界早就有人做。SPIFFE 是一套开源标准，给运行中的软件发身份。它的核心是一种有效期很短的加密身份文件，叫 SVID。服务之间拿它互相认证，可以替代密码或 API 密钥。

专门给智能体发身份的产品也出来了。微软的 Entra Agent ID 用来创建和管理智能体身份，官方页面说它支持 OAuth 2.0、MCP 和 A2A 等协议，所有认证和活动都会记日志。

Salesforce 在 2026 年 12 月 3 日发布 Agent Identity，公告里点出一个很实在的问题：现在很多智能体和雇它的员工共用同一个登录，分不清哪步是人做的、哪步是智能体做的。公告称代表员工干活的智能体权限不会超过那个员工，相关功能 12 月 8 日正式可用。

标准层面还在赶路。美国 NIST 的 AI 智能体标准计划里，有一份关于软件和智能体身份与授权的概念文件，目前是草稿。IETF 有一份智能体认证授权的草案，原来的个人版本已被工作组版本 `draft-ietf-wimse-aims` 取代。它的思路是复用 WIMSE（跨系统的工作负载身份）和 OAuth 这些现成标准，不另造协议。

## 它代表谁：委托和冒充差在哪？

OAuth 是“授权不交密码”的通行做法：你在授权页点同意，对方拿到一个令牌（token，临时通行证），而不是你的密码。

RFC 8693 是一份正式标准，讲怎么用一个令牌换另一个令牌。它把两种情况分得很清楚：

- 冒充（impersonation）：A 拿到令牌后，在授权范围内和 B 分不出来
- 委托（delegation）：A 保留自己的身份，并且明说“我在替 B 办事”

<!-- figure:impersonate-vs-delegate -->
<div class="jrf" role="group" aria-label="委托能看出谁在动手，冒充看不出"><p class="jrf-t">委托能看出谁在动手，冒充看不出</p><div class="jrf-cards"><div class="t-coral"><b>共用长期密钥</b><span>把你的钥匙直接交出去</span><ul><li>权限往往过大</li><li>日志里只有你</li><li>要停就得换钥匙</li></ul></div><div class="t-sunshine"><b>冒充</b><span>令牌代表你，智能体和你分不出来</span><ul><li>可限范围和时间</li><li>接收方看到的是你</li></ul></div><div class="t-mint"><b>委托</b><span>智能体有自己的身份，写明替你办事</span><ul><li>两个身份都在</li><li>审计能分清</li></ul></div></div><p class="jrf-c">区分方式来自 RFC 8693；共用密钥是常见的反面做法。</p></div>
<!-- /figure -->

委托在令牌里可以用 `act` 这个字段写明当前是谁在动手，多层转手时还能嵌套记下链条。不过标准也说了，最终发不发这种复合令牌，由授权服务器和它的策略决定。别默认你用的平台一定支持。

排会这个例子里，你想要的记录是“排会智能体替你订了房间”，而不是“你订了房间”。

## 它能做什么：令牌为什么要绑定受众？

假设排会智能体手里有一张日历服务的令牌。如果会议室服务收到它也照单全收，那任何一家拿到令牌的服务，都能反过来冒用它。

MCP 授权规范（2026-07-28 版）在这点上写得很硬：

- 客户端申请令牌时必须带 `resource` 参数，说清打算给哪个 MCP 服务器用
- 服务器必须检查令牌是不是专门发给自己的
- 服务器不能接收或转手别的令牌

最后一条针对的是“令牌直通”：MCP 服务器收下令牌不检查，原样递给下游接口。官方安全文档把它列为明确禁止的反模式。后果包括绕过限流和校验，日志里也看不清到底是谁在调。

客户端怎么知道该去哪儿要令牌？靠 RFC 9728 定义的“受保护资源元数据”，相当于服务门口贴的告示：找哪个授权服务器。MCP 服务器必须实现它。

补一句适用范围：授权在 MCP 里是可选的。上面这套流程针对 HTTP 传输；本地用 STDIO 方式运行的，规范建议从环境里取凭据。MCP 本身还不熟的话，先看 [MCP 入门](https://jracademy.ai/wiki/ai-agent-guide/section/frameworks/mcp-guide)。

## 最小权限怎么做，而不是喊口号？

权限范围在 OAuth 里叫 scope。常见的偷懒是一开始把所有 scope 全要来，用户看着长长一串，要么闭眼点同意，要么直接关掉。

MCP 安全文档建议反过来：先给基础的小权限，做到某一步不够了再加。服务器返回 403 和 `insufficient_scope`，告诉客户端这次操作缺什么。

落到排会智能体上：

1. 开始只要“读日历空档”
2. 真要订房间时，再申请“写日程”
3. 删除别人的会议，干脆不给
4. 每次提权都记一条日志，写明申请了什么、给了什么

安全文档还点名不要用 `*`、`all`、`full-access` 这类大包大揽的范围，也提醒服务端别只看令牌里写了什么，自己的授权逻辑照样要查。更完整的防护思路看 [智能体安全风险地图](https://jracademy.ai/wiki/agent-security-guide/01-agent-security-map)。

## 公司里几十个工具，要员工一个个点授权吗？

不用。MCP 有个扩展叫 Enterprise-Managed Authorization（企业统一授权），让公司的身份系统（IdP，就是你公司那个单点登录）来拍板。

<!-- figure:enterprise-flow -->
<div class="jrf" role="group" aria-label="企业授权：身份系统点头，工具才发令牌"><p class="jrf-t">企业授权：身份系统点头，工具才发令牌</p><ol class="jrf-seq"><li><span class="jrf-who"><i class="t-coral">员工</i><u aria-label="发给">→</u><i class="t-sky">身份系统</i></span><span>用公司账号单点登录</span></li><li><span class="jrf-who"><i class="t-mint">客户端</i><u aria-label="发给">→</u><i class="t-sky">身份系统</i></span><span>拿登录凭据换一张给指定工具的 ID-JAG</span></li><li><span class="jrf-who"><i class="t-sky">身份系统</i><u aria-label="发给">→</u><i class="t-mint">客户端</i></span><span>按策略决定，通过才发 ID-JAG</span></li><li><span class="jrf-who"><i class="t-mint">客户端</i><u aria-label="发给">→</u><i class="t-sunshine">授权服务</i></span><span>交 ID-JAG，换访问令牌</span></li><li><span class="jrf-who"><i class="t-mint">客户端</i><u aria-label="发给">→</u><i class="t-bubblegum">MCP 服务</i></span><span>带访问令牌调用工具</span></li></ol><p class="jrf-c">从上往下看；依据 MCP 的 Enterprise-Managed Authorization 扩展。</p></div>
<!-- /figure -->

中间那张凭据叫 ID-JAG。身份系统按用户组、角色和条件访问规则决定发不发，没权限的人根本拿不到。

有个细节别漏：管理员撤销权限后，新的 ID-JAG 不再发，但已经发出去的访问令牌会继续有效，直到过期或被单独吊销。想要“一关就停”，令牌有效期就得短，或者另做吊销。

ID-JAG 本身还是 IETF OAuth 工作组的草案，我们看到的是第 06 版，目标是标准轨道。MCP 扩展默认不开启，各家客户端支持程度也不一样，上线前要查。

## 网站怎么知道来的是哪家机器人？

前面说的是智能体代表用户访问账户。还有另一头：一个公开网站收到请求，想知道“这真是某某家的机器人吗”。

浏览器自报的 User-Agent 谁都能伪造，IP 名单维护起来又很累。Web Bot Auth 的办法是让机器人运营方用私钥给每个 HTTP 请求签名，公钥放在自家域名的固定目录里，网站拿来验。

Cloudflare 已经把它当作验证机器人和智能体的一种方法。接入时要注意几条：

- 私钥只放在自己运营的服务器上，不能打包进发给用户的应用
- 签名的过期时间设短一些，降低被重放的风险
- 签名证明的是机器人运营方，不是背后那位最终用户

它的身份是草案：我们看到的架构草案第 05 版，目标类别是 Informational，页面标注 2026 年 9 月 3 日到期，这个日子已经过了，动手前先去 IETF 页面看有没有新版。Cloudflare 实现的是更早的版本，照着平台文档做，别只看最新草稿。网站这一侧怎么配合，见 [网站怎么给智能体用](https://jracademy.ai/wiki/agent-protocols-guide/09-agent-ready-website)。

## 哪些是正式标准，什么时候不用搞这么复杂？

| 名称 | 状态 | 管什么 |
|---|---|---|
| RFC 8693 | 正式标准 | 令牌交换、委托 |
| RFC 9728 | 正式标准 | 资源元数据 |
| ID-JAG | IETF 草案 | 跨应用授权 |
| Web Bot Auth | IETF 草案 | 机器人验证 |

另外，MCP 授权规范引用的 OAuth 2.1 本身也还是 IETF 草案。

如果只是本地脚本读你自己机器上的文件，不联网、不碰别人的数据，没必要搭一套身份系统。把密钥放在环境变量里、权限设成只读、别提交进仓库，通常够用。

一旦出现下面任何一种情况，就该认真做：替别人办事、能花钱或删数据、多人共用、出了事要追责。花钱的授权另有一套，见 [智能体怎么付款](https://jracademy.ai/wiki/agent-protocols-guide/08-agent-payments)。

上线前拿这张清单过一遍：

<!-- figure:auth-checklist -->
<div class="jrf" role="group" aria-label="上线前八项都能勾上再放行"><p class="jrf-t">上线前八项都能勾上再放行 <small>可以直接勾选，刷新后清空</small></p><div class="jrf-check"><div><input type="checkbox" id="jrf-apg07-auth-checklist-1"><label for="jrf-apg07-auth-checklist-1">智能体有单独身份，不借用员工账号</label></div><div><input type="checkbox" id="jrf-apg07-auth-checklist-2"><label for="jrf-apg07-auth-checklist-2">仓库和前端代码里没有长期密钥</label></div><div><input type="checkbox" id="jrf-apg07-auth-checklist-3"><label for="jrf-apg07-auth-checklist-3">日志能分清谁动手、代表谁</label></div><div><input type="checkbox" id="jrf-apg07-auth-checklist-4"><label for="jrf-apg07-auth-checklist-4">每个令牌只对一个服务有效，服务端会检查受众</label></div><div><input type="checkbox" id="jrf-apg07-auth-checklist-5"><label for="jrf-apg07-auth-checklist-5">不把收到的令牌原样转给下游</label></div><div><input type="checkbox" id="jrf-apg07-auth-checklist-6"><label for="jrf-apg07-auth-checklist-6">权限从小开始，没有通配范围</label></div><div><input type="checkbox" id="jrf-apg07-auth-checklist-7"><label for="jrf-apg07-auth-checklist-7">令牌有过期时间，知道怎么撤销</label></div><div><input type="checkbox" id="jrf-apg07-auth-checklist-8"><label for="jrf-apg07-auth-checklist-8">能单独停掉这个智能体</label></div><p class="jrf-count" data-total="8"><span>已勾选</span></p></div><p class="jrf-c">边查边勾。</p></div>
<!-- /figure -->

## 常见误区

**“给智能体一个 API 密钥就算有身份了。”** 一把多处共用、长期不换的密钥，说明不了现在是谁、替谁在用。

**“用了 OAuth 就安全了。”** 不检查受众、scope 开得很大，一样出事。

**“Web Bot Auth 通过了，就该放行一切。”** 它只回答“是哪家机器人”，能做什么还得你的网站自己定。

**“撤销权限马上生效。”** 已经发出的令牌可能还能用到过期。

## 下一步

- **先免费注册：** [注册匠人账号](/user/sign-up?redirectTo=%2Fblog%2Fagent-protocols-guide-07-agent-identity-authorization)，不花钱，注册完会回到这一篇。注册后可以做 [AI Engineer 面试准备度自测](https://jracademy.ai/readiness-assessment)，结果留在账号里。
- [A2A 协议：两个智能体怎么互相派活](https://jracademy.ai/wiki/agent-protocols-guide/04-a2a-protocol)
- [智能体怎么付款：AP2、x402、ACP](https://jracademy.ai/wiki/agent-protocols-guide/08-agent-payments)
- [智能体安全基础](https://jracademy.ai/wiki/ai-agent-guide/section/production/security)

今天就能做的一件小事：翻出你给智能体用的密钥，看看它能做的事是不是比任务需要的多。

## 资料来源

- MCP 授权规范：https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
- MCP 企业统一授权扩展：https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization
- MCP 安全最佳实践：https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices
- RFC 8693 OAuth 2.0 Token Exchange：https://www.rfc-editor.org/rfc/rfc8693.txt
- RFC 9728 OAuth 2.0 Protected Resource Metadata：https://www.rfc-editor.org/rfc/rfc9728.txt
- Identity Assertion JWT Authorization Grant 草案：https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-assertion-authz-grant/
- AI Agent Authentication and Authorization 草案页：https://datatracker.ietf.org/doc/draft-klrc-aiagent-auth/
- Web Bot Auth 架构草案：https://datatracker.ietf.org/doc/html/draft-meunier-web-bot-auth-architecture
- Cloudflare Web Bot Auth 文档：https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/
- NIST AI 智能体标准计划：https://www.nist.gov/caisi/ai-agent-standards-initiative
- Microsoft Entra Agent ID：https://learn.microsoft.com/en-us/entra/agent-id/identity-professional/microsoft-entra-agent-identities-for-ai-agents
- Salesforce Agent Identity 公告：https://www.salesforce.com/news/stories/agent-identity-business-context/
- SPIFFE Overview：https://spiffe.io/docs/latest/spiffe-about/overview/

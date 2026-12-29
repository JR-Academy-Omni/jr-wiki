---
title: "团队一起用编码智能体，规则怎么统一管？"
wiki: "harness-engineering"
order: 51
description: "把规则分成公司强制、仓库共享、个人习惯三层，讲清 Claude Code、Codex、Cursor 各放哪里，密钥、日志和预算怎么管，附一页团队约定模板。"
---

团队里五个人用编码智能体，往往是五套玩法。有人让它自动跑命令，有人每步都要确认；有人的项目说明写了三百行，有人一行没有。出了事一查，连谁开过什么权限都说不清。

办法是把规则分层：公司强制的、仓库共享的、个人习惯的。每条规则只放一层。编码智能体的 harness（模型外面那一整层规则、权限和工具）本来就支持这么分，你要做的是想清楚什么放哪。

## 三层各管什么

<!-- fig:51-team -->
<figure class="hxf"><style>
.hxf{margin:28px 0;padding:16px 12px;border:1px solid var(--jc-hairline,#efe8da);border-radius:20px;background:var(--jc-canvas,#fffef7);color:var(--jc-ink,#1f1b2d)}
.hxf svg{display:block;width:100%;max-width:560px;height:auto;margin:0 auto}
.hxf svg text{font-family:inherit;fill:var(--jc-ink,#1f1b2d)}
.hxf .s{fill:var(--jc-slate,#6b6478)}
.hxf .b{font-weight:650}
.hxf .plain{fill:var(--jc-canvas-pure,#fff);stroke:var(--jc-slate,#6b6478)}
.hxf .coral{fill:var(--jc-wash-coral,#ffefe9);stroke:var(--jc-coral,#ff7a66)}
.hxf .sky{fill:var(--jc-wash-sky,#e8f2ff);stroke:var(--jc-sky,#5daeff)}
.hxf .mint{fill:var(--jc-wash-mint,#dcf6ec);stroke:var(--jc-mint,#3dd9a9)}
.hxf .sun{fill:var(--jc-wash-sunshine,#fff7d6);stroke:var(--jc-sunshine,#ffd43b)}
.hxf .dash{fill:none;stroke:var(--jc-slate,#6b6478);stroke-dasharray:5 5}
.hxf .f-coral{fill:var(--jc-coral,#ff7a66)}.hxf .f-sky{fill:var(--jc-sky,#5daeff)}.hxf .f-mint{fill:var(--jc-mint,#3dd9a9)}.hxf .f-sun{fill:var(--jc-sunshine,#ffd43b)}.hxf .f-line{fill:var(--jc-hairline,#efe8da)}
.hxf .ln{fill:none;stroke:var(--jc-slate,#6b6478);stroke-width:1.8;stroke-linecap:round}
.hxf .hd{fill:var(--jc-slate,#6b6478)}
.hxf figcaption{max-width:560px;margin:0 auto;padding-top:12px;font-size:13px;line-height:1.7;color:var(--jc-slate,#6b6478)}
.hxf-t{position:relative;display:flex;flex-wrap:wrap;gap:8px;margin:0 auto 14px;max-width:560px}
.hxf-t>input{position:absolute;opacity:0;width:1px;height:1px}
.hxf-t>label{padding:9px 14px;border:1px solid var(--jc-slate,#6b6478);border-radius:999px;font-size:14px;line-height:1.4;cursor:pointer;background:var(--jc-canvas-pure,#fff)}
.hxf-t>input:checked+label{background:var(--jc-ink,#1f1b2d);color:var(--jc-canvas-pure,#fff);border-color:var(--jc-ink,#1f1b2d)}
.hxf-t>input:focus-visible+label{outline:3px solid var(--jc-focus,#2563d6);outline-offset:2px}
.hxf-p{display:none;flex-basis:100%;order:9;margin-top:6px}
.hxf-p>.n{margin:10px 0 0;font-size:14px;line-height:1.75}
@media(max-width:600px){.hxf{margin:28px -14px;padding:14px 6px}.hxf figcaption,.hxf-p>.n,.hxf-t{padding-left:8px;padding-right:8px}.hxf-p{margin-left:-8px;margin-right:-8px}}
.hxf-t>input:nth-of-type(1):checked~.hxf-p:nth-of-type(1){display:block}
.hxf-t>input:nth-of-type(2):checked~.hxf-p:nth-of-type(2){display:block}
.hxf-t>input:nth-of-type(3):checked~.hxf-p:nth-of-type(3){display:block}
.hxf-t>input:nth-of-type(4):checked~.hxf-p:nth-of-type(4){display:block}
.hxf-t>input:nth-of-type(5):checked~.hxf-p:nth-of-type(5){display:block}
.hxf-t>input:nth-of-type(6):checked~.hxf-p:nth-of-type(6){display:block}
.hxf-t>input:nth-of-type(7):checked~.hxf-p:nth-of-type(7){display:block}
.hxf-t>input:nth-of-type(8):checked~.hxf-p:nth-of-type(8){display:block}
</style><svg viewBox="0 0 360 276" role="img" aria-label="三层规则：公司强制最少最硬，仓库共享居中，个人习惯最多最松"><rect x="74" y="8" width="212" height="78" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="34.26" font-size="16" text-anchor="middle" class="b">公司强制</text><text x="180" y="52.76" font-size="13.5" text-anchor="middle" class="s">禁区、数据、日志</text><text x="180" y="71.26" font-size="13.5" text-anchor="middle" class="s">个人改不了</text><rect x="41" y="96" width="278" height="78" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="122.26" font-size="16" text-anchor="middle" class="b">仓库共享</text><text x="180" y="140.76" font-size="13.5" text-anchor="middle" class="s">项目说明、检查、钩子、技能</text><text x="180" y="159.26" font-size="13.5" text-anchor="middle" class="s">改它要走代码审查</text><rect x="8" y="184" width="344" height="78" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="210.26" font-size="16" text-anchor="middle" class="b">个人习惯</text><text x="180" y="228.76" font-size="13.5" text-anchor="middle" class="s">语气、快捷命令、默认模型</text><text x="180" y="247.26" font-size="13.5" text-anchor="middle" class="s">自己说了算</text></svg><figcaption>越往上条数越少、越硬。一条规则只放一层，免得改了这边漏了那边。</figcaption></figure>

图里从上往下，越靠上条目越少、越硬。

| 层 | 放什么 | 谁能改 |
|---|---|---|
| 公司强制 | 禁区、数据、日志 | 管理员 |
| 仓库共享 | 项目说明、检查、技能 | 走代码审查 |
| 个人习惯 | 语气、快捷命令 | 自己 |

判断放哪层，问一句就行：这条被某个人关掉，后果谁担？公司担，放最上层；团队返工，放仓库；只是他自己不顺手，放个人。

## 公司强制层：个人改不了的那几条

这层要少。塞进一堆代码风格偏好，大家很快就会想办法绕开。

Claude Code 把这层叫 managed settings（托管设置）。按[设置文档](https://code.claude.com/docs/en/settings)，它的优先级最高，个人文件和命令行参数都盖不过它（个别“更严格的值优先”的键除外）。下发方式有两类：在 claude.ai 后台配置的[服务器下发设置](https://code.claude.com/docs/en/server-managed-settings)（Team 和 Enterprise 套餐才有），或者用设备管理工具往机器上放配置文件。下面是官方文档里的写法：

```json
{
  "permissions": {
    "deny": [
      "Bash(curl *)",
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)"
    ],
    "disableBypassPermissionsMode": "disable"
  },
  "allowManagedPermissionRulesOnly": true
}
```

它禁掉了几类读取和命令，关掉跳过权限的模式，并限制开发者自己的权限规则生效。抄之前想清楚最后一项，它会让大家平时攒的放行规则受限。

同一页文档也把漏洞写明了：`Bash(curl *)` 认不出 `sh -c 'curl …'`；只靠 `Read` 规则，脚本和 MCP 服务仍能打开被禁的文件。要真挡住，得配[沙箱和网络限制](/wiki/harness-engineering/15-sandbox-permissions)。

还有三个下发的坑：

- 服务器下发的设置在启动时拉取、之后每小时刷新，拉取失败时会话可能不带它运行。要求失败就退出，可以开 `forceRemoteSettingsRefresh`。
- 用公司 Console API key 的 CI 任务，收不到 claude.ai 后台配的设置。
- 设备有统一管理的话，文档认为落到机器上的方式更难被用户改动。

Codex 这边，管理员用 `requirements.toml` 约束，比如它能强制日志导出设置，也能用 `allowed_approval_policies` 限定审批策略，见 [Codex 审批与安全](https://learn.chatgpt.com/docs/agent-approvals-security)。Cursor（[规则文档](https://docs.grok.com/build/agents-window/rules)现在挂在 Grok Build 名下）在 Team 和 Enterprise 套餐提供团队规则，管理员可以设成强制。文档同时提醒，AI 指引不该是你唯一的安全控制。规则是说给模型听的，权限和沙箱才拦得住动作。

## 仓库共享层：跟代码一起审

项目说明、权限规则、[钩子](/wiki/harness-engineering/17-agent-hooks)、技能，都提交进仓库，改它们和改代码一样走审查。

Claude Code 用 `.claude/settings.json` 放团队共享设置。要注意，它并不“硬”：同一个键，个人的 `.claude/settings.local.json` 会盖过它。权限列表是各层合并的，单值设置则以层级高的为准。所以必须守住的东西，要么上移到公司层，要么在 CI 里再查一遍。

Codex 读仓库里的 `.codex/config.toml`，但[只有项目被信任时才加载](https://learn.chatgpt.com/docs/config-file/config-advanced)。一些键写在项目里会被忽略，比如 `model_provider` 和 `otel`，这类要放用户级配置。

项目说明怎么写，见 [AGENTS.md 和 CLAUDE.md 写法](/wiki/harness-engineering/06-agents-md-claude-md)，这里只补一条团队纪律：同一个错出现两次，就提一个改规则的合并请求。

## 个人层：随他去

回复语气、快捷命令、默认模型这类，放 `~/.claude/settings.json` 或各工具的用户级配置。别管太多。个人层里试出来好用的东西，再提议挪进仓库层。

## 一条规则该放哪：拿几个常见的练手

分层最容易卡在具体规则上，拿团队里常吵的几件事过一遍。

**“不许读生产密钥。”** 泄露了是公司的事，放公司层，再配沙箱。开发机上干脆没有生产密钥，比任何规则都省心。

**“提交前必须跑测试。”** 漏了是团队返工，放仓库层：项目说明里写一句，钩子里自动跑，CI 里再兜底。三处作用不同，说明是提醒，钩子是本地拦截，CI 是合并前的最后一关。

**“回复用中文。”** 只影响自己看着舒不舒服，放个人层。如果团队要求提交信息用英文，那是仓库层的事，和回复语言分开写。

**“推送前要问人。”** 先放仓库层的权限规则里。要是发生过误推到主分支，再考虑上移，同时在代码托管平台开分支保护。能在服务器端挡住的事，别只指望每个人电脑上的配置。

拿不准的先放低一层，出过事再往上挪。往下放很难，因为没人愿意第一个说“这条强制可以撤了”。

## 密钥、日志和钱

**密钥。** 不写进项目说明，不提交进仓库。禁读 `.env` 是一道，更稳的是开发机上只放测试用的密钥。

**日志。** 想知道团队怎么用，可以开 OpenTelemetry 导出。Claude Code [默认不记录提示词内容](https://code.claude.com/docs/en/monitoring-usage)，只记长度；打开 `OTEL_LOG_USER_PROMPTS` 等于开始收内容。Codex 的导出默认关闭，`log_user_prompt = false` 会脱敏提示词。提示词里可能有源码和敏感数据，要记内容，先告诉团队、定好谁能看、存多久。轨迹怎么用见[智能体出错怎么查](/wiki/harness-engineering/22-agent-observability-traces)。

**预算。** 别拍脑袋。[Claude Code 费用文档](https://code.claude.com/docs/en/costs)建议先找一小组人试点，量出基线再推广。那一页也有厂商给的平均花费，可以当参照，不过模型和用法不同差别很大，还是以你自己量的为准。支出上限在管理后台设，开发者用 `/usage` 看自己的。

## 一页团队约定模板

放进仓库，比如 `docs/agent-rules.md`：

```markdown
# 团队智能体约定

## 公司强制（管理员维护）
- 禁读：.env、secrets/
- 禁用跳过权限的模式
- 日志：记什么、谁能看、存多久

## 仓库共享（走代码审查）
- 项目说明：AGENTS.md
- 一条命令跑检查：______
- 要先问人：推送、部署、删数据、改依赖

## 个人
- 语气、快捷键、默认模型自己定

## 责任
- 智能体写的代码，提交人负责
- 规则维护人：______
- 每月删一次过期规则
```

## 按什么顺序推

1. 先收集：问问大家现在怎么用、出过什么岔子。
2. 建仓库层：一页项目说明加一条检查命令。
3. 小组试两周，记下它越界的地方。
4. 只把真出过事或后果严重的上移到公司层。
5. 开日志和预算提醒。
6. 在一台干净机器上验收：被禁的动作真被拦了吗？Claude Code 里用 `/status` 看生效的设置来源。

两三个人的小团队，做到仓库层就够了。别为了“治理”搭一套没人维护的东西。

常见误区：把所有偏好都强制下发；以为写进项目说明就等于禁止；配完从不验证有没有生效。

## 今天就能做的一件事

打开仓库看看有没有提交共享的项目说明。没有就写十行：怎么跑测试、哪些动作先问人。然后发给同事审。

想把这套做法学扎实，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F51-team-agent-governance)匠人账号，保存学习进度，继续看免费的 AI 工程师学习内容。带新人时，[AI 工程师学习路线](/learn/ai-engineer)也能当个参照。

## 参考资料

- [Claude Code settings](https://code.claude.com/docs/en/settings)：各层设置文件和优先级。
- [Server-managed settings](https://code.claude.com/docs/en/server-managed-settings)：后台下发、刷新机制和限制。
- [Claude Code monitoring](https://code.claude.com/docs/en/monitoring-usage)：导出什么、默认不记什么。
- [Claude Code costs](https://code.claude.com/docs/en/costs)：看用量、设支出上限。
- [Codex advanced config](https://learn.chatgpt.com/docs/config-file/config-advanced)：项目级配置、信任和遥测。
- [Codex approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security)：沙箱、审批和企业管理。
- [Rules](https://docs.grok.com/build/agents-window/rules)：团队规则、项目规则和优先顺序。

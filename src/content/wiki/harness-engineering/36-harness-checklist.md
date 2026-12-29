---
title: "给现有项目搭 Harness：从哪一步开始？"
wiki: "harness-engineering"
order: 36
description: "按第一天、第一周、第一个月给现有项目加 harness：六步顺序、每步做到什么算完成、怎么删掉没用的机制，附一页清单。"
---

手上有个跑了一阵子的项目，你让智能体进来干活：它装错依赖、改完不测、顺手动了不该动的文件。你想给它立规矩，打开文档一看，钩子、技能、子智能体、评测，一大堆，从哪下手？

从最近一次翻车下手。harness（模型外面那一整层）按六步搭：一条命令能跑能测、写一页说明、改完自动检查、收工前验收、划权限和沙箱、攒评测题。小项目做完前三步就够了。

<!-- fig:36-steps -->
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
</style><svg viewBox="0 0 360 376" role="img" aria-label="六步顺序：一条命令、短说明、快检查、收工验收、权限、评测"><rect x="14" y="8" width="332" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="27.97" font-size="14.5" text-anchor="middle" class="b">1 一条命令能跑能测</text><text x="180" y="46.47" font-size="13.5" text-anchor="middle" class="s">人和智能体都用它</text><path d="M180 56L180 64" class="ln"/><path d="M180 70L175.0 62.0L185.0 62.0Z" class="hd"/><rect x="14" y="70" width="332" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="89.97" font-size="14.5" text-anchor="middle" class="b">2 写一页项目说明</text><text x="180" y="108.47" font-size="13.5" text-anchor="middle" class="s">只写踩过的坑</text><path d="M180 118L180 126" class="ln"/><path d="M180 132L175.0 124.0L185.0 124.0Z" class="hd"/><rect x="14" y="132" width="332" height="48" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="151.97" font-size="14.5" text-anchor="middle" class="b">3 改完自动检查</text><text x="180" y="170.47" font-size="13.5" text-anchor="middle" class="s">格式、类型、相关测试</text><path d="M180 180L180 188" class="ln"/><path d="M180 194L175.0 186.0L185.0 186.0Z" class="hd"/><rect x="14" y="194" width="332" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="213.97" font-size="14.5" text-anchor="middle" class="b">4 收工前验收</text><text x="180" y="232.47" font-size="13.5" text-anchor="middle" class="s">没过就打回，有上限</text><path d="M180 242L180 250" class="ln"/><path d="M180 256L175.0 248.0L185.0 248.0Z" class="hd"/><rect x="14" y="256" width="332" height="48" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="275.97" font-size="14.5" text-anchor="middle" class="b">5 划好权限和沙箱</text><text x="180" y="294.47" font-size="13.5" text-anchor="middle" class="s">危险操作先问人</text><path d="M180 304L180 312" class="ln"/><path d="M180 318L175.0 310.0L185.0 310.0Z" class="hd"/><rect x="14" y="318" width="332" height="48" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="337.97" font-size="14.5" text-anchor="middle" class="b">6 攒一批评测题</text><text x="180" y="356.47" font-size="13.5" text-anchor="middle" class="s">改 harness 之前先跑</text></svg><figcaption>绿色三步当天能做完，小项目做到这里就够。蓝色一周内，红色等你要长期改它再说。</figcaption></figure>

图里绿色三步当天做完，蓝色两步放在第一周，红色那步等你打算长期改这套东西时再上。

## 为什么按这个顺序

后一步要靠前一步。没有能跑的检查命令，收工验收就没东西可查；说明里写“改完要测”，也得真有一条测试命令让它跑。权限和评测放后面，是因为它们要花更多心思设计，而你得先看过几次翻车，才知道该拦什么、该考什么。

例外有一个：项目能碰到生产数据、真实账号或付款接口的话，第 5 步提到最前面。改错代码能撤回，删错数据未必。

## 动手前：先记下它怎么翻车

先别加东西。让智能体做三五个你本来就要做的小任务，把出错的地方记下来：

```text
日期｜任务｜它做错了什么｜我怎么发现的｜打算加什么｜加完还犯吗
```

这张表决定后面每一步的内容。Mitchell Hashimoto 对 harness engineering 的[说法](https://mitchellh.com/writing/my-ai-adoption-journey)就是这个意思：发现智能体犯错，就花时间做个东西，让它别再犯。Birgitta Böckeler 也[建议](https://martinfowler.com/articles/harness-engineering.html)，同一个问题出现多次时，去改进事前引导和事后检查。

不知道怎么归类，可以对照[常见失败模式](/wiki/harness-engineering/25-agent-failure-modes)。

## 第一天：三步

### 1. 一条命令能跑能测

新同事照着说明都装不起来的项目，智能体一样装不起来。把检查串成一个脚本，下面是 Node 项目的写法，命令换成你自己的：

```bash
#!/usr/bin/env bash
# scripts/check.sh：人和智能体都用这一个入口
set -euo pipefail
npm run lint
npm run typecheck
npm test
```

**做到什么算完成：** 在一份干净的代码副本上，装好依赖后跑它，能得到明确的通过或失败。老项目测试全红的话，先圈出一个能变绿的目录，见[代码库怎么改](/wiki/harness-engineering/20-agent-friendly-codebase)。

### 2. 写一页项目说明

文件叫 `AGENTS.md` 或 `CLAUDE.md`。只写它从代码里看不出来、而且你刚记到表里的东西：用哪个命令、哪些目录别碰、什么算做完。OpenAI 的团队试过一个大而全的说明文件，效果不好，后来改成[大约 100 行的目录](https://openai.com/index/harness-engineering/)，细节放进别的文档。你的项目小得多，一页足够。

```markdown
# 项目说明
- 改完代码运行 `bash scripts/check.sh`，通过才算完成
- 依赖用 `npm ci` 安装，不要换成别的包管理器
- `migrations/` 里的旧文件不要改，新建迁移
- 测试失败时改代码，不要改测试来迁就结果
```

**做到什么算完成：** 开一个新会话让它做个小任务，它不用提醒就用对了命令。写法细节看[项目说明怎么写](/wiki/harness-engineering/06-agents-md-claude-md)。

### 3. 改完自动检查

说明是请求，模型可能忘。能用代码查的，就让代码每次都查：格式、类型、相关测试。快的放在改完立刻跑，慢的留到收工。Stripe 的做法是把反馈尽量[往前挪](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)，能在本地发现的问题别等 CI。

**做到什么算完成：** 你故意写一个类型错误，智能体在交活之前自己看到并改掉。配置方法看[测试和反馈回路](/wiki/harness-engineering/18-feedback-loops-tests)。

## 第一周：两步

### 4. 收工前验收

智能体说“做完了”，让脚本说了算。Claude Code 里可以用 `Stop` 钩子跑检查脚本，截至 2026 年 12 月的官方文档写明，脚本以退出码 2 结束时会[把它打回去继续干](https://code.claude.com/docs/en/best-practices)。上面那个脚本失败时退出码不一定是 2，所以钩子里要包一层，把失败转成 2。具体配置看[钩子怎么用](/wiki/harness-engineering/17-agent-hooks)。

打回要有上限。连着几次过不了，就停下来叫人。Stripe 在无人值守的流程里只给[一到两轮 CI](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)，之后交回给人。

**做到什么算完成：** 测试不过时它结束不了；超过次数会停下并说明卡在哪。

### 5. 划好权限和沙箱

先列三类：随便做、要问我、绝对不行。读代码和跑测试可以放行；装依赖、推送、删数据要问；读密钥直接拒绝。

有个容易踩的坑：只在说明里写“别读 `.env`”不够。Claude Code 文档建议这类规则写成[拒绝规则](https://code.claude.com/docs/en/best-practices)；要在操作系统层面限制文件和网络，还得开沙箱。三档配置看[沙箱和权限](/wiki/harness-engineering/15-sandbox-permissions)。

**做到什么算完成：** 你让它读一个放了假内容的密钥文件，被拦住；换个命令绕一下，也拿不到。

## 第一个月：评测题和做减法

### 6. 攒一批评测题

把失败表里的条目改成可重跑的任务：同样的起始代码、同样的要求、能自动判对错。以后改说明、换模型、加钩子，先跑一遍再决定留不留。做法在[怎么评测 harness](/wiki/harness-engineering/21-harness-evals)。

**做到什么算完成：** 你能用数字回答“这周的改动让它变好了吗”，并且说得出哪几题还过不了。

### 记得删

机制会过期。Anthropic 在[长任务实验](https://www.anthropic.com/engineering/harness-design-long-running-apps)里发现，harness 的每个部件都押了一个“模型自己做不到”的假设，模型升级后假设可能不成立。他们的办法是一次拿掉一个部件，看结果有什么变化。

你照做就行：换模型时，或者每隔一两个月，停掉一条规则或一个钩子，跑评测题。没变差就删。权限和安全规则别拿这招试，它们防的是偶发的大事故，几十道题测不出来。

## 一页清单

```text
动手前
[ ] 记下至少 3 次真实的失败
第一天
[ ] 一条命令能跑全部检查
[ ] 一页项目说明，每条都对应一个踩过的坑
[ ] 改完自动跑格式、类型、相关测试
第一周
[ ] 收工前验收，打回有次数上限
[ ] 放行、询问、拒绝三类动作写进配置
[ ] 密钥读不到，危险操作要人点头
第一个月
[ ] 失败样本变成可重跑的评测题
[ ] 删掉一条没用的机制
```

## 团队项目怎么推

先在自己这里试一周，拿着失败表和改前改后的例子去说服同事，比发一份长规范管用。脚本和配置进仓库，和代码一样走审查；每条规则旁边留一句来由，半年后有人想删，知道该不该删。

钩子会执行命令，别人提交的钩子改动要认真看，来路不明的仓库先读配置再启动智能体。

## 什么时候别搭这么多

一次性脚本、周末小玩具、你全程盯着屏幕的改动，做到第 1 步就可以。常见误区是第一天就装一堆插件和子智能体，结果出了问题分不清是谁干的。一次加一样，才知道哪样有用。

## 今天就能做的一件事

打开你的项目，写出 `scripts/check.sh`，亲手跑一次。跑不通的那一行，就是智能体本来会卡住的地方。

想把清单做到哪一步记下来，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F36-harness-checklist)，保存学习进度，继续学免费的 AI 工程师内容。想看 harness 在整条技能路线里排第几，打开 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Mitchell Hashimoto：My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)：从个人视角看怎么把失败变成机制
- [OpenAI：Harness engineering](https://openai.com/index/harness-engineering/)：大团队怎么组织说明和强制规则
- [Martin Fowler 网站：编码智能体用户的 harness](https://martinfowler.com/articles/harness-engineering.html)：事前引导和事后检查的分类
- [Claude Code 最佳实践](https://code.claude.com/docs/en/best-practices)：钩子、权限、沙箱的入口
- [Stripe：Minions 第二篇](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)：快反馈和重试上限
- [Anthropic：长任务应用的 harness 设计](https://www.anthropic.com/engineering/harness-design-long-running-apps)：怎么给 harness 做减法

---
title: "代码库怎么改，智能体才好干活？"
wiki: "harness-engineering"
order: 20
description: "一条命令能装能跑能测、文档进仓库、边界交给工具检查、报错可读、任务环境隔离。附 12 条代码库体检清单，以及老项目从一个目录改起的做法。"
---

同一个智能体，在新开的小项目里又快又准，一进公司那个五年老仓库就开始胡来：装依赖装了半天，改错了目录，还照着一段早该删掉的旧写法抄了一遍。换模型试试，差不多。

问题多半在仓库。智能体只能靠它查得到、跑得通的东西干活。你脑子里的“这个别碰”“那个要先启动”，它一概不知道。改代码库的方向很朴素：把靠猜的事，变成仓库里写着、工具会查的事。

Thoughtworks 的 Birgitta Böckeler 把这叫[可驾驭性](https://martinfowler.com/articles/harness-engineering.html)，意思是一个代码库有多容易被套上引导和检查。强类型语言天然带类型检查，模块边界清楚才写得出架构规则。这些底子没有，相应的检查就无从搭起。

<!-- fig:20-repo -->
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
</style><svg viewBox="0 0 360 330" role="img" aria-label="同一个仓库的两种状态：左边让智能体靠猜，右边让它自己查得到、跑得通"><text x="92" y="24" font-size="15" text-anchor="middle" class="b">靠猜</text><text x="268" y="24" font-size="15" text-anchor="middle" class="b">查得到</text><rect x="8" y="38" width="164" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="90" y="65.04" font-size="14" text-anchor="middle" class="b">启动靠口口相传</text><path d="M172 60L182 60" class="ln"/><path d="M188 60L180.0 65.0L180.0 55.0Z" class="hd"/><rect x="188" y="38" width="164" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="270" y="65.04" font-size="14" text-anchor="middle" class="b">一条命令启动</text><rect x="8" y="96" width="164" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="90" y="123.04" font-size="14" text-anchor="middle" class="b">约定在聊天记录里</text><path d="M172 118L182 118" class="ln"/><path d="M188 118L180.0 123.0L180.0 113.0Z" class="hd"/><rect x="188" y="96" width="164" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="270" y="123.04" font-size="14" text-anchor="middle" class="b">约定在仓库文档里</text><rect x="8" y="154" width="164" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="90" y="181.04" font-size="14" text-anchor="middle" class="b">谁都能引用谁</text><path d="M172 176L182 176" class="ln"/><path d="M188 176L180.0 181.0L180.0 171.0Z" class="hd"/><rect x="188" y="154" width="164" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="270" y="181.04" font-size="14" text-anchor="middle" class="b">边界由工具检查</text><rect x="8" y="212" width="164" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="90" y="239.04" font-size="14" text-anchor="middle" class="b">报错只有一行</text><path d="M172 234L182 234" class="ln"/><path d="M188 234L180.0 239.0L180.0 229.0Z" class="hd"/><rect x="188" y="212" width="164" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="270" y="239.04" font-size="14" text-anchor="middle" class="b">报错写着怎么修</text><rect x="8" y="270" width="164" height="44" rx="12" class="coral" stroke-width="1.6"/><text x="90" y="297.04" font-size="14" text-anchor="middle" class="b">三种写法并存</text><path d="M172 292L182 292" class="ln"/><path d="M188 292L180.0 297.0L180.0 287.0Z" class="hd"/><rect x="188" y="270" width="164" height="44" rx="12" class="mint" stroke-width="1.6"/><text x="270" y="297.04" font-size="14" text-anchor="middle" class="b">只留一种写法</text></svg><figcaption>右边每一条对新同事也有用。让智能体好干活，基本等于让新人好上手。</figcaption></figure>

图里左右两列是同一个仓库的两种状态。左边的启动步骤靠口口相传、约定躺在聊天记录里、报错只有一行；右边对应改成一条命令、写进文档、报错写着怎么修。右边每一条对新同事也有用。

## 一条命令能装、能跑、能测

智能体进仓库第一件事是摸清怎么跑。如果答案散在三份过期文档和某位同事的终端历史里，它会把大量时间和 token 花在试错上。

在根目录给几个固定入口，名字越普通越好：

```makefile
setup:
	pnpm install --frozen-lockfile
	cp -n .env.example .env || true

dev:
	pnpm dev

check:
	pnpm tsc --noEmit
	pnpm eslint .

test:
	pnpm vitest run
```

命令换成你自己的。注意 Makefile 的命令行要用 Tab 缩进。验收办法很简单：找一台干净的机器或全新的克隆，只跑这几条，看能不能起来。卡在哪一步，那一步就是缺口。

## 知识放进仓库

对智能体来说，运行时读不到的东西等于不存在。OpenAI 在[实践文章](https://openai.com/index/harness-engineering/)里点名了聊天工具、在线文档和人脑里的知识：它们都进不了系统。

也别走到另一头，塞一个巨大的说明文件。他们试过，失败了，后来让 `AGENTS.md` 只当目录，大约一百行，细节放进 `docs/`，再用 lint 和 CI 检查链接和结构有没有过期。具体怎么写见 [AGENTS.md 和 CLAUDE.md](/wiki/harness-engineering/06-agents-md-claude-md)。

Stripe 的仓库太大，全局规则写多了会先把上下文占满，所以他们的[规则文件](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)几乎都按子目录或文件类型生效，智能体走到哪读到哪。

值得写的是代码里看不出来的东西：哪个目录看着没人用其实还在跑，哪种旧写法别再抄，集成测试需要哪个环境变量。读代码就能知道的，不用写。

顺带一提，代码要搜得到。一篇分析了 11 个编码智能体系统的[论文](https://arxiv.org/html/2609.00006)发现，它们找代码都没用向量检索，常见的是关键词搜索加按需读文件。所以同一个概念用同一个名字，文件名能看出内容，对它帮助很直接。

## 边界交给工具守

“请不要让界面层直接访问数据库”写在文档里，是个愿望。写成 lint 规则或结构测试，才是边界。

OpenAI 那个项目把每个业务域分成固定的几层，只允许按一个方向依赖，用自定义 lint 和结构测试强制执行。报错里还写上怎么改，智能体踩线时当场就能读到修法。他们的原则是管住边界，边界之内怎么写随它。

报错可读这件事，测试和脚本也一样。`Error: failed` 对谁都没用；“缺少 DATABASE_URL，参考 .env.example”才能让它自己接着走。更多写法在[测试和反馈回路](/wiki/harness-engineering/18-feedback-loops-tests)。

## 每个任务一个独立环境

两个任务改同一个工作目录，互相踩文件，报错都分不清是谁的。最低配是每个任务一个 git worktree。注意它是一份新检出，`.env` 这类被忽略的文件不在里面，依赖也没装，所以上面那条 `make setup` 又派上用场了。

Stripe 走得更远：每个任务跑在标准化的云端开发机上，和生产、互联网隔离，10 秒内可以就绪。这套设施本来是给工程师建的，智能体直接受益。权限和隔离怎么设，见[沙箱和权限](/wiki/harness-engineering/15-sandbox-permissions)。

## 清掉坏样板

智能体很会模仿。仓库里有三种请求写法，它可能挑中最老的那种。OpenAI 发现 Codex 会复制仓库里已有的模式，包括不好的，时间一长就跑偏。起初他们每周五花一整天清理，跟不上；后来把几条硬原则写进仓库，让后台任务定期扫描偏差、提小的重构 PR。

你不用一上来就自动化。先选定一种推荐写法，在说明里指给它一个范例文件，旧写法用 lint 禁止新增。

改完怎么知道有没有用？挑两三个以前让它翻车的任务重做一遍，看它还问不问同样的问题、还走不走同样的弯路。想量得更准，用[任务集评测](/wiki/harness-engineering/21-harness-evals)前后对比。

## 体检清单 12 条

拿去逐条打勾：

```text
[ ] 1  全新克隆后，一条命令装好依赖
[ ] 2  一条命令启动，启动成功有明确提示
[ ] 3  一条命令跑测试，能只跑单个文件
[ ] 4  类型检查和 lint 有统一入口
[ ] 5  需要的环境变量列在 .env.example
[ ] 6  本地开发不依赖生产数据和生产密钥
[ ] 7  根目录有简短的项目说明，指向详细文档
[ ] 8  重要决定写在仓库里，不只在聊天记录
[ ] 9  模块边界有工具检查
[ ] 10 常见报错写明下一步怎么做
[ ] 11 两个任务可以同时跑，互不干扰
[ ] 12 同类问题只有一种推荐写法，有范例文件
```

中了 1 到 4，智能体就能自己验证改动，这几条优先。整套接入顺序见[给现有项目搭 Harness](/wiki/harness-engineering/36-harness-checklist)。

## 老项目从一个目录开始

老项目的尴尬在于：最需要护栏的地方，往往最难装。全仓重构不现实，挑一个改动频繁、边界还算清楚的目录就好。

1. 给这个目录写一页说明：干什么、怎么测、哪些别动
2. 补几个覆盖主流程的测试
3. 只对这个目录开严格检查
4. 让智能体做三个小任务，记下它在哪卡住
5. 按卡点补，再扩到下一个目录

OpenAI 那个项目的数字很抢眼：他们自报五个月约一百万行代码、约 1500 个合并的 PR，起步时 3 个工程师，后来 7 个，代码全部由 Codex 写。但这是从空仓库开始、从第一天就按智能体来设计的内部产品，作者自己也说，这种端到端的自主程度很依赖那个仓库的结构和工具，别指望不做同样投入就能复现。

## 什么时候别折腾

马上要下线的系统、一次性原型，别为它做这些改造。已经跑得顺的小仓库也一样，有 `README.md`、有测试，就够了。

两个常见误区。一个是只写文档不装检查，文档会过期，过期的说明会让智能体很自信地走错。另一个是为了迎合智能体搞一次大重构，风险全压在一个大改动上，收益却说不清。跟着手头的任务顺路改，稳得多。

## 今天就能做的一件事

把仓库重新克隆到一个临时目录，只给智能体一句“装好依赖并跑通测试”。它每问你一次、每猜错一次，都记一行。那张单子就是你的改造待办，而且大概率新同事也撞过同样的墙。

想系统补一补这块，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F20-agent-friendly-codebase)后能把阅读进度存下来，免费的 AI 工程师内容也可以一直往下学。路线图在 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Harness engineering: leveraging Codex](https://openai.com/index/harness-engineering/)：仓库当记录系统、边界强制和定期清理。
- [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)：可驾驭性，新老项目的差别。
- [Minions, Part 2](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)：标准开发机和按目录生效的规则。
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)：说明文件写什么、worktree 的注意点。
- [Harness Engineering: A Source-Code Study of Eleven Systems](https://arxiv.org/html/2609.00006)：编码智能体实际怎么找代码。

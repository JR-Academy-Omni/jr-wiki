---
title: "怎么让智能体自己发现错误？测试和反馈回路"
wiki: "harness-engineering"
order: 18
description: "把格式、类型、单元测试、端到端和人工审查按快慢排好，让智能体改完就知道对不对。附检查脚本、lint 报错写法对比、CI 重试上限和防止测试被改坏的做法。"
---

你让智能体改一个功能，它回你“已经完成”。你一跑，编译都没过。你把报错贴回去，它改，你再跑，又是别的错。来回几轮之后，你发现自己成了它的测试员：它写代码，你负责按回车。

解法是把“按回车”这件事交给它。给它能自己运行、结果明确的检查，让它改完就跑、跑挂就改，过了再来找你。这套回路是 harness（模型外面那一整层）里很划算的一块，Mitchell Hashimoto 在讲[自己怎么用 AI](https://mitchellh.com/writing/my-ai-adoption-journey) 时也把它归为重点：给智能体又快又靠谱的工具，让它自动知道自己哪里错了。

## 前馈和反馈，缺一边会怎样

Birgitta Böckeler 在[这篇文章](https://martinfowler.com/articles/harness-engineering.html)里把控制手段分成两类。前馈是动手前的引导，比如项目说明、技能文件。反馈是动手后的感应器，比如测试和 lint（代码风格与错误检查）。

只有前馈，规矩写了一堆，你永远不知道它有没有照做。只有反馈，它会反复犯同一个错，每次靠报错兜回来。两样要一起上。

她还分了另一个维度：

| 类型 | 例子 | 特点 |
|---|---|---|
| 确定性检查 | 测试、类型检查、lint | 快，结果稳 |
| 模型判断 | AI 代码审查、打分 | 慢、贵、会波动 |

能用程序判断对错的，就别请模型来判断。“这个函数返回值对不对”交给测试，“这个抽象是不是过度设计”才需要模型或人。模型评审那一档单独写在[自查和评审智能体](/wiki/harness-engineering/19-self-verification-evaluator)里。

## 按快慢排队，快的先跑

检查越慢，跑的次数越少；错误发现得越晚，修起来越费劲。所以按快慢排五级：

<!-- fig:18-feedback -->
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
</style><svg viewBox="0 0 360 300" role="img" aria-label="反馈按快慢排成五级，越快的越靠前、跑得越勤，越慢的越靠后"><text x="20" y="26" font-size="14" text-anchor="start" class="b">格式和类型</text><text x="340" y="26" font-size="13" text-anchor="end" class="s">每次改完就跑</text><rect x="20" y="34" width="320.0" height="14" rx="4" class="f-line"/><rect x="20" y="34" width="90.0" height="14" rx="4" class="f-mint"/><text x="20" y="78" font-size="14" text-anchor="start" class="b">相关的单元测试</text><text x="340" y="78" font-size="13" text-anchor="end" class="s">每做完一小步</text><rect x="20" y="86" width="320.0" height="14" rx="4" class="f-line"/><rect x="20" y="86" width="140.0" height="14" rx="4" class="f-mint"/><text x="20" y="130" font-size="14" text-anchor="start" class="b">全部测试</text><text x="340" y="130" font-size="13" text-anchor="end" class="s">收工前</text><rect x="20" y="138" width="320.0" height="14" rx="4" class="f-line"/><rect x="20" y="138" width="190.0" height="14" rx="4" class="f-sky"/><text x="20" y="182" font-size="14" text-anchor="start" class="b">打开页面走一遍</text><text x="340" y="182" font-size="13" text-anchor="end" class="s">功能做完时</text><rect x="20" y="190" width="320.0" height="14" rx="4" class="f-line"/><rect x="20" y="190" width="240.0" height="14" rx="4" class="f-sun"/><text x="20" y="234" font-size="14" text-anchor="start" class="b">人来看</text><text x="340" y="234" font-size="13" text-anchor="end" class="s">合并之前</text><rect x="20" y="242" width="320.0" height="14" rx="4" class="f-line"/><rect x="20" y="242" width="300.0" height="14" rx="4" class="f-coral"/><text x="180" y="286" font-size="13.5" text-anchor="middle" class="s">条越长，等得越久，花得越多</text></svg><figcaption>能在第一级发现的错，别留到第五级。条的长短只表示相对快慢。</figcaption></figure>

图里从上到下，条越长代表等得越久：格式和类型每次改完就跑，相关单元测试做完一小步跑，全部测试收工前跑，打开页面走一遍放在功能做完时，人在合并前看。能在第一级抓到的错，别让它溜到第五级。

Stripe 把这个思路叫反馈左移。按他们的[介绍](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)，无人值守的编码智能体 Minions 在推代码时，会先在本地按经验规则挑一部分 lint 来跑，不到五秒。测试总量超过三百万个，本地跑不完，所以留给 CI 按需挑着跑。

能照抄的是一个统一入口。智能体不用猜该敲哪几条命令，一条搞定。存成 `scripts/check.sh`，命令换成你项目自己的：

```bash
#!/usr/bin/env bash
set -euo pipefail

case "${1:-fast}" in
  fast)
    pnpm prettier --check .
    pnpm tsc --noEmit
    ;;
  full)
    "$0" fast
    pnpm eslint .
    pnpm vitest run
    ;;
  *)
    echo "usage: $0 fast|full" >&2
    exit 2
    ;;
esac
```

然后在项目说明里写两句：每改完一处跑 `scripts/check.sh fast`，交付前跑 `scripts/check.sh full`，回复里附上命令输出。最后这半句很值钱。“测试都过了”五个字说明不了什么，输出才算证据，[Claude Code 的最佳实践](https://code.claude.com/docs/en/best-practices)也是这么建议的。项目说明怎么写见 [AGENTS.md 和 CLAUDE.md](/wiki/harness-engineering/06-agents-md-claude-md)。

## 报错要写成修法

普通的报错是写给熟悉项目的人看的。智能体看到一句“不允许引用该模块”，多半会找个歪路绕过去：换个相对路径，或者干脆加一行忽略注释。

| 写法 | 报错内容 |
|---|---|
| 差 | 禁止引用 db 模块 |
| 好 | 组件不能直接读数据库。改为调用 src/services/ 里的函数，没有就新建一个 |

好的报错回答三件事：哪里不对，为什么，下一步改成什么样。拿 ESLint 自带的 `no-restricted-imports` 规则来说，提示语可以直接写进配置：

```js
// eslint.config.js
export default [
  {
    files: ["src/components/**/*.js"],
    rules: {
      "no-restricted-imports": ["error", {
        patterns: [{
          group: ["**/db/**"],
          message: "组件不能直接读数据库。"
            + "改为调用 src/services/ 里的函数，没有就新建。",
        }],
      }],
    },
  },
];
```

OpenAI 在[他们的实践](https://openai.com/index/harness-engineering/)里就是这么做的：自定义 lint 的报错里写上修复指引，这段话会跟着报错进到智能体的上下文。你只写一次，它每次踩线都能看到，比在项目说明开头喊十遍管用。

## 让它看得见跑起来的应用

单元测试全绿，页面照样可能是白的。智能体只读代码的话，看不到按钮被挡住、接口返回 500、控制台一片红。

所以要给它眼睛：能启动应用、能截图、能读日志。OpenAI 那个团队让每个 git worktree（同一仓库的另一份独立工作目录）都能单独启动一个应用实例，接上浏览器调试协议，让 Codex 自己复现问题、验证修复。

小项目不用做到这个程度。三样就够起步：

- 一条启动命令，启动完有明确的就绪提示
- 一个浏览器自动化脚本，走一遍主要流程并截图
- 日志写到固定文件，让它能搜

代码库本身怎么改得更好查、好跑，见[代码库怎么改智能体才好干活](/wiki/harness-engineering/20-agent-friendly-codebase)。

## 重试要有上限

反馈回路会转，就可能空转。智能体改一次、挂一次、再改一次，token 哗哗流，问题原地不动。

Stripe 的做法是 CI 最多两轮：第一次推送后跑 CI，有自动修复的直接套用，剩下的失败交给智能体修一次；第二次推送跑完，就交回给人。他们的理由是模型在完整 CI 上反复跑，收益递减。

你可以定一条同样朴素的规矩：同一个检查连续挂两三次，停下来，写清试过什么、卡在哪，等人看。

想强制它过检查才能结束，可以挂收工钩子。截至 2026 年 12 月的 Claude Code 文档给的写法是在 `.claude/settings.json` 里配 `Stop` 钩子：

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "pnpm tsc --noEmit 1>&2 || exit 2"
          }
        ]
      }
    ]
  }
}
```

退出码 2 会拦住收工，错误输出回到模型那里。文档也说明了兜底：连续拦 8 次、中间没有任何工具调用时，会放行结束。更多时机见[钩子怎么用](/wiki/harness-engineering/17-agent-hooks)。

## 测试也会被改坏

让测试通过有两条路：把代码改对，或者把测试改松。删断言、加 `skip`、把期望值改成当前的错误输出，都能换来一片绿。

几道简单的防线：

- 验收测试单独放一个目录，禁止智能体编辑
- CI 里检查这个目录相对主分支有没有改动
- 审查时先看测试的 diff，再看代码的 diff

Claude Code 里可以用拒绝规则锁住目录：

```json
{
  "permissions": {
    "deny": ["Edit(./tests/acceptance/**)"]
  }
}
```

权限规则匹配的是工具调用，智能体自己写个脚本去改文件就可能绕开，所以 CI 那一道别省。

还有个更隐蔽的问题：测试也是它写的。Böckeler 直说，只靠 AI 生成的测试来证明功能正确，目前还不够好。关键行为的预期结果，最好由你来定。

## 什么时候不用搭这么全

一次性脚本、只跑一回的数据清洗，看一眼输出比写测试快。探索阶段需求天天变，锁得太死反而碍事，保住格式和类型检查就行。

常见的坑有三个。检查太慢，每改一行等十分钟，智能体和你都会想跳过。测试时好时坏，它会去“修”一个根本不存在的问题。还有输出太吵，几千行日志里只有一行有用，让脚本只打印失败部分。

## 今天就能做的一件事

翻出最近一次你帮智能体发现的错，问一句：有没有一条命令能替我发现它？有，就写进 `scripts/check.sh`；没有，就写一个最小的测试。下次同类错误再出现，对照[常见失败模式](/wiki/harness-engineering/25-agent-failure-modes)看看还缺哪道检查。

想边学边练的话，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F18-feedback-loops-tests)一个账号，学过哪里会帮你记着，免费的 AI 工程师学习内容也能接着看。整体顺序可以对照 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)：前馈、反馈和两类检查的分法。
- [Harness engineering: leveraging Codex](https://openai.com/index/harness-engineering/)：报错里写修法、让应用可被观察。
- [Minions, Part 1](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)：本地检查和 CI 轮数上限。
- [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)：每犯一次错补一道机制。
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)：检查脚本、收工钩子和证据要求。

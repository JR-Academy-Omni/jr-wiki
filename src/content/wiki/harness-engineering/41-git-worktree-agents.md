---
title: "多个智能体同时改代码：git worktree 并行开发怎么做"
wiki: "harness-engineering"
order: 41
description: "用 git worktree 给每个智能体一份独立工作目录：加、列、删的命令和实跑输出，各工具自带支持，端口数据库和 .env 冲突，任务怎么切、怎么合并。"
---

开两个终端，让两个智能体在同一个文件夹里干活，很快就乱套：一个刚改完，另一个跑测试时读到了半成品；一个切了分支，另一个脚下的文件全换了。像两个厨师抢一块砧板。

解决办法是给每人一块砧板。git worktree 能从同一个仓库里再开出几个工作目录，每个目录有自己的文件和分支，提交历史是共用的。智能体各干各的，干完你再一个个收。

## git worktree 到底隔开了什么？

<!-- fig:41-worktree -->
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
</style><svg viewBox="0 0 360 330" role="img" aria-label="一个主仓库分出三个工作目录，各有分支和智能体，最后逐个合并并测试"><rect x="60" y="8" width="240" height="52" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="29.79" font-size="14" text-anchor="middle" class="b">主仓库</text><text x="180" y="48.29" font-size="13.5" text-anchor="middle" class="s">提交历史只有一份</text><path d="M100 60L66.5895 88.1352" class="ln"/><path d="M62 92L64.9 83.0L71.3 90.7Z" class="hd"/><rect x="8" y="92" width="108" height="86" rx="12" class="sky" stroke-width="1.6"/><text x="62" y="121.72" font-size="14.5" text-anchor="middle" class="b">目录一</text><text x="62" y="140.22" font-size="13.5" text-anchor="middle" class="s">分支：修价格</text><text x="62" y="158.72" font-size="13.5" text-anchor="middle" class="s">一个智能体</text><path d="M62 178L62 202" class="ln"/><path d="M62 208L57.0 200.0L67.0 200.0Z" class="hd"/><path d="M180 60L180 86" class="ln"/><path d="M180 92L175.0 84.0L185.0 84.0Z" class="hd"/><rect x="126" y="92" width="108" height="86" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="121.72" font-size="14.5" text-anchor="middle" class="b">目录二</text><text x="180" y="140.22" font-size="13.5" text-anchor="middle" class="s">分支：修库存</text><text x="180" y="158.72" font-size="13.5" text-anchor="middle" class="s">一个智能体</text><path d="M180 178L180 202" class="ln"/><path d="M180 208L175.0 200.0L185.0 200.0Z" class="hd"/><path d="M260 60L293.411 88.1352" class="ln"/><path d="M298 92L288.7 90.7L295.1 83.0Z" class="hd"/><rect x="244" y="92" width="108" height="86" rx="12" class="coral" stroke-width="1.6"/><text x="298" y="121.72" font-size="14.5" text-anchor="middle" class="b">目录三</text><text x="298" y="140.22" font-size="13.5" text-anchor="middle" class="s">分支：补测试</text><text x="298" y="158.72" font-size="13.5" text-anchor="middle" class="s">一个智能体</text><path d="M298 178L298 202" class="ln"/><path d="M298 208L293.0 200.0L303.0 200.0Z" class="hd"/><rect x="8" y="208" width="344" height="50" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="228.79" font-size="14" text-anchor="middle" class="b">一个一个合并</text><text x="180" y="247.29" font-size="13.5" text-anchor="middle" class="s">合一个，跑一次测试</text><path d="M180 258L180 274" class="ln"/><path d="M180 280L175.0 272.0L185.0 272.0Z" class="hd"/><rect x="100" y="280" width="160" height="40" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="305.04" font-size="14" text-anchor="middle" class="b">主分支</text></svg><figcaption>隔开的只有文件。端口、数据库和外部账号还是共用的，要自己错开。</figcaption></figure>

看图：最上面是主仓库，历史只有一份；下面三个工作目录各挂一个分支、各住一个智能体；最后逐个合并回来，每合一个跑一次测试。

它和多克隆几份的区别在于不用同步远端，一个目录里的提交，别的目录马上看得到。

它只隔开文件。端口、数据库、机器上的缓存、外部服务账号，还是大家共用。

## 手工怎么加、列、删？

下面这套在一个临时空仓库里实际跑过，git 版本是 2.39.5。仓库叫 `shop`，里面只有 `price.py` 和 `stock.py`。输出里的临时路径换成了 `/tmp/demo`。

```bash
git worktree add ../shop-price -b fix-price
git worktree add ../shop-stock -b fix-stock
git worktree list
git -C ../shop-price switch fix-stock
```

```text
Preparing worktree (new branch 'fix-price')
HEAD is now at e201162 init
Preparing worktree (new branch 'fix-stock')
HEAD is now at e201162 init
/tmp/demo/shop        e201162 [main]
/tmp/demo/shop-price  e201162 [fix-price]
/tmp/demo/shop-stock  e201162 [fix-stock]
fatal: 'fix-stock' is already checked out at '/tmp/demo/shop-stock'
```

最后那行报错是故意试的：同一个分支不能同时在两个目录里检出。新版 git 的措辞可能是 already used by worktree，意思一样。

两边各改各的、各自提交之后，删目录时还有一道保险。我们在 `shop-stock` 里留了一个没提交的文件：

```bash
git worktree remove ../shop-stock
```

```text
fatal: '../shop-stock' contains modified or untracked files,
use --force to delete it
```

（这行报错为了手机好读折成了两行。）看到它先别急着加 `--force`，进去看看是什么。处理完文件，删目录，再用 `git branch -d` 删掉已经合并的分支。

## 各家工具自带什么支持？

截至 2026 年 12 月的官方文档，几家都不用你手敲上面的命令。

| 工具 | 怎么开 | 要知道的 |
|---|---|---|
| Claude Code | `claude --worktree` 加名字 | 建在 `.claude/worktrees/` |
| Codex 桌面端 | 新对话选 Worktree | 默认不挂分支 |
| Grok Build | Agents Window 里选 | 用 `.cursor/worktrees.json` 做初始化 |

[Claude Code](https://code.claude.com/docs/en/worktrees) 默认建一个叫 `worktree-<name>` 的分支，比如 `claude --worktree feature-auth` 对应 `worktree-feature-auth`。子智能体也能单独住一间，在它的定义文件里加 `isolation: worktree`，用法见[子智能体什么时候用](/wiki/harness-engineering/11-subagents)。记得把 `.claude/worktrees/` 写进 `.gitignore`。

它还会拦住隔离会话里直接改主目录文件的操作。拦截有边界：脚本里间接写过去的情况，它不一定看得出来。退出时如果目录里有改动或新提交，会问你留还是删；选删，分支和里面的活一起没。被忽略的文件不算“有改动”，想留的先拷出来。用 `-p` 跑的没有退出提示，目录要自己清。

[Codex](https://learn.chatgpt.com/docs/environments/git-worktrees) 把托管的 worktree 放在 `$CODEX_HOME/worktrees`，处于 detached HEAD（不属于任何分支）状态，要保留成果就点 Create branch here。它默认只留最近 15 个。

Cursor 这套文档现在挂在 [Grok Build 名下](https://docs.grok.com/build/agents-window/configuration/worktrees)。它的自动清理要特别留神：超过数量上限（默认每台机器 25 个）时删旧的，而且不看 git 状态，没提交、没推送的东西一样会没。你手工用 `git worktree add` 建的也可能被清。

## .env、依赖、端口撞了怎么办？

第一次并行，多半卡在这里：代码隔开了，环境没跟上。新目录是一次干净检出，被 git 忽略的文件不在里面。Claude Code 和 Codex 托管的 worktree 支持在仓库根目录放一个 `.worktreeinclude`，列出要复制过去的忽略文件：

```text
.env
.env.local
config/secrets.json
```

你自己用 `git worktree add` 建的目录，Codex 不会替你复制。

其余几样得自己安排：

- **依赖**：每个目录装一遍。Grok Build 文档不建议软链依赖目录，可能反过来弄坏主目录。
- **端口**：让启动脚本从环境变量读端口，每个目录给不同的值。
- **数据库**：共用一个库时，一边跑迁移，另一边的测试就可能挂。给每个目录单独的库名，或者只让一个任务动表结构。
- **授权记录**：在 Claude Code 的 worktree 里点“以后不再问”，规则通常会记到主仓库，其他目录也生效。批之前想清楚。

worktree 也不是沙箱，命令照样能写到目录外面。要防这个，看[沙箱和权限怎么设](/wiki/harness-engineering/15-sandbox-permissions)。

省事的办法是写一个初始化脚本，装依赖、复制环境文件、分配端口一次做完，每开一个目录跑一遍。Grok Build 的 `.cursor/worktrees.json` 做的就是这件事。脚本跑通后，再让智能体进场，免得它把时间花在猜环境上，甚至为了让测试过而去改配置。

## 任务怎么切才不撞车？

目录隔开了，冲突只是推迟到合并那天。派活前过一遍这张单子：

```text
[ ] 每个任务能说清自己改哪些目录或文件
[ ] 任意两个任务的文件清单没有重叠
[ ] 共用的接口、类型、表结构，先单独改完并合进主分支
[ ] 每个任务有自己的验收命令
[ ] 依赖别人结果的任务排到后面，不同时开
```

单子过完，给每个智能体的派活话术可以很短，但四件事要写全：

```text
目标：修掉价格为负数时的计算错误
只改：price.py 和它的测试
不要动：数据库结构、公共接口
做完：跑价格相关测试，提交到当前分支，说明改了什么
```

“不要动”那行最值钱。智能体很热心，顺手重构一下公共函数，另一条分支就遭殃了。跑得久的任务，还可以让它把进度写进一个文件，接手方法见[智能体换班怎么交接](/wiki/harness-engineering/13-agent-handoff)。

Anthropic 有位工程师记录过[用并行智能体写 C 编译器](https://www.anthropic.com/engineering/building-c-compiler)。那次用的是容器里各自克隆仓库，没用 worktree，但教训通用。有一堆互不相干的失败测试时，并行很顺；轮到编译 Linux 内核这一整件大事，16 个智能体撞上同一个错，各修各的，再互相覆盖。后来想办法把问题拆到不同文件上，才重新并行起来。

## 怎么合并回来？

一个一个合，合完就测。三个一起合，测试红了你得猜是谁的锅。实跑里的顺序是这样：

```bash
git merge --no-ff -m "merge fix-price" fix-price
python3 -B -c 'import price; assert price.price(-1) == 0'
git merge --no-ff -m "merge fix-stock" fix-stock
python3 -B -c 'import price, stock; assert stock.stock() == 2'
```

两次合并和检查都通过了。真实项目里把 `python3` 那行换成你的测试命令。先合改动小、被别人依赖的；后面的分支如果冲突，让它的智能体在自己目录里合入最新主分支、解决、重测，再交给你。没通过的分支留着，别硬塞。

合并前自己也看一眼差异。测试绿只能说明测到的部分没坏，两个分支各自加了一个功能相近的工具函数，git 不会报冲突，测试也不会红，得靠人发现。

## 什么时候别并行？

- 任务只有一件，硬拆成三份。
- 全都要改同一个核心文件。
- 项目起一套环境很费劲，三套跑不动。
- 你审不过来。三个分支写得快，读的人还是一个。

常见误区是把“开了几个”当效率。Claude Code 的[智能体团队文档](https://code.claude.com/docs/en/agent-teams)也提醒，协调开销会随人数上涨。合不进去的分支等于没做。

## 今天就能做的一件事

挑两个改不同目录的小任务，开两个 worktree 各做一个，按顺序合并。过程中缺什么环境文件、撞什么端口，记下来写进[项目说明](/wiki/harness-engineering/06-agents-md-claude-md)，下次智能体自己就知道了。

愿意接着学的话，[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F41-git-worktree-agents)一个账号，能记住你看到哪了，免费的 AI 工程师课程内容也能继续往下啃。整体顺序可以对照 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Claude Code worktrees](https://code.claude.com/docs/en/worktrees)：内置参数、清理规则和手工命令。
- [Codex worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees)：托管目录、交接和分支限制。
- [Grok Build worktrees](https://docs.grok.com/build/agents-window/configuration/worktrees)：初始化脚本和清理设置。
- [Building a C compiler](https://www.anthropic.com/engineering/building-c-compiler)：并行智能体怎么分活、在哪里卡住。
- [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams)：多会话协作和避免文件冲突。

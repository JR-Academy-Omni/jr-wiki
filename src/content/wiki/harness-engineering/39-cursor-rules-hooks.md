---
title: "Cursor 规则和钩子怎么配？.cursor/rules 四种写法"
wiki: "harness-engineering"
order: 39
description: ".cursor/rules 里的规则什么时候进上下文：一直带上、按文件、看描述、点名才用四种写法，加上 AGENTS.md 的取舍和 hooks.json 钩子配置。"
---

你在 `.cursor/rules` 里认认真真写了一页规范，智能体照样我行我素。先别怀疑人生，多半是两件事之一：文件后缀不对，或者开头那三个字段让它根本没进上下文。

规则怎么写，取决于你想让它什么时候出现。四种写法各管一种时机；必须强制执行的事，另外交给钩子。这两样都是 harness（模型外面那一整层）里你能亲手改的部分。

先说名字，免得你点开文档以为走错门。截至 2026 年 12 月，官方文档页挂在 docs.grok.com 下，里面把产品写作 Grok Build，Cursor 官方博客页面顶部也写着“Cursor is now Grok Build”。目录名仍然是 `.cursor`。下面讲的是文档里的 Agents Window（智能体窗口）。同一产品的终端界面读规则和钩子的方式不一样，别混着抄。下面的配置我们没有实际运行过。

## 为什么要分这么多种写法？

规则被用上时，内容会放到模型上下文的开头。全都常驻的话，改一行样式它也得背着数据库迁移的规矩，位置白白被占掉，真正相关的那条反而不显眼。分四种写法，就是让每条规矩在该出现的时候出现。

模型本身不记得上一次对话，所以你纠正过的话，不写下来就等于没说过。规则文件是让这些话能跟着仓库走、能进版本管理、能让同事一起改的地方。

## 文件放哪里，为什么 .md 不生效？

项目规则放在 `.cursor/rules/`，扩展名必须是 `.mdc`，可以分子目录。往里面丢一个普通的 `.md`，智能体窗口会忽略它，因为没有那段决定何时加载的开头信息（frontmatter）。终端界面却会读 `.md`，所以同一个仓库两边表现可能不同。

官方博客有一处写的是在这个目录建 markdown 文件，和文档的后缀要求对不上。以文档为准，用 `.mdc`。

每个文件开头可以写三个字段：`description`、`globs`、`alwaysApply`。它们的组合决定规则属于哪一类。

<!-- fig:39-rules -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-rules" id="hxf-rules-1" checked><label for="hxf-rules-1">一直带上</label><input type="radio" name="hxf-rules" id="hxf-rules-2"><label for="hxf-rules-2">按文件</label><input type="radio" name="hxf-rules" id="hxf-rules-3"><label for="hxf-rules-3">看描述</label><input type="radio" name="hxf-rules" id="hxf-rules-4"><label for="hxf-rules-4">点名才用</label><div class="hxf-p"><svg viewBox="0 0 360 232" role="img" aria-label="一直带上的规则：每次会话都进上下文"><rect x="14" y="8" width="332" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="31.79" font-size="14" text-anchor="middle" class="b">开头这样写</text><text x="180" y="50.29" font-size="13.5" text-anchor="middle" class="s">alwaysApply: true</text><path d="M180 64L180 80" class="ln"/><path d="M180 86L175.0 78.0L185.0 78.0Z" class="hd"/><rect x="14" y="86" width="332" height="56" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="109.79" font-size="14" text-anchor="middle" class="b">什么时候进上下文</text><text x="180" y="128.29" font-size="13.5" text-anchor="middle" class="s">每次会话都带</text><path d="M180 142L180 158" class="ln"/><path d="M180 164L175.0 156.0L185.0 156.0Z" class="hd"/><rect x="14" y="164" width="332" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="187.79" font-size="14" text-anchor="middle" class="b">适合放</text><text x="180" y="206.29" font-size="13.5" text-anchor="middle" class="s">常用命令、全局禁区</text></svg><p class="n">最省心，也最占地方。只留几行。</p></div><div class="hxf-p"><svg viewBox="0 0 360 232" role="img" aria-label="按文件匹配的规则：匹配的文件出现时进上下文"><rect x="14" y="8" width="332" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="31.79" font-size="14" text-anchor="middle" class="b">开头这样写</text><text x="180" y="50.29" font-size="13.5" text-anchor="middle" class="s">globs: src/api/**/*.ts</text><path d="M180 64L180 80" class="ln"/><path d="M180 86L175.0 78.0L185.0 78.0Z" class="hd"/><rect x="14" y="86" width="332" height="56" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="109.79" font-size="14" text-anchor="middle" class="b">什么时候进上下文</text><text x="180" y="128.29" font-size="13.5" text-anchor="middle" class="s">碰到匹配的文件时</text><path d="M180 142L180 158" class="ln"/><path d="M180 164L175.0 156.0L185.0 156.0Z" class="hd"/><rect x="14" y="164" width="332" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="187.79" font-size="14" text-anchor="middle" class="b">适合放</text><text x="180" y="206.29" font-size="13.5" text-anchor="middle" class="s">某个目录、某类文件的写法</text></svg><p class="n">改样式时，它就不用背着数据库的规矩。</p></div><div class="hxf-p"><svg viewBox="0 0 360 232" role="img" aria-label="看描述的规则：智能体判断相关时进上下文"><rect x="14" y="8" width="332" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="31.79" font-size="14" text-anchor="middle" class="b">开头这样写</text><text x="180" y="50.29" font-size="13.5" text-anchor="middle" class="s">description: 这条规则讲什么</text><path d="M180 64L180 80" class="ln"/><path d="M180 86L175.0 78.0L185.0 78.0Z" class="hd"/><rect x="14" y="86" width="332" height="56" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="109.79" font-size="14" text-anchor="middle" class="b">什么时候进上下文</text><text x="180" y="128.29" font-size="13.5" text-anchor="middle" class="s">智能体觉得相关时</text><path d="M180 142L180 158" class="ln"/><path d="M180 164L175.0 156.0L185.0 156.0Z" class="hd"/><rect x="14" y="164" width="332" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="187.79" font-size="14" text-anchor="middle" class="b">适合放</text><text x="180" y="206.29" font-size="13.5" text-anchor="middle" class="s">领域知识、偶尔才做的流程</text></svg><p class="n">描述含糊，它就想不起来用。</p></div><div class="hxf-p"><svg viewBox="0 0 360 232" role="img" aria-label="点名才用的规则：在对话里提到时进上下文"><rect x="14" y="8" width="332" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="31.79" font-size="14" text-anchor="middle" class="b">开头这样写</text><text x="180" y="50.29" font-size="13.5" text-anchor="middle" class="s">description 和 globs 都不填</text><path d="M180 64L180 80" class="ln"/><path d="M180 86L175.0 78.0L185.0 78.0Z" class="hd"/><rect x="14" y="86" width="332" height="56" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="109.79" font-size="14" text-anchor="middle" class="b">什么时候进上下文</text><text x="180" y="128.29" font-size="13.5" text-anchor="middle" class="s">你在对话里 @ 它时</text><path d="M180 142L180 158" class="ln"/><path d="M180 164L175.0 156.0L185.0 156.0Z" class="hd"/><rect x="14" y="164" width="332" height="56" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="187.79" font-size="14" text-anchor="middle" class="b">适合放</text><text x="180" y="206.29" font-size="13.5" text-anchor="middle" class="s">发版核对这类清单</text></svg><p class="n">你不叫它，它就不出现。</p></div></div><figcaption>点按钮看四种写法。规则没生效，先查它属于哪一种。</figcaption></figure>

图上四个按钮，点哪个就看哪种规则什么时候进上下文。下面逐个说。

| 写法 | 怎么填 | 何时进上下文 |
|---|---|---|
| 一直带上 | `alwaysApply: true` | 每次会话 |
| 按文件 | 填 `globs` | 匹配文件在场 |
| 看描述 | 填 `description` | 它判断相关时 |
| 点名才用 | 另两项不填 | 你 @ 它时 |

后三种的 `alwaysApply` 是 `false`。“点名才用”就是描述和 `globs` 都留空。

## 一直带上：放每个任务都要守的

```markdown
---
alwaysApply: true
---
- Use pnpm, never npm or yarn
- Run pnpm tsc --noEmit after changing TypeScript files
- Never edit files under dist/
```

设成 `true` 之后，`globs` 和 `description` 会被忽略。它每次都占地方，所以只放常用命令和全局禁区，几行就好。

## 按文件：碰到这类文件才提醒

```markdown
---
globs: src/api/**/*.ts
alwaysApply: false
---
- Validate request input at the handler boundary
- Return errors with a code and a message field
```

适合放某个目录、某种文件的写法约定。多个模式用逗号隔开。`*.ts` 只匹配根目录的文件，想匹配任意层级要写 `**/*.ts`。

## 看描述：让它自己判断要不要读

```markdown
---
description: How to write and roll back database migrations
alwaysApply: false
---
- Every migration needs both up and down steps
- Read @migration-template.sql before writing one
```

适合放领域知识和偶尔才做的流程。描述就是它做判断的依据，写清楚“什么事”，别写“重要规范”这种空话。

正文里的 `@migration-template.sql` 是给它指路，文件内容不会自动塞进来，它需要时自己去读。非得常驻上下文的话，直接写在规则正文里。

## 点名才用：只在你喊它时出现

```markdown
---
alwaysApply: false
---
- Check the changelog entry
- List every file you did not verify
```

存成 `release-check.mdc`，对话里输入 `@release-check` 调用。适合发版核对这类你明确知道何时要用的清单。

## AGENTS.md、用户规则和团队规则怎么分？

不想折腾字段，就在项目根目录放一个 `AGENTS.md`。它是纯 Markdown，子目录也支持，越具体的越优先。仓库还要给别的编码工具用时，这样最省事，写法见[项目说明怎么写](/wiki/harness-engineering/06-agents-md-claude-md)。需要按文件或按描述加载，再上 `.mdc`。

另外两层：用户规则在 Customize 的 Rules 里设置，对你所有项目生效；团队规则在后台面板管理，Team 和 Enterprise 计划才有。指令冲突时，团队规则优先于项目规则，项目规则优先于用户规则。

## 规则写多长合适？

官方的建议是单个文件控制在 500 行以内，大了就拆。这是上限，别当目标。几条实用的取舍：

- 整本代码风格指南别抄进来，交给 linter。
- `npm`、`git` 这类常见命令它本来就会，不用解释。
- 指向仓库里写得好的那个文件，比贴一段代码强，代码改了也不会过期。
- 同一个错犯了第二次再加规则。

这和[上下文管理](/wiki/harness-engineering/05-context-management-compaction)是一个道理：带进去的每一行都在抢位置。步骤很多、偶尔才用的流程，也可以做成[技能](/wiki/harness-engineering/09-agent-skills)。

## 钩子能做什么，怎么配？

规则是说给模型听的，钩子是真的会执行的脚本。它能在命令执行前拦一下、改完文件后格式化、收工时做检查。项目级配置放 `.cursor/hooks.json`。比如推代码前一定要你点头：

```json
{
  "version": 1,
  "hooks": {
    "beforeShellExecution": [
      {
        "command": ".cursor/hooks/guard.sh",
        "matcher": "git push",
        "timeout": 10,
        "failClosed": true
      }
    ]
  }
}
```

脚本 `.cursor/hooks/guard.sh`，记得 `chmod +x`：

```bash
#!/bin/bash
cat > /dev/null
echo '{"permission":"ask","user_message":"要推送代码了，确认一下"}'
```

几处要看明白：

- `matcher` 是正则，这里匹配整条命令文本。换个写法的命令可能对不上。
- 脚本从标准输入收 JSON，往标准输出回 JSON，`permission` 可以是 `allow`、`deny` 或 `ask`。
- 退出码 2 等于拒绝。其他非零退出码默认放行。
- `failClosed: true` 让钩子崩溃或超时时也拦住，做安全检查要打开。
- 项目钩子的脚本路径从项目根目录算。

改完让智能体试着推一次，看到确认框才算配好。格式化可以挂 `afterFileEdit`，收工检查挂 `stop`；设计思路见[智能体钩子怎么用](/wiki/harness-engineering/17-agent-hooks)。

提交进仓库的钩子，同事在受信任的工作区里打开项目就会自动加载运行。反过来也一样：打开别人的仓库前，先读它的 `hooks.json`。

## 规则不生效，怎么排查？

按这个顺序看：后缀是不是 `.mdc`；开头那段字段有没有写对；“按文件”的规则，这次对话里到底有没有匹配的文件出现；“看描述”的规则，描述是不是太含糊，让它看不出和手头任务有关。还是不确定，就在对话里 `@` 一下这条规则，看结果有没有变化。

规则也不会影响 Tab 补全。你在敲代码时看到的补全没遵守约定，不用怀疑文件写错了，那本来就不归规则管。

## 什么时候别用规则和钩子？

一次性的要求，直接写在对话里。能用 linter 或类型检查解决的，让工具去管。钩子也别用来做“这个设计好不好”这类判断。

常见误区：用了 `.md` 后缀还纳闷不生效；把所有规则都设成一直带上；“看描述”的规则忘了写 `description`，结果变成只能点名；把规则当安全措施，可官方自己也提醒，AI 指引不该是你唯一的安全控制。

## 今天就能做的一件事

打开 `.cursor/rules/`，逐个看后缀和开头三个字段，给每条规则标上它属于四类里的哪一类。标完你多半会发现，有几条常驻的其实改成按文件更合适。

想把规则、钩子背后的整套方法学下去，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F39-cursor-rules-hooks)，之后学习进度有地方存，免费的 AI 工程师内容也能接着看。顺带瞄一眼 [AI 工程师学习路线](/learn/ai-engineer)，心里更有数。

## 参考资料

- [Rules](https://docs.grok.com/build/agents-window/rules)：查四种规则的字段组合和两种界面的差别。
- [Agents Window hooks](https://docs.grok.com/build/agents-window/hooks)：查全部事件、退出码和配置项。
- [Best practices for coding with agents](https://cursor.com/blog/agent-best-practices)：看规则和技能怎么分工。
- [Continually improving our agent harness](https://cursor.com/blog/continually-improving-agent-harness)：看官方团队怎么打磨自家 harness。

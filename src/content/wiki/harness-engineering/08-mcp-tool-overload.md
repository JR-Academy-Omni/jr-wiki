---
title: "MCP 接多了怎么办？工具数量和上下文占用控制"
wiki: "harness-engineering"
order: 8
description: "MCP 服务器接多了，工具定义占掉上下文、模型还容易选错。这篇讲先删再延迟加载、把数据留在代码里处理的几种办法和可抄配置。"
---

GitHub 接上了，Slack 接上了，监控、数据库、工单系统也接上了。每接一个都很爽，直到你发现智能体反应变钝：还没开始干活，上下文先少了一截；让它发个消息，它挑了个名字差不多的错工具。

这就像工具箱里塞了两百把螺丝刀，找对那把反而成了活。办法按顺序来：用不上的先删掉或关掉，剩下的改成用到才加载，大块数据留在代码里处理，有现成命令行的干脆别接。

## 工具多了到底坏在哪？

MCP（模型上下文协议）是给智能体接外部系统的通用标准。一个 MCP 服务器会报出自己有哪些工具，每个工具带名字、描述和参数结构。如果客户端一股脑把定义全塞给模型，你的问题还没读，这些文字就已经占着位置了。

Anthropic 在[高级工具用法](https://www.anthropic.com/engineering/advanced-tool-use)一文里算过一笔账：GitHub、Slack、Sentry、Grafana、Splunk 五个服务器，58 个工具，对话开始前大约吃掉 55K token。他们还说内部见过优化前占到 134K 的情况。

第二个麻烦是选错。同一篇指出，最常见的失败是挑错工具和填错参数，名字相似时尤其明显。Claude API 的[工具搜索文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)说得更具体：可用工具超过 30 到 50 个以后，Claude 选对工具的能力会下降。这是针对 Claude 的说法，别的模型要自己测。

<!-- fig:08-tools -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-tools" id="hxf-tools-1" checked><label for="hxf-tools-1">全都装上</label><input type="radio" name="hxf-tools" id="hxf-tools-2"><label for="hxf-tools-2">按任务开</label><input type="radio" name="hxf-tools" id="hxf-tools-3"><label for="hxf-tools-3">用到再找</label><div class="hxf-p"><svg viewBox="0 0 360 184" role="img" aria-label="所有工具定义一次性放进上下文"><text x="20" y="22" font-size="13.5" text-anchor="start" class="s">一开工就占掉的位置</text><text x="340" y="22" font-size="13.5" text-anchor="end" class="b">很多</text><rect x="20" y="32" width="320.0" height="30" rx="4" class="f-line"/><rect x="20" y="32" width="208.0" height="30" rx="4" class="f-coral"/><rect x="20" y="76" width="320" height="28" rx="8" class="coral" stroke-width="1.6"/><text x="180" y="94.68" font-size="13" text-anchor="middle" class="b">GitHub、Slack、数据库、日历……</text><rect x="20" y="110" width="320" height="28" rx="8" class="coral" stroke-width="1.6"/><text x="180" y="128.68" font-size="13" text-anchor="middle" class="b">每个工具的说明和参数都在里面</text><rect x="20" y="144" width="320" height="28" rx="8" class="coral" stroke-width="1.6"/><text x="180" y="162.68" font-size="13" text-anchor="middle" class="b">名字相近的工具容易选错</text></svg><p class="n">任务还没开始，位置先被说明书占了。名字相近的工具越多，越容易选错。</p></div><div class="hxf-p"><svg viewBox="0 0 360 184" role="img" aria-label="只打开这次任务要用的服务"><text x="20" y="22" font-size="13.5" text-anchor="start" class="s">一开工就占掉的位置</text><text x="340" y="22" font-size="13.5" text-anchor="end" class="b">少</text><rect x="20" y="32" width="320.0" height="30" rx="4" class="f-line"/><rect x="20" y="32" width="58.0" height="30" rx="4" class="f-coral"/><rect x="20" y="76" width="320" height="28" rx="8" class="mint" stroke-width="1.6"/><text x="180" y="94.68" font-size="13" text-anchor="middle" class="b">修 bug：代码仓库</text><rect x="20" y="110" width="320" height="28" rx="8" class="mint" stroke-width="1.6"/><text x="180" y="128.68" font-size="13" text-anchor="middle" class="b">查数据：只读数据库</text><rect x="20" y="144" width="320" height="28" rx="8" class="plain" stroke-width="1.6"/><text x="180" y="162.68" font-size="13" text-anchor="middle" class="b">其他先关着</text></svg><p class="n">最省事的办法。先问这次任务用不用得上，用不上就关掉。</p></div><div class="hxf-p"><svg viewBox="0 0 360 184" role="img" aria-label="只放一个搜索工具，需要时再加载具体工具"><text x="20" y="22" font-size="13.5" text-anchor="start" class="s">一开工就占掉的位置</text><text x="340" y="22" font-size="13.5" text-anchor="end" class="b">很少</text><rect x="20" y="32" width="320.0" height="30" rx="4" class="f-line"/><rect x="20" y="32" width="30.0" height="30" rx="4" class="f-coral"/><rect x="20" y="76" width="320" height="28" rx="8" class="sky" stroke-width="1.6"/><text x="180" y="94.68" font-size="13" text-anchor="middle" class="b">开工时只有一个“找工具”</text><rect x="20" y="110" width="320" height="28" rx="8" class="sky" stroke-width="1.6"/><text x="180" y="128.68" font-size="13" text-anchor="middle" class="b">搜到以后再加载那几个的说明</text><rect x="20" y="144" width="320" height="28" rx="8" class="plain" stroke-width="1.6"/><text x="180" y="162.68" font-size="13" text-anchor="middle" class="b">多一次查找，工具少时不划算</text></svg><p class="n">工具实在多，就让模型先搜再用。代价是多走一步，所以工具少的时候别用。</p></div></div><figcaption>条形是示意，真实占用用你手上工具的上下文查看命令去量。</figcaption></figure>

图里是三种装法：全都装上，只开这次任务要用的，只放一个搜索入口、用到哪个取哪个。下面按省事程度一个个讲。

## 第一步：先删

最便宜的优化是不接。过一遍清单，每个服务器问两句：最近两周用过吗？这个项目需要吗？

在 Claude Code 里，打开 `/mcp` 面板能看到每个服务器报了多少工具，也可以把某个服务器关掉，配置还留着。`/context` 能看上下文被谁占了。写代码的项目没必要挂着招聘系统，要用的那天再打开。接入和管理的操作可以看站内的 [MCP 服务器配置](/wiki/claude-code-guide/05-mcp-servers)。

自己写服务器的话，删工具同样有效。功能重叠的合成一个，细节见[智能体工具怎么设计](/wiki/harness-engineering/07-agent-tool-design)。

## 第二步：延迟加载，用到再取

延迟加载（也叫工具搜索）的意思是：开场只给模型一个搜索工具，它需要什么就去搜，搜到的定义再进上下文。

**Claude Code** 这边，截至 2026 年 12 月的[官方文档](https://code.claude.com/docs/en/mcp)写的是默认开启：会话开始时只加载工具名和服务器说明。如果你希望定义总量小的时候直接全装、超过阈值才延迟，可以在 `settings.json` 里设：

```json
{
  "env": {
    "ENABLE_TOOL_SEARCH": "auto:5"
  }
}
```

`auto:5` 的意思是：本来该延迟的工具，如果定义加起来不到上下文窗口的 5%，就还是开场全装上。只写 `auto`，这条线是 10%。它对模型版本和接入平台有要求，老模型和部分部署会退回全部加载。

有个服务器几乎每一轮都要用？在它的配置里把 `alwaysLoad` 设成 `true`，它的工具就照常预先加载，其他服务器继续延迟。这个口子开小一点，开多了等于白忙。

如果服务器是你自己写的，记得把服务器说明写清楚：管哪类任务、什么时候该来搜。延迟加载之后，模型开场看不到工具详情，就靠这几句话决定要不要翻你的柜子。

**直接调 Claude API** 的话，给不常用的工具标上 `defer_loading`，再放一个搜索工具：

```json
{
  "tools": [
    {
      "type": "tool_search_tool_regex_20251119",
      "name": "tool_search_tool_regex"
    },
    {
      "name": "get_weather",
      "description": "Get the weather at a specific location",
      "input_schema": {
        "type": "object",
        "properties": { "location": { "type": "string" } },
        "required": ["location"]
      },
      "defer_loading": true
    }
  ]
}
```

至少要有一个工具不延迟，通常就是搜索工具本身。文档还建议把最常用的 3 到 5 个也保持预加载，省得每次先搜一下。

效果方面，Anthropic 自己的测试里，token 占用下降约 85%，大工具库的 MCP 评测上 Opus 4 的准确率从 49% 升到 74%。这是厂商在自家评测上测的，你的任务能提升多少要自己量。

因为搜索靠名字和描述匹配，描述写得含糊，工具就等于藏起来了。

## 多少个工具才值得上？

几份资料给的门槛不一样，别当成定律：

| 来源 | 建议 |
| :- | :- |
| Claude API 文档 | 10 个以上，或定义超 10k token |
| 编码智能体架构论文 | 大约 15 个以下不值得 |
| Claude Code 阈值模式 | 按占上下文的百分比 |

那篇[论文](https://arxiv.org/html/2609.00006)的理由是，数量少时多绕一层搜索不划算，多了以后定义膨胀才扛不住。搜索本身多一步，会增加延迟。手上只有七八个小工具、每次都用得上，直接全装就好。

## 第三步：让数据在代码里过，别在对话里过

工具定义只是一半，返回结果也占地方。让智能体把一份长会议记录从网盘搬到 CRM，记录会进一次上下文，再被模型原样抄写一遍。

另一种做法是让智能体写代码去调工具：数据在运行环境里流转和过滤，只把结论打印回来。

```typescript
const rows = await gdrive.getSheet({ sheetId: 'abc123' });
const pending = rows.filter(r => r['Status'] === 'pending');
console.log(`Found ${pending.length} pending orders`);
console.log(pending.slice(0, 5));
```

表里有一万行，模型只看到几行。Anthropic 在[用代码执行接 MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)里还把工具本身排成文件目录，让智能体按需去读，他们举的那个场景从 150,000 token 降到 2,000。

代价那篇文章也写明白了：跑模型生成的代码需要[沙箱](/wiki/harness-engineering/15-sandbox-permissions)、资源限制和监控，这套东西要有人维护。结果本来就很小的任务，直接调工具更省事。

## 什么时候命令行加说明文件就够了？

如果要接的系统本来就有好用的命令行工具，比如 `gh`、`aws`、`gcloud`，Claude Code 的[成本文档](https://code.claude.com/docs/en/costs)认为它们比 MCP 服务器更省上下文，因为不会多出一份工具清单。

做法是在项目说明里写一行：查 PR 和 issue 用 `gh`。固定的多步流程可以做成[技能](/wiki/harness-engineering/09-agent-skills)。

需要细粒度授权、没有命令行、或者要给不能跑 shell 的智能体用时，MCP 还是更合适。给了 shell 就等于给了很大的权限，这笔账要一起算。

## 常见误区

**“开了工具搜索就可以随便接。”** 定义省下来了，权限面和要维护的连接一个没少。

**只看定义，不看返回。** Claude Code 默认把单次 MCP 输出上限设在 25,000 token，超过 10,000 会提示警告。经常碰线，说明工具该分页或过滤了。更多清理办法在[上下文管理](/wiki/harness-engineering/05-context-management-compaction)。

**优化完不验证。** 拿几个固定任务前后各跑一遍，看选对工具的次数和 token 用量。

## 今天就能做的一件事

打开你常用的智能体，查一下现在挂了几个服务器、多少个工具、占了多少上下文。挑出两个本周没用过的关掉，再跑一个日常任务，对比一下。

这类省上下文的手艺，学到一半容易忘记自己看到哪了。[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F08-mcp-tool-overload)一个账号就能存进度，顺着往下学免费的 AI 工程师内容。整体路线在 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)：API 里延迟加载的配置和适用条件。
- [Claude Code MCP 文档](https://code.claude.com/docs/en/mcp)：工具搜索开关、服务器停用和输出上限。
- [Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use)：工具定义占用的实测账和厂商评测。
- [Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)：用代码处理数据的思路和代价。
- [Manage costs effectively](https://code.claude.com/docs/en/costs)：减少上下文开销的其他办法。
- [编码智能体架构论文](https://arxiv.org/html/2609.00006)：各产品怎么做延迟加载，以及什么规模才值得。

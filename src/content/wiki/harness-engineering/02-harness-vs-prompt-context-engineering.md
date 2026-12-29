---
title: "Harness、提示词工程、上下文工程和框架有什么区别？"
wiki: "harness-engineering"
order: 2
description: "用修一个折扣算错的 bug 做例子，看提示词工程、上下文工程、框架和 harness 各改哪里，附一张按症状找该改哪一层的对照表。"
---

刚开始学智能体的人，很容易被一串词绕晕：提示词工程、上下文工程、框架、运行时、harness。每篇文章都说自己讲的那个最要紧，看完还是不知道，手上这个智能体老改错代码，到底该动哪儿。

先给短答案。提示词工程改的是你对模型说的话；上下文工程管的是模型每一步能看到的全部信息；框架是你拿来搭智能体的库；harness（模型外面那一整层）是让模型真正干活的那套运行系统，工具、权限、检查、记录都算。它们有重叠，边界也没有公认的画法，但遇到问题时，分清“该改哪一层”很有用。

## 同一个 bug，四种做法各改哪里？

拿这个任务来说：购物车里满 100 减 10，代码却在打完会员折扣之前就做了判断。结果有些订单不该减也减了。你让智能体去修。

**提示词工程**改的是任务描述。原来你只写“修一下折扣 bug”，现在改成：

```text
满减门槛要用会员折扣之后的金额判断。
只改 pricing.py，不改函数签名。
改完运行 pytest tests/test_pricing.py，全部通过再报告。
```

这一步便宜、见效快。模型不知道业务规则时，再聪明也只能猜。

**上下文工程**管得更宽。Anthropic 在[上下文工程那篇文章](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)里的说法是，提示词工程主要研究指令怎么写，上下文工程要管推理时放进窗口的整套信息：系统指令、工具、外部数据、对话历史。放到这个 bug 上，问题变成：模型读到价格规则的文档了吗？它是不是把整个订单模块都读了一遍，真正要看的那二十行被淹在里面？跑测试吐出的几百行日志，要不要原样塞回去？

原因很实在：上下文窗口里的内容越多，模型从里面准确找回信息的能力会下降，这个现象叫 context rot（上下文腐化）。想细看怎么处理，可以读[上下文压缩、清理和卸载怎么选](/wiki/harness-engineering/05-context-management-compaction)。

**框架**解决的是另一件事：你自己写智能体时，少写重复代码。调模型、定义工具、解析返回、串起多次调用，框架帮你包好。可它不会替你知道满减门槛怎么算。换了框架，这个 bug 多半还在。

**harness 工程**改的是模型周围的机制。比如加一个测试：

```python
from pricing import final_price


def test_threshold_uses_discounted_amount():
    # 原价 105，九折后 94.5，不够 100，不能减
    assert final_price(105, member_rate=0.9) == 94.5
```

再让 harness 在智能体宣布完工前强制跑一遍，没过就把报错喂回去。提示词里写“记得跑测试”是请求，它可能照做；写进流程的检查每次都执行。这类做法在[怎么让智能体自己发现错误](/wiki/harness-engineering/18-feedback-loops-tests)里展开讲。

下面这张图把几层的位置摆在一起，看的时候注意哪些是包含关系、哪些只是交叉。

<!-- fig:02-layers -->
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
</style><div class="hxf-t"><input type="radio" name="hxf-layers" id="hxf-layers-1" checked><label for="hxf-layers-1">提示词工程</label><input type="radio" name="hxf-layers" id="hxf-layers-2"><label for="hxf-layers-2">上下文工程</label><input type="radio" name="hxf-layers" id="hxf-layers-3"><label for="hxf-layers-3">框架</label><input type="radio" name="hxf-layers" id="hxf-layers-4"><label for="hxf-layers-4">Harness</label><div class="hxf-p"><svg viewBox="0 0 360 210" role="img" aria-label="提示词工程只改你说的话"><rect x="14" y="8" width="332" height="52" rx="12" class="coral" stroke-width="1.6"/><text x="180" y="29.79" font-size="14" text-anchor="middle" class="b">改说法</text><text x="180" y="48.29" font-size="13.5" text-anchor="middle" class="s">“先跑测试，再改 price.py，别动测试文件”</text><path d="M180 60L180 70" class="ln"/><path d="M180 76L175.0 68.0L185.0 68.0Z" class="hd"/><rect x="14" y="76" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="97.79" font-size="14" text-anchor="middle" class="b">模型照着做</text><text x="180" y="116.29" font-size="13.5" text-anchor="middle" class="s">多半会听，也可能忘</text><path d="M180 128L180 138" class="ln"/><path d="M180 144L175.0 136.0L185.0 136.0Z" class="hd"/><rect x="14" y="144" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="165.79" font-size="14" text-anchor="middle" class="b">你自己看结果</text><text x="180" y="184.29" font-size="13.5" text-anchor="middle" class="s">错了再改一句话</text></svg><p class="n">改的是这一次怎么说。最快，也最容易随着对话变长被冲淡。</p></div><div class="hxf-p"><svg viewBox="0 0 360 210" role="img" aria-label="上下文工程改模型看到的材料"><rect x="14" y="8" width="332" height="52" rx="12" class="sky" stroke-width="1.6"/><text x="180" y="29.79" font-size="14" text-anchor="middle" class="b">挑材料</text><text x="180" y="48.29" font-size="13.5" text-anchor="middle" class="s">报错全文、price.py、折扣规则</text><path d="M180 60L180 70" class="ln"/><path d="M180 76L175.0 68.0L185.0 68.0Z" class="hd"/><rect x="14" y="76" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="97.79" font-size="14" text-anchor="middle" class="b">模型看得更准</text><text x="180" y="116.29" font-size="13.5" text-anchor="middle" class="s">少猜，少翻无关文件</text><path d="M180 128L180 138" class="ln"/><path d="M180 144L175.0 136.0L185.0 136.0Z" class="hd"/><rect x="14" y="144" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="165.79" font-size="14" text-anchor="middle" class="b">你自己看结果</text><text x="180" y="184.29" font-size="13.5" text-anchor="middle" class="s">材料过期了要换</text></svg><p class="n">改的是模型每一步看到什么。它常常由 harness 自动完成。</p></div><div class="hxf-p"><svg viewBox="0 0 360 210" role="img" aria-label="框架给你写循环和工具的零件"><rect x="14" y="8" width="332" height="52" rx="12" class="sun" stroke-width="1.6"/><text x="180" y="29.79" font-size="14" text-anchor="middle" class="b">用现成零件</text><text x="180" y="48.29" font-size="13.5" text-anchor="middle" class="s">循环、工具、状态的抽象</text><path d="M180 60L180 70" class="ln"/><path d="M180 76L175.0 68.0L185.0 68.0Z" class="hd"/><rect x="14" y="76" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="97.79" font-size="14" text-anchor="middle" class="b">你来组装</text><text x="180" y="116.29" font-size="13.5" text-anchor="middle" class="s">规则和检查还得自己定</text><path d="M180 128L180 138" class="ln"/><path d="M180 144L175.0 136.0L185.0 136.0Z" class="hd"/><rect x="14" y="144" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="165.79" font-size="14" text-anchor="middle" class="b">得到一个智能体</text><text x="180" y="184.29" font-size="13.5" text-anchor="middle" class="s">好不好用看你怎么搭</text></svg><p class="n">框架是写代码时引入的库。它给零件，不替你决定哪些命令要拦、怎样才算做完。</p></div><div class="hxf-p"><svg viewBox="0 0 360 210" role="img" aria-label="harness 改模型外面的整套机制"><rect x="14" y="8" width="332" height="52" rx="12" class="mint" stroke-width="1.6"/><text x="180" y="29.79" font-size="14" text-anchor="middle" class="b">固定机制</text><text x="180" y="48.29" font-size="13.5" text-anchor="middle" class="s">测试文件只读，改完自动跑测试</text><path d="M180 60L180 70" class="ln"/><path d="M180 76L175.0 68.0L185.0 68.0Z" class="hd"/><rect x="14" y="76" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="97.79" font-size="14" text-anchor="middle" class="b">模型在里面干活</text><text x="180" y="116.29" font-size="13.5" text-anchor="middle" class="s">没过就把报错还给它</text><path d="M180 128L180 138" class="ln"/><path d="M180 144L175.0 136.0L185.0 136.0Z" class="hd"/><rect x="14" y="144" width="332" height="52" rx="12" class="plain" stroke-width="1.6"/><text x="180" y="165.79" font-size="14" text-anchor="middle" class="b">过了才算完成</text><text x="180" y="184.29" font-size="13.5" text-anchor="middle" class="s">下次换个任务也生效</text></svg><p class="n">改的是每次都会执行的机制。模型忘了也没关系，检查照样会跑。</p></div></div><figcaption>同一个折扣算错的 bug，四种做法改的地方不一样。点按钮切换。</figcaption></figure>

## 框架、运行时和 harness 怎么分？

LangChain 的 Harrison Chase 在 2025 年 10 月写过[一篇文章](https://www.langchain.com/blog/agent-frameworks-runtimes-and-harnesses-oh-my)，拿自家三个开源项目当例子：

| 叫法 | 主要给你什么 | LangChain 家对应 |
|---|---|---|
| 框架 framework | 抽象和统一写法 | LangChain |
| 运行时 runtime | 断点续跑、流式、人工介入 | LangGraph |
| harness | 默认提示词、规划工具、文件系统 | DeepAgents |

打个比方：框架像一套预制板材，运行时像水电管网，harness 像带家具的精装房，拎包能住。

别把这张表当字典。作者自己就承认边界模糊，比如 LangGraph 说成运行时或框架都行，他也认为这几个词还没有很清楚的定义。后来有一篇[分析 11 个编码智能体源码的论文](https://arxiv.org/html/2609.00006)认为，框架是开发者导入进来搭东西的库，harness 是开发者在里面干活的运行环境；这条线在 2025 年还算清楚，到 2026 年正在从两头消失，因为很多 harness 也做成了可以导入的 SDK（软件开发包）。

所以听到别人说“我们用了某某框架”，可以追问一句：权限、检查、记录是谁做的？答案往往比框架名字有用。这些零件具体有哪些，看[Agent Harness 由哪些部分组成](/wiki/harness-engineering/03-agent-harness-components)。

## harness 工程和上下文工程，谁包含谁？

看你问谁。两位写得很认真的作者，方向就不太一样。

Thoughtworks 的 Birgitta Böckeler 写的是[编码智能体用户自己搭的那层 harness](https://martinfowler.com/articles/harness-engineering.html)，认为它是上下文工程的一种特定形式：规则文件、检查器报错，最后都要靠上下文送到模型面前。LangChain 的 Vivek Trivedy 在[拆解 harness 的文章](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)里则说，今天的 harness 很大程度上是交付好上下文工程的载体。一个把“用户侧 harness”放在上下文工程里面，一个说 harness 在承载上下文工程。

两人讨论的范围本来就不同，硬要排出大小没什么收获。实用的分法是问自己：我改的是“模型看到什么”，还是“模型能做什么、做完谁来验”？前者偏上下文，后者偏 harness，很多改动两样都沾。

## test harness 和 evaluation harness 是一回事吗？

不是，这个坑很多人踩。

- **test harness**：软件测试里早就有的说法，负责把被测程序架起来、喂输入、看输出。
- **evaluation harness**（评测 harness）：按 [Anthropic 的解释](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)，它是把评测从头跑到尾的基础设施，发任务、并发执行、记录每一步、打分、汇总。
- **agent harness**：包在模型外面，让模型能行动。

论文里有句话说得很形象：评测 harness 包住智能体来考它，agent harness 包住模型让它干活，包的方向相反。搜资料时看到 SWE-bench harness，说的是考场，别当成智能体本体。想自己搭考场，看[怎么评测 Agent Harness](/wiki/harness-engineering/21-harness-evals)。

## 我的问题该改哪一层？

| 你看到的症状 | 先改哪层 | 第一步 |
|---|---|---|
| 理解错需求 | 提示词 | 写清目标和验收 |
| 不知道项目约定 | 上下文 | 写项目说明文件 |
| 读了很多，抓不住重点 | 上下文 | 按需读取，裁剪输出 |
| 说改好了，其实没测 | harness | 收工前强制跑测试 |
| 动了不该动的文件 | harness | 设权限和沙箱 |
| 胶水代码越写越多 | 框架 | 找现成库或 SDK |
| 长任务一断就白干 | 运行时或 harness | 存状态，能续跑 |

表里是起点，实际经常要一起改。比如项目约定写进了说明文件，它还是偶尔违反，那就再加一条自动检查。说明文件怎么写，见 [AGENTS.md 和 CLAUDE.md 的写法](/wiki/harness-engineering/06-agents-md-claude-md)。

## 什么时候不用想这么多？

让模型改一句文案、解释一段报错、生成一条正则，一次对话就够了，把话说清楚即可。为这种事搭 harness，好比取个快递还要叫搬家公司。

做产品也一样。Anthropic 在[构建智能体的文章](https://www.anthropic.com/engineering/building-effective-agents)里建议从最简单的方案开始，有需要再加复杂度；也建议先直接调模型 API，很多模式几行代码就能实现，用框架的话要弄懂它底下做了什么。

## 三个常见误区

**换个更强的模型就都解决了。** 更强的模型能少犯一些错，可它照样看不到你没给的业务规则。

**提示词工程过时了。** 任务说不清，后面的检查也不知道该查什么。它是地基，只是不够盖整栋楼。

**用了框架就算有 harness 了。** 框架给你搭的零件，测试跑什么、哪些命令要人点头、出错记在哪里，还得你自己定。

## 今天就能做的一件事

找一次智能体最近让你返工的经历，写三行：它看到了什么、它做了什么、本来该由谁拦住它。对照上面那张表，只改一层，再让它做一次同样的任务。一次改一处，你才知道是哪一招起了作用。

想边学边记进度的话，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F02-harness-vs-prompt-context-engineering)，注册后能保存学到哪里，继续看免费的 AI 工程师学习内容。想先看整条路线，翻一下 [AI 工程师学习路线](/learn/ai-engineer) 也行。

## 参考资料

- [Agent Frameworks, Runtimes, and Harnesses](https://www.langchain.com/blog/agent-frameworks-runtimes-and-harnesses-oh-my)：分清框架、运行时、harness 三个词。
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：看上下文工程和提示词工程差在哪。
- [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)：从编码智能体使用者的角度理解外层 harness。
- [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)：逐个推导 harness 的零件为什么存在。
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)：判断什么时候该上智能体和框架。
- [编码智能体 harness 解剖论文](https://arxiv.org/html/2609.00006)：查术语来历和几种容易混的概念。

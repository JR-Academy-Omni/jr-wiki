---
title: "微调还是评估：怎么知道你的 AI 产品到底好不好"
wiki: "ai-engineer"
order: 6
description: "多数 AI 产品先要的是评测，不是微调。本章讲什么时候才该微调、各家微调现状，以及 golden set、LLM-as-a-judge、回归测试怎么搭。"
---

**快速回答**

AI 工程师的日常更接近“写测试、看数据”，而不是“炼丹”。多数问题先靠 Prompt 和检索（RAG）解决，再靠评测确认真的变好了；只有风格、延迟、领域知识或隐私上有硬需求，才轮到微调。

- 微调解决的是“怎么说”和“稳定性”，不解决“知道最新信息”，那是 RAG 的活
- 托管微调的现状变化很快：OpenAI 自助微调已于 2026-12-15 关闭，Gemini API 目前没有可微调的模型
- 开源权重模型仍然可以自己用 LoRA / QLoRA 微调
- 评测分三档：golden set 关键词检查、LLM-as-a-judge、人工评审
- 每次改 prompt、换模型、上线前都跑一遍回归评测

## AI 工程师真的要会微调模型吗？

很多人以为做 AI 工程师就是 fine-tune 模型。实际上，大部分产品问题不需要它：

- 改数据要重训，不容易回滚
- 微调后的模型要自己维护，基础模型一升级，之前的投入可能要重做
- “模型不知道我公司的新信息”“回答不准”，多半是检索或 prompt 的问题，微调解决不了

顺序建议：先用 RAG 加 Prompt Engineering 把效果做到能用，再用评测找出还差在哪，差距确实卡在模型行为上，再考虑微调。三种手段怎么选，可以看 [RAG、长上下文、微调怎么选](/blog/rag-vs-long-context-vs-fine-tuning)。

## 现在还能去哪里微调？

这一块变化最快，写代码前先看官方页面：

| 平台 | 现状 | 来源 |
|---|---|---|
| OpenAI | 自助微调 API 和控制台已于 2026-12-15 关闭；已有的微调模型可继续用到其基础模型下线 | [官方微调指南](https://developers.openai.com/api/docs/guides/fine-tuning) |
| Gemini API / AI Studio | 目前没有支持微调的模型，官方称没有近期恢复的计划；微调只在 Gemini Enterprise Agent Platform 上支持 | [官方模型调优页](https://ai.google.dev/gemini-api/docs/model-tuning) |
| Anthropic | 本章不作结论，以官方文档为准 | [Claude 文档](https://platform.claude.com/docs) |
| 开源权重模型 | 自己用 LoRA / QLoRA 微调，不依赖厂商开放接口 | 站内 [微调与 PEFT/QLoRA 章节](/learn/ai-engineer/fine-tuning-peft-qlora) |

所以“在云端点几下就微调一个大模型”这条路，现在对不少人是走不通的。真有微调需求，多半要落到开源权重模型上。

## 什么时候才该考虑微调？

满足以下任一条，再认真评估：

### ① 风格和格式要求极严

法律文书、医疗报告、品牌一致的客服回复，每次都要用同一种格式和行话。Prompt 里写“请用某某格式”，模型能学个大概；要稳定到几乎不出错，微调更靠得住。动手前先试试 few-shot 例子加结构化输出，能达标就不必微调。

### ② 延迟要求很低

聊天产品要“打字一样的速度”。可选做法：换小一档的模型；或者自己部署小的开源权重模型，在你的任务上微调，让它的表现接近大模型。

### ③ 领域知识和术语不在通用数据里

特定行业的术语、内部分类体系，RAG 能补事实，但“教会模型这套说话方式”有时还得靠微调。

### ④ 数据不能出公司

客户数据不能发给云端 API，就只能本地部署开源权重模型，再针对业务微调。

### 微调不解决什么

- 模型不知道最新信息：用 RAG，微调解决不了实时性
- 幻觉太多：数据有偏差时，微调可能让问题更严重
- 回答不准：先查 prompt 和检索召回的内容，再怪模型能力

## 开源权重模型的微调大致怎么走？

### 第一步：准备数据

数据质量比数量重要。几十条精挑细选的样本，常常比几千条噪声大的更有用。具体多少条够，要靠评测（见下文）来判断，而不是靠某个固定数字。常见的对话式格式长这样：

```jsonl
{"messages":[{"role":"system","content":"..."},{"role":"user","content":"..."},{"role":"assistant","content":"理想回复"}]}
```

### 第二步：用 LoRA / QLoRA 训练

LoRA / QLoRA 只训练少量附加参数，显存需求比全量微调低得多。常用的是 Hugging Face 的 PEFT / TRL，或者 Unsloth 这类封装。需要多少显存、训练多久，取决于模型大小和数据量，开跑前以你选的模型和库的文档为准。完整流程见站内 [微调与 PEFT/QLoRA 章节](/learn/ai-engineer/fine-tuning-peft-qlora)。

### 第三步：用评测验收

把微调前后的模型放在同一个 golden set 上跑，看提升是不是真的，有没有在别的任务上变差。没有评测，就没法回答“微调值不值”。这正是下一节的内容。

## 为什么 AI 产品必须做评测？

不写测试的代码不该 ship，不做评测的 AI 产品也一样。常见翻车方式：改了一次 prompt，质量悄悄掉了一截，没人发现，直到用户投诉。

传统单元测试是 input 固定、output 必须相等。LLM 的输出是自然语言，没有唯一正确答案：

- “马尔代夫在哪？” → “印度洋上”“南亚地区印度洋”“印度西南方的群岛国家”都对
- 不能写 `assert output === "印度洋上"`

所以要用更柔性的判断方法。

OpenAI 悉尼 Applied AI Engineer 的招聘原文里，对评测的要求写得很直接：

> "Understand how to evaluate AI systems systematically using representative data, graders, production signals, and human judgment."

意思是：用有代表性的数据、打分器、线上信号和人工判断，系统地评估 AI 系统。下面的三档方法，对应的就是这几样东西。

## 评测有哪三档方法？

### Tier 1：Golden set 加关键词检查（最便宜）

手工挑 50 到 100 个 case，每个写明“必须包含的关键词”和“禁止出现的关键词”：

```python
{
  "input": "马尔代夫在哪？",
  "must_contain": ["印度洋"],
  "must_not_contain": ["大西洋", "太平洋"]
}
```

跑完看命中率。适合事实性任务：问答、信息提取、分类。

### Tier 2：LLM-as-a-Judge（最实用）

用另一个 LLM 给被测输出打分。

```python
judge_prompt = """
你是一个公正的评估员。下面是用户问题、参考答案、被测答案。

问题：{question}
参考答案：{reference}
被测答案：{actual}

请按以下维度打 1-5 分：
- 准确性：被测答案和参考答案的事实一致性
- 完整性：被测答案是否包含所有关键信息
- 清晰度：表达是否清楚

只返回 JSON：{"accuracy": int, "completeness": int, "clarity": int}
"""

result = await judge_llm.create({
  model: "claude-opus-5-5",  // 示意：选一个不弱于被测模型的 judge
  system: judge_prompt.format(...),
  ...
})
```

几个要点：

- judge 尽量选不弱于被测模型的，最好和被测模型不是同一个，避免它偏爱自己的风格
- 先拿一批人工已经打过分的样本，看 judge 和人一致不一致，再放心用
- judge 的 prompt 本身也要版本管理，改了要重新校准
- 站内有专门章节：[LLM-as-a-Judge 评估](/learn/ai-engineer/llm-judge-evaluation)

### Tier 3：人工评审（最准也最贵）

抽样让真人打分。适合：

- 上线前最后一道关
- 对比新旧 prompt 时的最终裁决
- 用户反馈“答得不好”的 case 找根因

## 评测工具怎么选？

| 工具 | 主打 | 类型 |
|------|------|------|
| Langfuse | 追踪和评测一站式，可自托管 | 开源 / 云服务 |
| Braintrust | 云服务，评测和 CI 集成 | 商业 |
| OpenAI Evals | 评测框架 | 开源 |
| DeepEval | Python 评测库 | 开源 |
| Phoenix (Arize) | 追踪和评测 | 开源 / 商业 |

价格和功能会变，选之前看各自官网。起步可以先从开源且能自托管的开始，数据留在自己手里。

## 回归评测怎么放进 CI？

prompt 文件一改，就自动跑 golden set 和 judge：

```yaml
# .github/workflows/llm-eval.yml
on:
  pull_request:
    paths:
      - 'src/common/prompts/**'

jobs:
  eval:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm install
      - run: npm run eval
        env:
          MODEL_API_KEY: ${{ secrets.MODEL_API_KEY }}
      - name: Comment PR with eval results
        run: # post results to PR
```

这样 prompt 的改动要先过 baseline 才能合并。注意：评测本身会调用模型，是要花钱的，先控制 golden set 的规模，用 Batch 之类的便宜通道跑离线评测。

线上也要定时评测：同样的一批 query 每天跑一遍，模型被厂商更新、依赖变化时，分数漂移能第一时间发现，不必等用户投诉。

## 一个评测方案长什么样？

以“简历分析”功能为例，先定指标，再对每个 case 算分：

```python
metrics = {
  "技能提取准确率": "提取的技能列表 vs 标准答案（F1）",
  "工作年限误差": "abs(predicted_years - actual_years)",
  "教育背景分类": "exact match",
  "总评质量": "LLM-as-judge 1-5 分"
}

for case in golden_set:
  output = analyze_resume(case.resume)

  metrics["技能提取准确率"].append(f1_score(output.skills, case.expected_skills))
  metrics["工作年限误差"].append(abs(output.years - case.expected_years))
  metrics["教育背景分类"].append(output.education == case.expected_education)

  judge_score = await llm_judge(case.expected, output)
  metrics["总评质量"].append(judge_score)

print(aggregate_metrics(metrics))
```

每个 prompt 版本都跑一遍，记成一张表：版本、各项指标、每千次调用成本。选哪个版本上线，看的是这几列一起：质量略降但成本只有四分之一，可能就是更划算的选择；没有这张表，这个判断就只能靠感觉。

## 常见误解

| 说法 | 实际情况 |
|---|---|
| 做 AI 工程师就是微调模型 | 多数岗位日常是 prompt、检索、工具调用、评测和上线 |
| 回答不准就该微调 | 先查 prompt 和检索召回，多数问题出在那里 |
| 云端点几下就能微调 | OpenAI 自助微调已关闭，Gemini API 目前没有可微调模型 |
| LLM 当 judge 就不用人看了 | judge 要先和人工打分对齐，高风险场景保留人工评审 |

## 下一步

- **先免费注册：** [注册匠人账号](https://jracademy.ai/user/sign-up?redirectTo=%2Freadiness-assessment&utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-06)，不花钱。注册后可以做 AI Engineer 面试准备度自测，每次的结果都留在账号里方便对比；30 天系列的 Day 1–3 也能直接在网页上跟着学。
- [评测与质量监控章节](https://jracademy.ai/learn/ai-engineer/eval-quality-monitoring?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-06)，把本章的 golden set 和回归评测做成一套能跑的流程。
- **想动手微调开源模型**：[微调与 PEFT/QLoRA 章节](https://jracademy.ai/learn/ai-engineer/fine-tuning-peft-qlora?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-06)。
- **想系统做完一个能上线的 Agent**：[AI Engineer 训练营](https://jracademy.ai/program-course/ai-engineer-bootcamp?utm_source=jracademy&utm_medium=content&utm_campaign=aie_cluster&utm_content=wiki-ai-engineer-06) 第 8 期 2027 年 1 月 17 日开班，早鸟价 AUD $3,800（2027 年 1 月 10 日截止），之后标准学费 AUD $4,600；13 周每周一节讲、一节做，围绕同一个项目做到能上线的 Agent。

## 资料来源

- OpenAI 微调指南：https://developers.openai.com/api/docs/guides/fine-tuning
- Gemini API 模型调优：https://ai.google.dev/gemini-api/docs/model-tuning
- OpenAI Applied AI Engineer（Sydney）招聘原文：https://jobs.ashbyhq.com/openai/83730f3e-3a96-476e-afb0-15f1f045ab03

最后核对：2026-12-18

"""第 34 篇用的招聘归类。2026-12-29 逐份读原文后手工标注，1 表示原文明确写到。

列的顺序：LM Studio、Scout AI 应届、Scout AI、Anthropic Managed Agents、Anthropic Multi-Agent Systems、
Armis、Nomic AI、Viktor、Specialized Group。网址见 evidence/34-harness-engineer-job.json。
"""
TABLE = [
    ("工具和外部接入", [1, 1, 1, 1, 1, 1, 0, 1, 1]),
    ("上下文和记忆", [1, 1, 0, 1, 1, 0, 1, 1, 1]),
    ("评测", [1, 1, 0, 1, 1, 0, 1, 1, 1]),
    ("Python 或 TS", [1, 1, 0, 0, 1, 1, 1, 1, 1]),
    ("排错和可观测性", [1, 1, 0, 1, 1, 1, 0, 0, 1]),
    ("编排或多智能体", [0, 1, 1, 1, 1, 0, 1, 0, 1]),
    ("后端或有状态系统", [1, 0, 1, 1, 1, 1, 0, 0, 1]),
    ("安全和权限", [0, 0, 0, 1, 1, 1, 0, 0, 0]),
]
COUNTS = [(name, sum(row)) for name, row in TABLE]

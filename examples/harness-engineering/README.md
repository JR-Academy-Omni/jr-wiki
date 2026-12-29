# Harness Engineering 专题的教程代码

`src/content/wiki/harness-engineering/` 第 29 到 32 篇、第 52 到 56 篇教程里的完整代码。只用 Python 标准库（3.10 以上），用本地替身代替模型，不联网、不调用任何付费接口。

```bash
python3 mini_harness.py                    # 第 29 篇
python3 guarded_harness.py                 # 第 30 篇
python3 resumable_harness.py job 报名页     # 第 31 篇：先崩一次
python3 resumable_harness.py job           # 再接着跑
python3 eval_harness.py                    # 第 32 篇
python3 retry_harness.py                   # 第 52 篇
python3 compact_harness.py                 # 第 53 篇
python3 mcp_server.py --demo               # 第 54 篇
python3 trace_report.py                    # 第 55 篇，轨迹写进 traces/
python3 subagent_harness.py                # 第 56 篇
python3 -m unittest -v test_examples       # 回归测试
```

改了代码要同步文章里的代码块：`node scripts/check-harness-guide.mjs` 会检查两边是否一致。

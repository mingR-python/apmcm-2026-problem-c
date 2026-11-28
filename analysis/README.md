# C 题前两问分析

在题目根目录运行：

```bash
uv venv analysis/.venv --python python3
uv pip install --python analysis/.venv/bin/python -r analysis/requirements.txt
analysis/.venv/bin/python analysis/q1_q2.py
```

默认进行 5 次重复分层五折交叉验证、2,000 次传播曲线自助重采样。可用 `--repeats` 和 `--bootstraps` 调整。脚本读取 `date/` 中的原始 CSV，写入 `results/q1_q2/`；中文主报告为 `results/q1_q2/结果说明.md`。

分析以传播文件中相同行号代表对应记录为工作假设；三个指标的缺失位置已逐行核对一致。原始文件没有独立个体或录音编号，重采样区间只能反映这一工作假设下的样本波动。0.5、0.6、0.7 是情景阈值，不是实验证实的听觉识别阈值。

# Version 4.0.0 — 2026-11-29

提交版。相对 3.0.0 **只改摘要与结论的结构，不改任何数值、模型或结论**。英文 26 页（编号 24：正文至参考文献 22 + 附录 2），中文 25 页（编号 23）。

| 文件 | 说明 |
|---|---|
| `paper_en.pdf` | 英文稿，提交用（`Capmcm26312322.pdf`，PDF 内 0 个中文字符 / 0 处下划线） |
| `paper_zh.pdf` | 中文全文版，与英文逐项一致 |
| `source/` | LaTeX 源码（`main.tex` / `main_zh.tex` / `sections/` / `sections_zh/`）、图、脚本 |

## 相对 3.0.0 的改动

**一、摘要改为按问题 1–4 组织**

3.0.0 的摘要按主题分段：声学 / 传播 / 行为 / 保护。4.0.0 改为与题目和正文一致的
**问题 1 → 问题 2 → 问题 3 → 问题 4** 四段，每段以 `Problem N --- ...`（中文：`问题 N——...`）开头，
先回答问题、再给关键数字：

| 问题 | 摘要中给出的核心答案 |
|---|---|
| 问题 1 | 峰值频率是唯一通过 Holm 校正的共有特征（$p=0.013$）；六特征分类器宏 $F_1=0.458$（多数类准确率 0.407，按日期留出 0.363）；加入结构指示后的 0.952 是在复原类别定义，不是声学可分性 |
| 问题 2 | $\tau=0.5$ 时有效距离 84.7 / 144.6 / 169.7 m（跨三档模型族区间 34–89 / 57–151 / 52–185 m），$\tau=0.7$ 时 35.4 / 77.7 / 79.3 m；flat 处处最后；临界包络权重 $w^*=0.49$（two-voice 对 modulated，256 m） |
| 问题 3 | 12.9% → 64.8%，McNemar OR 37.0（95% CI 9.9–311），距离匹配后 13.5，池化 OR 12.4；有效域内叫声类型、群体规模（OR 0.94/只，$p=0.007$）与响应相关，距离与情境无可检出效应；条件中位潜伏期 1.9–3.4 s |
| 问题 4 | $\mathrm{CEI}(d)=F_t(d)P_{\mathrm{recruit},t}(c)$ 是两个必要条件的乘积；情境经 $P_{\mathrm{recruit}}$ 进入并在 $d_0=50$ m 取值；半径 35–85 / 78–145 / 79–170 m；85 m 使三类保真度都 ≥0.50，200 m 保留 0.24 / 0.36 / 0.41；3 dB 噪声拿走 flat 26%、two-voice 17% 半径 |

这样评委先读摘要即可看到"四个问题分别怎么答"，不必在主题段与问题之间做映射。

**二、删除结论 8.1「四问的答案」**

3.0.0 的结论包含 8.1「四问的答案」、8.2「一个总的结论」、8.3「后续工作」。由于新的摘要已经逐问给出答案，8.1 与摘要高度重复，4.0.0 将其整节删除：

- 英文 `sections/conclusion.tex`：删除原 8.1（第 3–43 行）；
- 中文 `sections_zh/conclusion.tex`：删除原 8.1（第 3–29 行）；
- 「一个总的结论」升为 8.1，「后续工作」升为 8.2；
- 英文 8.1 首句由 "The four answers assemble into one statement." 改为 "The four results assemble into one statement."，使指代与保留的内容一致；中文首句自足，未改。

正文其他章节、图表、参考文献、附录均未改动；所有数值与 3.0.0 完全一致。

## 复现

```bash
python source/code/generate.py <path to Problem C date folder>   # Q3/Q4 全部结果表
python source/code/q1_q2.py                                       # Q1/Q2
python source/code/make_figs.py                                   # 图 1–9
cd source && xelatex main.tex && xelatex main.tex                 # 英文
cd source && xelatex main_zh.tex && xelatex main_zh.tex           # 中文
```

依赖：Python 3.13+（numpy、pandas、scipy、statsmodels、lifelines、matplotlib）、XeLaTeX。

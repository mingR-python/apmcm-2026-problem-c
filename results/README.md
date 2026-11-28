# Q3/Q4 修正版结果（按 claude-6b schema）

生成时间：2026-11-26 ｜ 脚本：`generate.py` ｜ 数据：`Data02` + `Data03–11`

## 口径（固定）

- **响应定义**：`ResponseYesNo = HeadsUp ∨ Vocal ∨ Approach`；`VocalYesNo = (VocalNcalls > VocalNcallsBefore)`（净增加）。
- **配对结构**：139 个 expID，每个 1 call + 1 control；GEE 以 expID 为聚类。
- **Q3 第一段**：GEE logistic，`ResponseYesNo ~ CallType(4) + logD + Npenguins + Context`，exchangeable by expID。
- **Q3 第二段**：首响应时间 `min(H/V/A latency)`；仅响应者、对数正态 AFT（= log(T) 的正态 GLM），expID 聚类；9 个 0 s 排除（立即响应）。
- **Q4 CEI**：`CEI(d) = F(d) × P_recruit(d)`；`P_recruit = P(Approach ∨ Vocal)`，GEE 同结构。**不乘 S(context)**（Context 已在 P 内）。
- **F(d)**：三种相关性等权均值；4/8/16/32/64/128/256 m；块 bootstrap（30 块 × 10 行）。
- **有效半径**：相对 κ = 0.5×CEI(50 m)（主）；绝对 0.15/0.20/0.25（对照）。用 4000 点对数网格的“持续穿叉”。
- **期望响应个体数**：`Σ p(n)·n·P_any(n,d)·ρ`；p(n) 为 Data02 的 139 个群体规模经验分布；ρ=1/0.5/0.25。
- **情景**：阈值 0.5→0.6 用 F−0.10 表示；0.5→0.7 用 F−0.20；海况用 P×0.8；噪声 −0.10 与阈值 0.6 等价。

## 文件

| 文件 | 内容 |
|---|---|
| `Q3_配对检验.csv` | 4 个行为的 McNemar b/c、OR、精确 CI、p |
| `Q3_GEE四因素.csv` | GEE_any 与 GEE_recruit 的系数/OR/CI/p |
| `Q3_组合配对检验.csv` | Stuart-Maxwell 与配对置换 |
| `Q3_定义敏感性.csv` | S0–S3 |
| `Q3_AFT.csv` | 条件对数正态 AFT 系数、sigma、n |
| `Q3_预测表_修正.csv` | 9 行表：P_response、中位潜伏期（响应者）、CI、RMST60 |
| `Q4_CEI半径.csv` | 相对/绝对阈值 × empirical/logistic × 三类 |
| `Q4_CEI曲线.csv` | 10 个距离的 CEI + 块 bootstrap 95% |
| `Q4_期望响应个体数_经验分布.csv` | ρ=1/0.5/0.25 |
| `Q4_情景_CEI.csv` | 7 个情景 × 三类 |

## 必须写进论文的限制

1. 300 行传播数据是 30 个 10 行块 × 10 个叫声单元，不是 300 次独立试验；iid CI 会窄约 2.5 倍。
2. 频谱图与幅度谱 r=0.808–0.967，等权 F 存在重复计权；建议同时报 PCA1（≈0.35/0.35/0.30）。
3. 潜伏期没有观察窗列；60 s 是假设，不是记录值；9 个 0 s 是点质量，主分析排除并单独报告。
4. `VocalYesNo` 是净增加；S1–S3 是定义敏感性。
5. Date×CallType 强混杂（V=0.528）；CallType 结论需加 Date 调整敏感性。
6. CEI 的 P_recruit 用 approach∨vocal；若改用 P_any，CEI 会更大、半径更长。
7. tv 的 CEI 半径对模型族敏感：empirical 203.4 m vs logistic 157.8 m；写论文给范围，不要只给 203。
8. Stuart-Maxwell 统计量依赖实现（本脚本 72.91，V2 独立实现 76.88）；配对置换 p=0.0002 是更稳的证据。
9. Q4_CEI曲线 的 low/high 是块 bootstrap 的 2.5/97.5 分位；CEI 在 4–64 m 非单调，别当平滑曲线。
10. Q4_CEI半径 的 logistic_fit 只有点估计（未做 bootstrap CI）；CI 空白是正常的。
11. Q3_配对检验 的“接近”OR=∞（c=0），CSV 中用空白表示；精确 p=2.38e-7，OR 下限=5.75。

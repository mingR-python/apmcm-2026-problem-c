# 推到 GitHub 的操作说明

本目录已经是完整的 git 仓库（已 `git init` + 首次提交），只差推送。

## 当前阻塞

1. `gh` 的令牌失效：`gh auth status` 报 `The token in keyring is invalid`。
2. `github.com` / `api.github.com` 返回 000（DNS 被解析到 57.155.223.240），
   代理端口 127.0.0.1:443 也没在监听。

`codeload.github.com` 能通，说明不是全局断网，是 github.com 本身被拦。

## 网络恢复后，二选一

### 方式 A：gh 命令行（推荐）

```bash
gh auth refresh -h github.com          # 浏览器里点一下授权
cd _paper/release
gh repo create apmcm-2026-problem-c --public --source=. --remote=origin --push \
  --description "2026 APMCM Problem C: African penguin acoustic communication — paper, code and results"
```

### 方式 B：网页建仓 + git push

1. 浏览器打开 https://github.com/new ，仓库名 `apmcm-2026-problem-c`，选 **Public**，不要勾选 README。
2. 然后：

```bash
cd _paper/release
git remote add origin https://github.com/<你的用户名>/apmcm-2026-problem-c.git
git branch -M main
git push -u origin main
```

首次 push 会要求输入用户名和 **Personal Access Token**（Settings → Developer settings →
Personal access tokens → Tokens (classic) → 勾 `repo`）。

## 仓库里有什么

```
README.md            项目说明与主要结果
paper/               LaTeX 源码（英文 + 中文）、9 幅图、3 个脚本
results/             Q1–Q4 的 20 个结果 CSV、队友的 Q1/Q2 结果
analysis/            Q1/Q2 脚本
study/               Q1/Q2 与 Q3/Q4 解法详解（含自检题答案）
docs/                论文 PDF、内部说明 PDF
submit/              按竞赛规范命名的提交包
VERSION              2.0.0
```

## 提交包还需要你补两样

| 项 | 说明 |
|---|---|
| 队号 | 现在文件名是 `Capmcm263XXXXX.pdf`，`XXXXX` 要换成真实队号（13 位里的数字部分，例如 `apmcm26300001` → `Capmcm26300001.pdf`） |
| 控制页签名 | `Capmcm26xxxxxxcns.pdf`，需打印、全体队员签名、扫描。未签名取消全队资格 |

改名后重新生成提交包：

```bash
python _paper/build_release.py     # 改脚本第 12 行的 TEAM 常量
```

# arXiv HEP 每日选题追踪库 (`E:/arxiv-hep-idea`)

本目录用于 **arXiv HEP 每日选题助手** 自动任务（每日北京时间 `09:00`，`Asia/Shanghai`）持久化研究基线、筛选规范、去重候选池与每日简报。

## 目录结构

- `profile.md`：研究能力、工具链与已有工作去重基线（已同步至 2026 年 11–12 月最新稿件）。
- `criteria.md`：arXiv 覆盖规则、全文阅读、查新、可行性与报告规范。
- `ideas.md`：课题候选池（`IDEA-001`, ... 及只读历史去重引用）。
- `run_state.json`：各分类实际公告覆盖日期、已阅 ID 与访问状态记录。
- `daily/YYYY-MM-DD.md`：按 `Asia/Shanghai` 日期命名的每日筛选日报。
- `cache/`：`fetch_arxiv.py` 的抓取与论文全文缓存（可随时覆盖）。
- `scripts/fetch_arxiv.py`：跨平台（Windows / Linux 云端沙盒）纯 Python 3.11 标准库 arXiv / INSPIRE-HEP 抓取与检索工具。
- `AGENTS.md` & `.gitignore`：云端 GitHub 仓库接入时的自动规则与忽略配置。
- `cloud_prompt.md`：Google AI Pro / Antigravity Remote Agents 云端每日自动运行配置指南与即用提示词。
- `cloud_upload_bundle.zip`：用于直接在 Remote Project 中上传的精简打包文件（含规则、基线与抓取脚本）。

## 云端运行（Google AI Pro / Remote Agents）

若每日北京时间 `09:00` 本机不一定开机，可使用个人 Google AI Pro 账号的 **Antigravity Remote Agents**（或备选 Gemini App Scheduled Actions）在云端无人值守运行。详细步骤与三种即用配置见 [cloud_prompt.md](cloud_prompt.md)。

## 只读边界与使用建议

- 原有 `E:\IDEA追踪` 及 E 盘所有已有科研项目目录（如 `E:\ALP_revison`、`E:\ALP_7param`、`E:\ALP_ML`、`E:\SU2quintet`、`E:\PRD_quintet_MAC`、`E:\SU2_submission`、`E:\SU2quintet_AMS`、`E:\sachs-wolfe`、`E:\2611.28630`、`E:\alp-radion` 等）**全部保持只读，不做任何修改**。
- 建议在 Antigravity 中将 `E:\arxiv-hep-idea` 设为当前活跃工作区，以便直接浏览每日报告与候选池。

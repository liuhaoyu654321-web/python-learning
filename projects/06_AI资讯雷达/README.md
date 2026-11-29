# AI 资讯雷达

每天替你扫一遍 AI 圈的资讯（量子位、少数派、Hacker News、Simon Willison 和 GitHub 上新冒出的 Python AI 项目），按"对 AI 实施 / Agent 求职有没有用"打分，只把值得看的整理成一份日报。看过的不会重复推。

## 怎么用

- 双击 `运行雷达.command`，或者在本文件夹里运行 `../../.venv/bin/python radar.py`
- 日报在 `日报/年-月-日.md`，同一天多跑几次会追加在同一个文件里
- 想加或删资讯源、改关键词：只改 `sources.json`，不用动代码

## 升级（都可选）

把 `.env.example` 复制成 `.env`，然后：

1. **填 `LLM_API_KEY`**：改成大模型打分，每条还会附一句"为什么值得看"。比关键词准很多，DeepSeek 一天几分钱。
2. **填 `WEBHOOK_URL`**：日报自动推送到飞书或企业微信群。
   - 飞书：建一个只有你自己的群 → 设置 → 群机器人 → 添加"自定义机器人" → 复制 Webhook 地址。安全设置选"自定义关键词"，填 `雷达`
   - 企业微信：群 → 添加群机器人 → 复制 Webhook 地址

## 数据怎么流动

```
RSS / GitHub API ──requests──▶ 统一成 [{title, link, summary, source}]
        ▼
SQLite radar.db ──去掉看过的链接──▶ 新条目
        ▼
关键词打分（一定会跑）──▶ 有密钥就再交给大模型打分（失败自动退回关键词打分）
        ▼
≥3 分按分类分组 ──▶ 日报 Markdown ──▶ 写入数据库 ──▶ 推送到群（可选）
```

## 和学习路线的对应

| 课程节 | 这个项目里在哪 |
| :--- | :--- |
| 1.5 / 1.6 字典分类、三段式函数 | `score_by_keywords`、`build_report`、`only_new` |
| 2.1 / 2.2 SQLite | `open_db`、`save`、`only_new` 里的 `SELECT` |
| 2.3 requests + 嵌套 JSON | `fetch_feed`、`fetch_github` |
| 2.4 大模型 API + `.env` + 结构化输出 | `ai_review`、`PROMPT` |
| 3.2 异常兜底 | `main` 里的三处 `try/except` |
| 3.5 飞书 / 企微 Webhook | `push` |
| 4.1 评测集 | 下一步：拿 20 条人工打过分的资讯，对比关键词打分和大模型打分的准确率 |

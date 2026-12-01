# 个人记账本 - 变更日志（Log）

- **2026-11-27 15:40｜创建**：新建 `ledger.py`（50 行极简示范版 V1，支持记一笔、按 1 起始编号查看明细、总花销与分类汇总、JSON 自动存盘，已附 `🔴/🟡/🟢` 学习分级注释），同步创建本 `log.md`。

- **2026-12-01 10:23｜创建**：新增 SQLite 示范版 `ledger_db.py`（48 行，涵盖第 2.1 节 `sqlite3.connect`、`CREATE TABLE IF NOT EXISTS`、`INSERT INTO ... VALUES (?, ?, ?, ?)` 与 `commit()` 落盘，并附 `🔴/🟡/🟢` 学习分级注释）。

- **2026-12-01 10:29｜创建**：新增第 2.1 节挖空练习 `practice_1_sqlite_insert.py`（留空 `init_study_db` 建表与 `add_study_log` 参数化写入两个核心函数，附临时数据库自动测试与 `🔴/🟡/🟢` 分级注释）。

- **2026-12-01 10:57｜修改**：用户推进 `practice_1_sqlite_insert.py`（🟡 排错后已写对题 2 `add_study_log` 参数化写入并理解 `?` 占位符，题 1 `init_study_db` 第 25~27 行建表语句待下次补全列间逗号 `,` 后跑通）。

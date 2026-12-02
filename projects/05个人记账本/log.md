# 个人记账本 - 变更日志（Log）

- **2026-11-27 15:40｜创建**：新建 `ledger.py`（50 行极简示范版 V1，支持记一笔、按 1 起始编号查看明细、总花销与分类汇总、JSON 自动存盘，已附 `🔴/🟡/🟢` 学习分级注释），同步创建本 `log.md`。

- **2026-12-01 10:23｜创建**：新增 SQLite 示范版 `ledger_db.py`（48 行，涵盖第 2.1 节 `sqlite3.connect`、`CREATE TABLE IF NOT EXISTS`、`INSERT INTO ... VALUES (?, ?, ?, ?)` 与 `commit()` 落盘，并附 `🔴/🟡/🟢` 学习分级注释）。

- **2026-12-01 10:29｜创建**：新增第 2.1 节挖空练习 `practice_1_sqlite_insert.py`（留空 `init_study_db` 建表与 `add_study_log` 参数化写入两个核心函数，附临时数据库自动测试与 `🔴/🟡/🟢` 分级注释）。

- **2026-12-01 10:57｜修改**：用户推进 `practice_1_sqlite_insert.py`（🟡 排错后已写对题 2 `add_study_log` 参数化写入并理解 `?` 占位符，题 1 `init_study_db` 第 25~27 行建表语句待下次补全列间逗号 `,` 后跑通）。


- **2026-12-01 18:47｜修改**：`practice_1_sqlite_insert.py` 补全建表第 25~27 行列间逗号 `,` 并运行通过全部自动测试（🟡 提示后完成第 2.1 节）。

- **2026-12-01 18:47｜创建**：新增第 2.2 节挖空练习 `practice_2_sqlite_query_update.py`（启用“零分步提示”新练法，顶部附极简 SQLite 速查小抄，留空 `get_logs_by_topic` 与 `update_study_mins` 两题，附自动测试与 `🔴/🟡/🟢` 分级注释）。


- **2026-12-01 19:51｜修改**：用户推进 `practice_2_sqlite_query_update.py`：题 1 `get_logs_by_topic`（🟡 提示后写出）已完成，题 2 `update_study_mins`（👀 看懂参考版）已敲入并理清 `SET ... WHERE ...` 顺序与 `?` 按序传参，余两处小笔误待下次修正并运行验证。


- **2026-12-02 09:09｜创建**：新增第 2.1~2.2 节综合巩固挖空练习 `practice_3_sqlite_drill.py`（个人书单 `books` 场景，零分步提示版，涵盖建表、参数化写入、条件查询、按 `id` 更新 4 个核心函数，附极简小抄、自动测试与 `🔴/🟡/🟢` 分级注释）。


- **2026-12-02 09:58｜修改**：完成 `practice_3_sqlite_drill.py` 全部 4 题（`init_books_db` / `add_book` / `get_books_by_status` / `update_book_status`）并全绿跑通自动测试（🟡 对照小抄改模板 + 排错后完成）；理清数据库函数“前置去空格校验 → SQL 读写 → 末尾 return”三段式以及 `cur.rowcount > 0` 的含义。
# 🟡 挖空练习 1（第 2.1 节）：SQLite 建表与写入（学习打卡库）
# 【看懂优先级】🔴 现在要看懂并亲手写（2.1 核心：connect / 建表 / INSERT / commit）｜🟡 看大意就行｜🟢 现在完全不用管（自动测试外壳）
import os, sqlite3, tempfile


# 🔴 题 1（约 6 行）：连接数据库并创建 study_logs 表
def init_study_db(db_path):
    """连接 db_path 对应的 SQLite 数据库，不存在时自动建表。

    功能要求：
    1. 用 sqlite3.connect(db_path) 连接数据库
    2. 用 CREATE TABLE IF NOT EXISTS study_logs (...) 建表，包含 4 列：
       - id INTEGER PRIMARY KEY AUTOINCREMENT
       - date TEXT
       - topic TEXT
       - mins INTEGER
    3. 调用 conn.commit() 和 conn.close()

    提示：第一次写 SQLite 可以对照 ledger_db.py 里的 init_db() 写法。
    """
    # TODO: 请在这里补全代码（约 6 行，写完删掉下面的 pass）
    conn = sqlite3.connect(db_path)
    conn.execute("""
    create TABLE IF NOT EXISTS study_logs(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       date TEXT,
       topic TEXT,
       mins INTEGER)
       """)
    conn.commit()
    conn.close()


# 🔴 题 2（约 8 行）：校验并向 study_logs 表写入一条打卡记录
def add_study_log(db_path, date, topic, mins):
    """把一条学习打卡记录写入 study_logs 表。

    功能要求：
    1. 先把 topic 去掉首尾空格存回变量（例如 clean_topic = topic.strip()）
    2. 如果 clean_topic 为空 或 mins <= 0，直接 return False（不要写入数据库）
    3. 连接 db_path，用参数化 SQL：
       INSERT INTO study_logs (date, topic, mins) VALUES (?, ?, ?)
       把 (date, clean_topic, mins) 写入数据库
    4. 执行 conn.commit() 和 conn.close()，最后 return True

    输入样例：
    - add_study_log(db, "2026-12-01", " Python ", 45) -> 返回 True（存入 "Python"）
    - add_study_log(db, "2026-12-01", "   ", 30)      -> 返回 False（未写入）
    - add_study_log(db, "2026-12-01", "SQL", 0)       -> 返回 False（未写入）
    """
    # TODO: 请在这里补全代码（约 8 行，写完删掉下面的 pass）
    clean_topic = topic.strip()
    if not clean_topic or mins <= 0:
        return False
    conn = sqlite3.connect(db_path)
    conn.execute("INSERT INTO study_logs (date, topic, mins) VALUES (?, ?, ?)",(date, clean_topic, mins))
    conn.commit()
    conn.close()
    return True


# --- 下方是自动测试外壳，不用修改 ---

# 🟢 不用管：运行本文件会自动用临时数据库检查 2 道题是否全部通过
if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        test_db = os.path.join(td, "test_study.db")

        print("=== 测试题 1：init_study_db ===")
        init_study_db(test_db)
        init_study_db(test_db)  # 重复调用两次，检查 IF NOT EXISTS 是否生效
        assert os.path.exists(test_db), "未生成数据库文件！"
        print("[通过] 题 1 建表成功！")

        print("\n=== 测试题 2：add_study_log ===")
        assert add_study_log(test_db, "2026-12-01", " Python ", 45) is True, "有效记录应返回 True！"
        assert add_study_log(test_db, "2026-12-01", "   ", 30) is False, "空主题应返回 False！"
        assert add_study_log(test_db, "2026-12-01", "SQL", 0) is False, "时长 <= 0 应返回 False！"
        assert add_study_log(test_db, "2026-12-02", "SQLite", 30) is True, "第二条有效记录应返回 True！"

        conn = sqlite3.connect(test_db)
        rows = conn.execute("SELECT id, date, topic, mins FROM study_logs ORDER BY id").fetchall()
        conn.close()
        print("数据库里实际存到的数据：", rows)
        expected = [
            (1, "2026-12-01", "Python", 45),
            (2, "2026-12-02", "SQLite", 30),
        ]
        assert rows == expected, f"期望：{expected}，实际：{rows}（记得检查 commit() 和 .strip() 哦！）"
        print("[通过] 题 2 写入与落盘全部正确！")

    print("\n🎉 太棒了！第 2.1 节 SQLite 建表与写入挖空练习全部通关！")

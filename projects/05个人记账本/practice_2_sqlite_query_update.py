# 🟡 挖空练习 2（第 2.2 节｜新练法：零分步提示）：SQLite 查询与更新
# 【看懂优先级】🔴 现在要看懂并亲手写（2.2 核心：SELECT WHERE / UPDATE / 参数化）｜🟡 看大意就行｜🟢 现在完全不用管（自动测试外壳）
#
# 【SQLite 2.2 极简语法小抄（只给写法，不给做题步骤）】
# 1. 条件查询：rows = conn.execute("SELECT 列1, 列2 FROM 表名 WHERE 条件列 = ? ORDER BY id", (值,)).fetchall()
#    注意：只有 1 个参数时，元组末尾必须带逗号 (值,)
# 2. 修改记录：cur = conn.execute("UPDATE 表名 SET 列名 = ? WHERE id = ?", (新值, 编号))
#    cur.rowcount 表示实际改到了几行（0 表示没找到对应记录）；修改后别忘 conn.commit()
import os, sqlite3, tempfile


# 🔴 题 1（约 6~8 行）：按主题查询打卡记录
def get_logs_by_topic(db_path, topic):
    """表结构：study_logs(id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, topic TEXT, mins INTEGER)

    需求：查询 study_logs 表中指定主题 topic 的所有记录，按 id 从小到大返回 [(date, mins), ...] 列表；
    查不到返回 []。传入的 topic 首尾可能有空格，视为同一主题。

    输入输出样例（假设表内有 (1, "2026-12-01", "Python", 45), (2, "2026-12-01", "SQLite", 30), (3, "2026-12-02", "Python", 60)）：
    - get_logs_by_topic(db, " Python ") -> [("2026-12-01", 45), ("2026-12-02", 60)]
    - get_logs_by_topic(db, "英语")     -> []
    - get_logs_by_topic(db, "   ")      -> []
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    clean_topic = topic.strip()
    if not clean_topic:
        return []
    conn = sqlite3.connect(db_path)
    rows = conn.execute(
        "SELECT date,mins FROM study_logs WHERE topic = ? ORDER BY id",
        (clean_topic,),).fetchall()
    conn.close()
    return rows


# 🔴 题 2（约 7~9 行）：按 id 修改学习时长
def update_study_mins(db_path, log_id, new_mins):
    """表结构：同上 study_logs(id, date, topic, mins)

    需求：把 study_logs 表中指定 id 那条记录的 mins 修改为 new_mins 并返回 True；
    若 new_mins <= 0 或表里没有这条 id，不要修改数据库，直接返回 False。

    输入输出样例：
    - update_study_mins(db, 1, 90)  -> True（id=1 的 mins 变为 90）
    - update_study_mins(db, 1, 0)   -> False（id=1 仍保持 90，不修改）
    - update_study_mins(db, 999, 50)-> False（找不到该 id）
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    if new_mins <= 0:
        return False
    conn = sqlite3.connect(db_path)
    cur = conn.execute(
        "UPDATE study_logs SET mins = ? WHERE id = ?",
        (new_mins,log_id),
    )  
    conn.commit()
    conn.close()
    return cur.rowcount > 0   


# --- 下方是自动测试外壳，不用修改 ---

# 🟢 不用管：自动测试外壳
if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        test_db = os.path.join(td, "test_study.db")
        conn = sqlite3.connect(test_db)
        conn.execute("""CREATE TABLE study_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT, topic TEXT, mins INTEGER)""")
        conn.executemany(
            "INSERT INTO study_logs (date, topic, mins) VALUES (?, ?, ?)",
            [
                ("2026-12-01", "Python", 45),
                ("2026-12-01", "SQLite", 30),
                ("2026-12-02", "Python", 60),
            ],
        )
        conn.commit()
        conn.close()

        print("=== 测试题 1：get_logs_by_topic ===")
        res1 = get_logs_by_topic(test_db, " Python ")
        assert res1 == [("2026-12-01", 45), ("2026-12-02", 60)], f"期望返回两条 Python 记录，实际：{res1}"
        assert get_logs_by_topic(test_db, "英语") == [], "查不到的主题应返回 []"
        assert get_logs_by_topic(test_db, "   ") == [], "空白主题应返回 []"
        print("[通过] 题 1 按主题查询全部正确！")

        print("\n=== 测试题 2：update_study_mins ===")
        assert update_study_mins(test_db, 1, 90) is True, "存在的 id 且 new_mins > 0 应返回 True！"
        assert update_study_mins(test_db, 1, 0) is False, "new_mins == 0 应返回 False！"
        assert update_study_mins(test_db, 1, -10) is False, "new_mins < 0 应返回 False！"
        assert update_study_mins(test_db, 999, 50) is False, "不存在的 id 应返回 False！"

        conn = sqlite3.connect(test_db)
        rows = conn.execute("SELECT id, date, topic, mins FROM study_logs ORDER BY id").fetchall()
        conn.close()
        print("修改后数据库里的全部数据：", rows)
        expected = [
            (1, "2026-12-01", "Python", 90),
            (2, "2026-12-01", "SQLite", 30),
            (3, "2026-12-02", "Python", 60),
        ]
        assert rows == expected, f"期望：{expected}，实际：{rows}（记得检查 commit() 和 WHERE 条件哦！）"
        print("[通过] 题 2 按 id 更新与边界校验全部正确！")

    print("\n🎉 太棒了！第 2.2 节（零分步提示版）SQLite 查询与更新全部通关！")

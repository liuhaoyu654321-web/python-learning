# 🟡 挖空练习 3（第 2.1~2.2 节综合巩固｜零分步提示版）：个人书单管理（SQLite）
# 【看懂优先级】🔴 现在要看懂并亲手写（2.1~2.2 核心：建表 / 写入 / 查询 / 更新）｜🟡 看大意就行｜🟢 现在完全不用管（自动测试外壳）
#
# 【SQLite 2.1~2.2 极简语法小抄（只给写法，不给做题步骤）】
# 1. 建表：conn.execute("CREATE TABLE IF NOT EXISTS 表名 (id INTEGER PRIMARY KEY AUTOINCREMENT, 列1 TEXT, 列2 INTEGER)")
#    注意：列与列之间必须用英文逗号 `,` 隔开
# 2. 写入：conn.execute("INSERT INTO 表名 (列1, 列2) VALUES (?, ?)", (值1, 值2)) + conn.commit()
# 3. 查询：rows = conn.execute("SELECT 列1, 列2 FROM 表名 WHERE 条件列 = ? ORDER BY id", (值,)).fetchall()
#    注意：只有 1 个参数时，元组末尾必须带逗号 (值,)
# 4. 更新：cur = conn.execute("UPDATE 表名 SET 要改的列 = ? WHERE id = ?", (新值, 编号)) + conn.commit()
#    注意：cur.rowcount > 0 表示实际改到了记录
import os, sqlite3, tempfile


# 🔴 题 1：初始化书单数据库与 books 表
def init_books_db(db_path):
    """需求：在 db_path 对应的数据库中创建 books 表（若不存在），包含 4 列：
    - id INTEGER PRIMARY KEY AUTOINCREMENT
    - title TEXT
    - status TEXT
    - pages INTEGER

    输入输出样例：
    - init_books_db(db_path) -> None（重复调用不报错，且数据库中存在 books 表）
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    conn = sqlite3.connect(db_path)
    cur = conn.execute("CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, status TEXT,pages INTEGER)")
    conn.commit()
    conn.close()


# 🔴 题 2：新增一本图书记录
def add_book(db_path, title, status, pages):
    """表结构：books(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, status TEXT, pages INTEGER)

    需求：把一本书写入 books 表并返回 True（title 和 status 需去掉首尾空格后存入）。
    若 title 或 status 去掉首尾空格后为空，或 pages <= 0，不要写入数据库，直接返回 False。

    输入输出样例：
    - add_book(db, " Python入门 ", " 在读 ", 280) -> True（存入 "Python入门" / "在读" / 280）
    - add_book(db, "   ", "在读", 100)            -> False（不写入数据库）
    - add_book(db, "好书", "  ", 100)             -> False（不写入数据库）
    - add_book(db, "好书", "在读", 0)             -> False（不写入数据库）
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    clean_title = title.strip()
    clean_status = status.strip()
    if not clean_title or not clean_status or pages <= 0:
        return False
    conn = sqlite3.connect(db_path)
    cur = conn.execute("INSERT INTO books (title, status,pages) VALUES (?, ?, ?)", (clean_title, clean_status,pages)) 
    conn.commit()
    conn.close()
    return True

# 🔴 题 3：按阅读状态查询图书
def get_books_by_status(db_path, status):
    """表结构：同上 books(id, title, status, pages)

    需求：按阅读状态 status（去掉首尾空格）查询 books 表，按 id 从小到大返回 [(title, pages), ...] 列表；
    若 status 去掉首尾空格后为空，或查不到记录，返回 []。

    输入输出样例（假设表内已有 Python入门(在读, 280)、SQLite手册(想读, 150)、算法图解(在读, 200)）：
    - get_books_by_status(db, " 在读 ") -> [("Python入门", 280), ("算法图解", 200)]
    - get_books_by_status(db, "已读")   -> []
    - get_books_by_status(db, "   ")    -> []
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    clean_status = status.strip()
    if not clean_status:
        return []
    conn = sqlite3.connect(db_path)
    cur = conn.execute("SELECT title, pages FROM books WHERE status = ? ORDER BY id", (clean_status,)).fetchall()
    conn.close()
    return cur
# 🔴 题 4：按 id 修改图书阅读状态
def update_book_status(db_path, book_id, new_status):
    """表结构：同上 books(id, title, status, pages)

    需求：把 books 表中指定 id 的 status 修改为去掉首尾空格后的 new_status 并返回 True；
    若 new_status 去掉首尾空格后为空，或表里没有该 id，不要修改数据库，直接返回 False。

    输入输出样例：
    - update_book_status(db, 1, " 已读 ") -> True（id=1 的 status 变为 "已读"）
    - update_book_status(db, 1, "   ")    -> False（不修改数据库）
    - update_book_status(db, 999, "已读") -> False（找不到该 id）
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    status = new_status.strip()
    if not status:
        return False
    conn = sqlite3.connect(db_path)
    cur = conn.execute("UPDATE books SET status = ? WHERE id = ?", (status, book_id))
    conn.commit()
    conn.close()
    return cur.rowcount > 0
# --- 下方是自动测试外壳，不用修改 ---

# 🟢 不用管：自动测试外壳
if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        test_db = os.path.join(td, "test_books.db")

        print("=== 测试题 1：init_books_db ===")
        init_books_db(test_db)
        init_books_db(test_db)
        conn = sqlite3.connect(test_db)
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='books'"
        ).fetchall()
        conn.close()
        assert tables == [("books",)], f"期望存在 books 表，实际：{tables}"
        print("[通过] 题 1 建表与重复调用全部正确！")

        print("\n=== 测试题 2：add_book ===")
        assert add_book(test_db, " Python入门 ", " 在读 ", 280) is True
        assert add_book(test_db, "SQLite手册", "想读", 150) is True
        assert add_book(test_db, "算法图解", "在读", 200) is True
        assert add_book(test_db, "   ", "在读", 100) is False
        assert add_book(test_db, "好书", "  ", 100) is False
        assert add_book(test_db, "好书", "在读", 0) is False
        assert add_book(test_db, "好书", "在读", -5) is False

        conn = sqlite3.connect(test_db)
        all_rows = conn.execute(
            "SELECT id, title, status, pages FROM books ORDER BY id"
        ).fetchall()
        conn.close()
        expected_rows = [
            (1, "Python入门", "在读", 280),
            (2, "SQLite手册", "想读", 150),
            (3, "算法图解", "在读", 200),
        ]
        assert all_rows == expected_rows, f"期望：{expected_rows}，实际：{all_rows}"
        print("[通过] 题 2 新增图书与边界校验全部正确！")

        print("\n=== 测试题 3：get_books_by_status ===")
        res3 = get_books_by_status(test_db, " 在读 ")
        assert res3 == [("Python入门", 280), ("算法图解", 200)], f"实际：{res3}"
        assert get_books_by_status(test_db, "已读") == []
        assert get_books_by_status(test_db, "   ") == []
        print("[通过] 题 3 按状态查询全部正确！")

        print("\n=== 测试题 4：update_book_status ===")
        assert update_book_status(test_db, 1, " 已读 ") is True
        assert update_book_status(test_db, 1, "   ") is False
        assert update_book_status(test_db, 999, "已读") is False

        conn = sqlite3.connect(test_db)
        updated_rows = conn.execute(
            "SELECT id, title, status, pages FROM books ORDER BY id"
        ).fetchall()
        conn.close()
        expected_updated = [
            (1, "Python入门", "已读", 280),
            (2, "SQLite手册", "想读", 150),
            (3, "算法图解", "在读", 200),
        ]
        assert updated_rows == expected_updated, f"期望：{expected_updated}，实际：{updated_rows}"
        print("[通过] 题 4 按 id 更新状态与边界校验全部正确！")

    print("\n🎉 太棒了！第 2.1~2.2 节综合巩固全部通关！")

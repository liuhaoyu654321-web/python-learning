# 个人记账本 V2（SQLite 数据库版：建表与写入示范，第 2.1 节）
# 【看懂优先级】🔴 现在要看懂｜🟡 看大意就行｜🟢 现在完全不用管
import os, sqlite3
from datetime import datetime
DB_FILE = os.path.join(os.path.dirname(__file__), "ledger.db")  # 🟢 数据库文件路径
# 🔴 现在要看懂：连接数据库，不存在就建表（定好 id/date/category/note/amount 5 列）
def init_db():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""CREATE TABLE IF NOT EXISTS bills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT, category TEXT, note TEXT, amount REAL)""")
    conn.commit()  # 🔴 提交保存（就像按 Ctrl+S）
    conn.close()
# 🔴 现在要看懂：往 bills 表插入一行账单（4 个 ? 按顺序对应后面元组里的值）
def add_bill(date, category, note, amount):
    conn = sqlite3.connect(DB_FILE)
    conn.execute(
        "INSERT INTO bills (date, category, note, amount) VALUES (?, ?, ?, ?)",
        (date, category, note, amount))
    conn.commit()
    conn.close()
# 🟡 看大意就行：查出全部账单并打印（第 2.2 节再细讲查询）
def show_bills():
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute("SELECT id, date, category, note, amount FROM bills").fetchall()
    conn.close()
    for r in rows:
        print(f"#{r[0]} [{r[1]}] {r[2]} - {r[3]}：{r[4]}元")
# 🟡 看大意就行：主菜单（1 记一笔 / 2 看全部 / q 退出）
def main():
    init_db()
    while True:
        cmd = input("\n=== 记账本(SQLite版) ===\n1.记一笔  2.看全部  q.退出\n请选择: ").strip().lower()
        if cmd == "q":
            break
        if cmd == "1":
            cat = input("分类（回车默认 餐饮）: ").strip() or "餐饮"
            note = input("备注（如 午饭拉面）: ").strip() or "未填"
            amt = input("金额（数字）: ").strip()
            if not amt.replace(".", "", 1).isdigit():
                print("金额请输入数字哦。")
                continue
            add_bill(datetime.now().strftime("%Y-%m-%d"), cat, note, float(amt))
            print("已写入数据库！")
        elif cmd == "2":
            show_bills()
if __name__ == "__main__":  # 🟢 Python 固定启动入口
    main()

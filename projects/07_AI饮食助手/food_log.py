# 🟡 主线项目 V1（第 2.1~2.2 节 SQLite 挖空版｜零分步提示）：AI 饮食助手（food-log）
# 【看懂优先级】🔴 现在要看懂并亲手写（SQLite 建表/写入/查询）｜🟡 看大意就行（终端显示与菜单）｜🟢 现在完全不用管（路径与入口套话）
#
# 【SQLite 极简语法速查表（写完记得把中文替换成真实表名/列名！）】
# 1. 建表：CREATE TABLE IF NOT EXISTS 表名 (id INTEGER PRIMARY KEY AUTOINCREMENT, 列1 TEXT, 列2 INTEGER)
# 2. 写入：INSERT INTO 表名 (列1, 列2) VALUES (?, ?)   + conn.commit()
# 3. 查询：SELECT 列1, 列2 FROM 表名 WHERE 条件列 = ? ORDER BY id   （单参数元组别漏逗号 (值,)，配套 .fetchall()）

import os
import sqlite3
from datetime import date

# 🟢 不用管：把数据库文件固定存在当前项目文件夹下（已被 .gitignore 忽略，不会推到 GitHub）
DB_PATH = os.path.join(os.path.dirname(__file__), "food_log.db")


# 🔴 核心函数 1：初始化数据库与 meals 表
def init_db(db_path):
    """需求：在 db_path 对应的数据库中确保存在 meals 表，包含 6 列：
      - id INTEGER PRIMARY KEY AUTOINCREMENT
      - meal_date TEXT（日期，如 "2026-12-03"）
      - meal_type TEXT（餐次，如 "早餐" / "午餐" / "晚餐" / "加餐"）
      - food TEXT（食物描述）
      - calories INTEGER（热量 kcal）
      - protein INTEGER（蛋白质 g）
    输入输出样例：init_db(db_path) -> None（重复调用不报错）
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    conn = sqlite3.connect(db_path)
    cur = conn.execute("CREATE TABLE IF NOT EXISTS meals (id INTEGER PRIMARY KEY AUTOINCREMENT, meal_date TEXT, meal_type TEXT,food TEXT,calories INTEGER,protein INTEGER)")
    conn.commit()
    conn.close()



# 🔴 核心函数 2：新增一顿饮食记录
def add_meal(db_path, meal_date, meal_type, food, calories, protein):
    """需求：去掉 meal_date / meal_type / food 首尾空格后写入 meals 表并返回 True；
    若三者任一去空后为空，或 calories < 0，或 protein < 0，不写入数据库，直接返回 False。
    输入输出样例：
      - add_meal(db, " 2026-12-03 ", " 午餐 ", " 鸡胸肉+米饭 ", 520, 42) -> True
      - add_meal(db, "2026-12-03", "  ", "苹果", 80, 0)                  -> False
      - add_meal(db, "2026-12-03", "加餐", "蛋白粉", -10, 24)             -> False
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    if not meal_date.strip() or not meal_type.strip() or not food.strip() or calories < 0 or protein < 0:
        return False
    date = meal_date.strip()
    type = meal_type.strip()
    f = food.strip()
    conn = sqlite3.connect(db_path)    
    cur = conn.execute("INSERT INTO meals (meal_date, meal_type,food,calories,protein) VALUES (?, ?, ?, ?, ?)",(date,type,f,calories, protein))
    conn.commit()
    conn.close()
    return True
# 🔴 核心函数 3：按日期查询当天所有饮食记录
def get_meals_by_date(db_path, meal_date):
    """需求：按日期 meal_date（去掉首尾空格）查询 meals 表，
    按 id 从小到大返回 [(id, meal_type, food, calories, protein), ...]；
    若 meal_date 去空后为空或查不到记录，返回 []。
    输入输出样例：
      - get_meals_by_date(db, " 2026-12-03 ") -> [(1, "午餐", "鸡胸肉+米饭", 520, 42)]
      - get_meals_by_date(db, "   ")          -> []
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    if not meal_date.strip():
        return []
    clean_date = meal_date.strip()
    conn = sqlite3.connect(db_path)
    cur = conn.execute("SELECT id, meal_type, food, calories, protein FROM meals WHERE meal_date = ? ORDER BY id", (clean_date,)).fetchall()
    conn.close()
    return cur
# 🟡 看大意就行：打印某一天的饮食清单，并汇总总热量与总蛋白质
def show_day(db_path, day):
    rows = get_meals_by_date(db_path, day)
    if not rows:
        print(f"\n[{day}] 还没有饮食记录。")
        return
    total_cal, total_pro = 0, 0
    print(f"\n=== {day} 饮食记录 ===")
    for mid, mtype, food, cal, pro in rows:
        print(f"#{mid} [{mtype}] {food} | {cal} kcal | 蛋白 {pro}g")
        total_cal += cal
        total_pro += pro
    print(f"合计：{total_cal} kcal｜蛋白质 {total_pro}g")


# 🟡 看大意就行：极简命令行菜单（填完上面 3 个函数就能直接运行记餐）
def main():
    init_db(DB_PATH)
    today = date.today().isoformat()
    while True:
        cmd = input("\n[1] 记一顿  [2] 看今天汇总  [q] 退出：").strip().lower()
        if cmd == "1":
            mtype = input("餐次（早/午/晚/加餐）：")
            food = input("吃了啥：")
            cal = int(input("热量(kcal，填整数)：").strip() or "0")
            pro = int(input("蛋白质(g，填整数)：").strip() or "0")
            ok = add_meal(DB_PATH, today, mtype, food, cal, pro)
            print("已保存！" if ok else "输入不合法，未保存。")
        elif cmd == "2":
            show_day(DB_PATH, today)
        elif cmd == "q":
            break


# 🟢 不用管：直接运行本文件时启动菜单
if __name__ == "__main__":
    main()

"""
====================================================================
2026-12-03 第 2.1~2.2 节 SQLite 闭卷小测（零分步提示版）
====================================================================
【本次定位】第 2.1~2.2 节（SQLite 建表、写入、查询、更新）独立验收（≥ 85 分即 2.1~2.2 正式升级为 ✅ 已通关）
【试卷难度】基础 → 适中
【满分与时间】满分 100 分｜共 4 题｜建议用时 20 分钟
【作答纪律】
  1. 闭卷独立完成，不翻看旧项目代码或笔记；
  2. 第 1 题请在 `# 错误 1：` ~ `# 错误 4：` 后写明【行号 / 错在哪 / 怎么改】；
  3. 第 2~4 题请在 `# TODO: 请在此作答` 下方独立拆步骤实现（写完可删掉 `pass`）；
  4. 交卷前务必自查 30 秒：拼写与逗号、问号与元组顺序、commit、return 收尾；
  5. 卡住可向老师要提示，按阶梯扣分（1 级扣 20%，2 级扣 40%，3~4 级不计独立得分）；
  6. 做完后直接回复“交卷”，由老师运行验证并逐题批改记分。

【SQLite 极简语法速查表（仅语法格式，不给做题步骤）】
  - 连接/提交/关闭：conn = sqlite3.connect(db_path) / conn.commit() / conn.close()
  - 建表：CREATE TABLE IF NOT EXISTS 表名 (id INTEGER PRIMARY KEY AUTOINCREMENT, 列1 TEXT, 列2 INTEGER)
  - 写入：INSERT INTO 表名 (列1, 列2) VALUES (?, ?)
  - 查询：SELECT 列1, 列2 FROM 表名 WHERE 条件列 = ? ORDER BY id   （配套 .fetchall()）
  - 更新：UPDATE 表名 SET 要改的列 = ? WHERE id = ?   （配套 cur.rowcount）
====================================================================
"""

import sqlite3


# ====================================================================
# 第 1 题（20 分｜读代码找 Bug，共 4 处，每处 5 分）
# 考察点：建表逗号、commit 落盘、单元素元组末尾逗号、UPDATE 参数顺序
#
# 下方两段代码分别用于：
#   (1) 建表并插入一条习惯打卡记录，再按习惯名查询 [(id, mins), ...]；
#   (2) 按 id 更新某条记录的打卡分钟数，返回是否更新成功。
# 请找出代码中的 4 处错误，在下方 "# 作答：" 处写明【行号 / 错在哪 / 怎么改】（无需运行）。
#
#   1  def add_and_query(db_path, name, mins):
#   2      conn = sqlite3.connect(db_path)
#   3      conn.execute("CREATE TABLE IF NOT EXISTS habits (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT mins INTEGER)")
#   4      conn.execute("INSERT INTO habits (name, mins) VALUES (?, ?)", (name, mins))
#   5      rows = conn.execute("SELECT id, mins FROM habits WHERE name = ?", (name)).fetchall()
#   6      conn.close()
#   7      return rows
#   8
#   9  def update_habit_mins(db_path, habit_id, new_mins):
#  10      conn = sqlite3.connect(db_path)
#  11      cur = conn.execute("UPDATE habits SET mins = ? WHERE id = ?", (habit_id, new_mins))
#  12      conn.commit()
#  13      conn.close()
#  14      return cur.rowcount > 0
#
# 作答：
# 错误 1：53，name TEXT，后面应该加逗号。conn.execute("CREATE TABLE IF NOT EXISTS habits (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, mins INTEGER)")
# 错误 2：第 5 行单元素元组 (name) 漏了末尾逗号，必须是 (name,)
# 错误 3：42,前面应该加conn.commit()
# 错误 4：第 11 行 SET mins = ? WHERE id = ? 参数写反了，应该是 (new_mins, habit_id)
# ====================================================================


# ====================================================================
# 第 2 题（25 分｜核心函数手写：建表 + 新增健身记录）
# 考察点：前置校验、CREATE TABLE IF NOT EXISTS、INSERT 三处一致、commit 与返回值
#
# 需求：
#   在 db_path 对应的数据库中确保存在 workouts 表，包含 4 列：
#     - id INTEGER PRIMARY KEY AUTOINCREMENT
#     - exercise TEXT
#     - sets INTEGER
#     - reps INTEGER
#   将一条健身记录写入 workouts 表并返回 True（exercise 需去掉首尾空格后存入）。
#   若 exercise 去掉首尾空格后为空，或 sets <= 0，或 reps <= 0，
#   不要写入数据库，直接返回 False。
#
# 输入输出样例：
#   - add_workout(db, " 深蹲 ", 4, 10) -> True（表中写入 "深蹲", 4, 10）
#   - add_workout(db, "   ", 4, 10)    -> False（不写入数据库）
#   - add_workout(db, "卧推", 0, 8)    -> False（不写入数据库）
#   - add_workout(db, "引体", 3, -2)   -> False（不写入数据库）
# ====================================================================
def add_workout(db_path, exercise, sets, reps):
    # TODO: 请在此作答
    if not exercise.strip() or sets <= 0 or reps <= 0:
      return False
    e = exercise.strip()  
    conn = sqlite3.connect(db_path)
    cur = conn.execute("CREATE TABLE IF NOT EXISTS workouts(id INTEGER PRIMARY KEY AUTOINCREMENT,exercise TEXT,sets INTEGER,reps INTEGER)")  
    cur = conn.execute("INSERT INTO workouts(exercise,sets,reps)VALUES (?, ?, ?)",(e,sets, reps))
    conn.commit()
    conn.close()
    return True

# ====================================================================
# 第 3 题（25 分｜核心函数手写：按动作名查询健身记录）
# 考察点：前置去空校验、SELECT ... WHERE ... ORDER BY、单元素元组逗号、.fetchall()
#
# 表结构同第 2 题：workouts(id, exercise, sets, reps)
#
# 需求：
#   按动作名 exercise（去掉首尾空格）查询 workouts 表，
#   按 id 从小到大返回 [(id, sets, reps), ...] 列表；
#   若 exercise 去掉首尾空格后为空，或表里查不到记录，返回 []。
#
# 输入输出样例（假设表内已有 1:深蹲(4,10)、2:卧推(3,8)、3:深蹲(5,5)）：
#   - get_workouts_by_exercise(db, " 深蹲 ") -> [(1, 4, 10), (3, 5, 5)]
#   - get_workouts_by_exercise(db, "硬拉")   -> []
#   - get_workouts_by_exercise(db, "   ")    -> []
# ====================================================================
def get_workouts_by_exercise(db_path, exercise):
    # TODO: 请在此作答
    if not exercise.strip() :
      return []
    conn = sqlite3.connect(db_path)
    e = exercise.strip()
    cur = conn.execute("SELECT id, sets, reps FROM workouts WHERE exercise = ? ORDER BY id",(e,)).fetchall()
    conn.close()
    return cur

# ====================================================================
# 第 4 题（30 分｜核心函数手写：按 id 更新训练组数）
# 考察点：数值校验、UPDATE ... SET ... WHERE 参数顺序、commit、cur.rowcount > 0
#
# 表结构同第 2 题：workouts(id, exercise, sets, reps)
#
# 需求：
#   把 workouts 表中指定 id（workout_id）的 sets 修改为 new_sets 并返回 True；
#   若 new_sets <= 0，或表里不存在该 workout_id，不要修改数据库，直接返回 False。
#
# 输入输出样例（接第 3 题表内数据）：
#   - update_workout_sets(db, 1, 6)   -> True（id=1 的 sets 变为 6）
#   - update_workout_sets(db, 1, 0)   -> False（不修改数据库）
#   - update_workout_sets(db, 999, 5) -> False（找不到该 id）
# ====================================================================
def update_workout_sets(db_path, workout_id, new_sets):
    # TODO: 请在此作答
    if new_sets <= 0 or  not workout_id:
      return False
    conn = sqlite3.connect(db_path)  
    cur = conn.execute("UPDATE workouts SET sets= ? WHERE id = ?",(new_sets,workout_id))
    conn.commit()
    conn.close()
    return cur.rowcount > 0
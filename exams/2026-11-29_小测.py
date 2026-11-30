"""
====================================================================
2026-11-29 Python 专项小测（第 1 章毕业通关补测｜闭卷）
====================================================================
【本次定位】第 1.4 节通关验收 + 第 1 章毕业防回潮（≥ 85 分毕业进第 2 章 SQLite）
【试卷难度】适中
【满分与时间】满分 100 分｜共 4 题｜建议用时 15~25 分钟
【作答纪律】
  1. 闭卷独立完成，不翻看旧项目代码或笔记；
  2. 第 1 题请在 `# 错误 1：` ~ `# 错误 4：` 后用大白话写明【行号 / 错在哪 / 怎么改】；
  3. 第 2~4 题请在函数体 `# TODO: 请在此作答` 下方补全代码（写完可删掉 `pass`）；
  4. 卡住可以向老师要提示，但会按提示阶梯酌情扣分（1 级扣 20%，2 级扣 40%，3~4 级不计独立得分）；
  5. 做完后直接回复“交卷”，由老师运行验证并逐题批改记分。
====================================================================
"""

import json


# ====================================================================
# 第 1 题（20 分｜读代码找 Bug，共 4 处，每处 5 分）
# 考察点：容器类型 [] vs {}、列表不误用 .split()、return 位置、range(len(...) - 1) 防越界
#
# 下面函数想实现：把原始歌名列表 raw_titles（注意：raw_titles 已经是列表，
# 例如 [" 晴天 ", "", "夜曲", "夜曲"]）去空清洗后，统计相邻两首同名歌曲出现的次数并返回。
# 请找出代码中的 4 处错误，在下方 "# 作答：" 处写明【行号 / 错在哪 / 怎么改】（无需运行）。
#
#   1  def count_adjacent_same(raw_titles):
#   2      clean = {}
#   3      for title in raw_titles.split("\n"):
#   4          if title.strip():
#   5              clean.append(title.strip())
#   6      return clean
#   7      count = 0
#   8      for i in range(len(clean)):
#   9          if clean[i] == clean[i + 1]:
#  10              count += 1
#  11      return count
#
# 作答：
# 错误 1：29，应该用方括号，clean = []
# 错误 2：30,Split里面没有东西。for title in raw_titles:
# 错误 3：33,不要return clean，直接删掉。
# 错误 4：35 ,应该减一,for i in range(len(clean) - 1):
# ====================================================================


# ====================================================================
# 第 2 题（25 分｜核心函数手写：按 1 起始编号校验并删除元素）
# 考察点：1.2 输入校验、1.3 .pop() 删除、1.4 [i - 1] 下标定位
#
# 要求：去掉 raw_num 首尾空格；若为纯数字且整数值在 1 到 len(players) 之间，
#       用 .pop(...) 从 players 中删除并返回对应玩家名；
#       否则返回 None，且不要修改原列表 players。
#
# 输入输出样例：
# - players = ["张三", "李四", "王五"]
#   pop_player_by_num(players, " 3 ") -> 返回 "王五"，此时 players 变为 ["张三", "李四"]
# - pop_player_by_num(players, "0")   -> 返回 None，players 不变
# - pop_player_by_num(players, "abc") -> 返回 None，players 不变
# ====================================================================
def pop_player_by_num(players, raw_num):
    # TODO: 请在此作答
    nums = raw_num.strip()
    if nums.isdigit() and 1 <= int(nums) <= len(players):
        return players.pop(int(nums) - 1)
    return None          



# ====================================================================
# 第 3 题（25 分｜核心函数手写：相邻下标差值筛选与 1 起始天数格式化）
# 考察点：1.1 f-string、1.3 .append()、1.4 range(len(...) - 1) 相邻比较与下标换算
#
# 要求：给定每天花销的整数列表 costs 和门槛整数 min_jump，用下标循环比较相邻两天；
#       若「后一天减前一天」的差值 diff = costs[i + 1] - costs[i] 满足 diff >= min_jump，
#       就把 f"第{i + 1}天->第{i + 2}天: +{diff}" 追加进结果列表并返回
#       （少于 2 天或无符合项时返回 []）。
#
# 输入输出样例：
# - find_big_jumps([20, 35, 30, 55], 15) -> ["第1天->第2天: +15", "第3天->第4天: +25"]
# - find_big_jumps([10], 5) -> []
# - find_big_jumps([], 5)   -> []
# ====================================================================
def find_big_jumps(costs, min_jump):
    # TODO: 请在此作答
    cost = []
    for i in range(len(costs) - 1):
        diff = costs[i+1] - costs[i]
        if diff >= min_jump:
            cost.append(f"第{i + 1}天->第{i + 2}天: +{diff}")
    return cost        



# ====================================================================
# 第 4 题（30 分｜综合实战手写：清洗去空 + 条件筛选 + 字典分类累加 + JSON 存盘）
# 考察点：1.5 字典 {} 与 .get(k, 0) 分类累加、写死键名引号 vs 变量键名、
#         1.6 return 位置、1.7 with open(..., "w", encoding="utf-8") + json.dump
#
# 要求：遍历点餐记录列表 orders（每项格式如 {"shop": " 兰州拉面 ", "price": 22}），依次完成：
#   1. 创建空字典 summary；
#   2. 取出每条记录的 "shop" 并去掉首尾空格；
#   3. 若店名非空 且 "price" >= min_price，按清洗后的店名累加总消费金额到 summary；
#   4. 循环结束后，将 summary 用 UTF-8 编码、ensure_ascii=False、indent=2 写入 filepath 对应的 JSON 文件；
#   5. 返回 summary（若无符合条件的记录，返回 {} 并写入 {}）。
#
# 输入输出样例：
# - orders = [
#       {"shop": " 兰州拉面 ", "price": 22},
#       {"shop": "   ", "price": 30},
#       {"shop": "沙县小吃", "price": 12},
#       {"shop": "兰州拉面", "price": 18},
#       {"shop": "沙县小吃", "price": 20},
#   ]
#   summarize_and_save_orders(orders, 15, "order_summary.json")
#   -> 返回：{"兰州拉面": 40, "沙县小吃": 20}
#   -> 同时 order_summary.json 里保存了上述 summary 字典内容
# ====================================================================
def summarize_and_save_orders(orders, min_price, filepath):
    # TODO: 请在此作答
    summary = {}
    for order in orders:
        s = order["shop"].strip()
        if s.strip() and order["price"] >= min_price:
            summary[s] = summary.get(s,0) + order["price"]
    with open(filepath,"w",encoding="utf-8")as f:
        json.dump(summary,f,ensure_ascii= False,indent= 2)
    return summary           


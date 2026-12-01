"""
====================================================================
2026-11-30 第 1 章全知识点毕业大测（闭卷）
====================================================================
【本次定位】全覆盖第 1 章 1.1~1.8 全部 8 节核心能力（≥ 85 分即第 1 章 8/8 正式毕业，进第 2 章 SQLite）
【试卷难度】适中偏实战
【满分与时间】满分 100 分｜共 7 题｜建议用时 40~55 分钟
【作答纪律】
  1. 闭卷独立完成，不翻看旧项目代码或笔记；
  2. 第 1 题请在 `# 错误 1：` ~ `# 错误 4：` 后用大白话写明【行号 / 错在哪 / 怎么改】；
  3. 第 2 题请直接修改函数里的 3 个 Bug，使其满足全部样例；
  4. 第 3~7 题请在函数体 `# TODO: 请在此作答` 下方补全代码（写完可删掉 `pass`）；
  5. 卡住可以向老师要提示，但会按提示阶梯酌情扣分（1 级扣 20%，2 级扣 40%，3~4 级不计独立得分）；
  6. 做完后直接回复“交卷”，由老师运行验证并逐题批改记分。
====================================================================
"""

import json


# ====================================================================
# 第 1 题（12 分｜读代码找 Bug，共 4 处，每处 3 分）
# 考察点：列表不误用 .split()、方法不漏 ()、字典写死键名引号、open() 写入模式 "w"
#
# 下面函数想实现：原始打卡记录列表 raw_logs（注意：raw_logs 已经是列表，
# 每项如 {"tag": " 运动 ", "mins": 30}），去空清洗后按 "tag" 统计累计分钟数，
# 写入 filepath 对应的 JSON 文件并返回字典。
# 请找出代码中的 4 处错误，在下方 "# 作答：" 处写明【行号 / 错在哪 / 怎么改】（无需运行）。
#
#   1  def save_tag_minutes(raw_logs, filepath):
#   2      totals = {}
#   3      for log in raw_logs.split("\n"):
#   4          tag = log["tag"].strip
#   5          if tag:
#   6              totals[tag] = totals.get(tag, 0) + log[mins]
#   7      with open(filepath, encoding="utf-8") as f:
#   8          json.dump(totals, f, ensure_ascii=False, indent=2)
#   9      return totals
#
# 作答：
# 错误 1：32，直接删掉.split(),for log in raw_logs：
# 错误 2：33，tag = log["tag"].strip()
# 错误 3：35,totals[tag] = totals.get(tag, 0) + log["mins"]
# 错误 4：open(filepath, encoding="utf-8") 漏了写入模式 "w"
# ====================================================================


# ====================================================================
# 第 2 题（12 分｜改 Bug 实战，共 3 处，每处 4 分）
# 考察点：1.2 or 字符串默认值、1.2 .isdigit() 括号、1.4 1 起始编号转 [i - 1] 下标
#
# 场景：用户按屏幕上看到的 1、2、3 编号选择菜单菜品（允许前后空格）；
#       若用户直接回车（输入为空或纯空格），则默认选择第 1 项（"1"）。
#       输入合法则返回对应菜名；不合法（如 "0"、"9"、"abc"）返回 None。
# 下面函数里埋了 3 个 Bug，请直接修改函数代码使其满足上述要求。
#
# 输入输出样例：
# - pick_dish(["宫保鸡丁", "鱼香肉丝", "麻婆豆腐"], "")      -> "宫保鸡丁"
# - pick_dish(["宫保鸡丁", "鱼香肉丝", "麻婆豆腐"], " 2 ")   -> "鱼香肉丝"
# - pick_dish(["宫保鸡丁", "鱼香肉丝", "麻婆豆腐"], "3")     -> "麻婆豆腐"
# - pick_dish(["宫保鸡丁", "鱼香肉丝", "麻婆豆腐"], "0")     -> None
# - pick_dish(["宫保鸡丁", "鱼香肉丝", "麻婆豆腐"], "abc")   -> None
# ====================================================================
def pick_dish(menu, raw_choice):
    choice = raw_choice.strip() or "1"
    if choice.isdigit() and 1 <= int(choice) <= len(menu):
        return menu[int(choice) - 1]
    return None


# ====================================================================
# 第 3 题（14 分｜核心函数手写：1 起始编号校验 + .pop() 删除并返回）
# 考察点：1.2 输入校验、1.3 .pop()、1.4 [i - 1]、1.6 单输入不套 for 与返回值
#
# 要求：raw_num 是单个编号字符串（从 1 开始）；去掉首尾空格后，
#       若为纯数字且整数值在 1 到 len(playlist) 之间，用 .pop(...) 删除并返回该歌名；
#       否则返回 None，且不要修改原列表 playlist。
#
# 输入输出样例：
# - playlist = ["晴天", "七里香", "稻香"]
#   remove_song_by_num(playlist, " 2 ") -> 返回 "七里香"，此时 playlist 变为 ["晴天", "稻香"]
# - remove_song_by_num(playlist, "0")   -> 返回 None，playlist 不变
# - remove_song_by_num(playlist, "abc") -> 返回 None，playlist 不变
# ====================================================================
def remove_song_by_num(playlist, raw_num):
    # TODO: 请在此作答
   num = raw_num.strip()
   if num.isdigit() and 1 <= int(num) <= len(playlist):
        return playlist.pop(int(num) -1)
   return None     





# ====================================================================
# 第 4 题（14 分｜核心函数手写：range(len(...)) 编号与双列表格式化）
# 考察点：1.1 f-string、1.3 [] + .append()、1.4 range(len(...)) 下标遍历
#
# 要求：names 与 scores 等长，用 range(len(names)) 遍历下标生成列表，
#       每项格式为 f"{i + 1}. {names[i]}: {scores[i]}分"；
#       若列表为空，返回 []。
#
# 输入输出样例：
# - format_score_board(["小明", "小红", "阿强"], [12, 8, 15])
#   -> ["1. 小明: 12分", "2. 小红: 8分", "3. 阿强: 15分"]
# - format_score_board([], []) -> []
# ====================================================================
def format_score_board(names, scores):
    # TODO: 请在此作答
    board = []
    for i in range(len(names)):
        board.append(f"{i + 1}. {names[i]}: {scores[i]}分")
    return board    


# ====================================================================
# 第 5 题（14 分｜核心函数手写：相邻下标比较与计数）
# 考察点：1.4 range(len(...) - 1) 防越界与 [i + 1] 比较、1.8 整数计数器 0 + += 1
#
# 要求：统计连续气温列表 temps 中「后一天严格高于前一天（temps[i + 1] > temps[i]）」
#       一共出现了多少次，返回整数次数（少于 2 天返回 0）。
#
# 输入输出样例：
# - count_temp_rises([18, 20, 20, 25, 22, 26]) -> 3  （18->20, 20->25, 22->26）
# - count_temp_rises([20]) -> 0
# - count_temp_rises([])   -> 0
# ====================================================================
def count_temp_rises(temps):
    # TODO: 请在此作答
    count = 0
    for i in range(len(temps) - 1):
        if temps[i + 1] > temps[i]:
            count += 1
    return count        


# ====================================================================
# 第 6 题（14 分｜核心函数手写：条件筛选 + 双层 for 循环字典计数）
# 考察点：1.5 字典 {}、双层 for 循环、.get(k, 0) + 1、写死键引号 vs 变量键、1.8 条件筛选
#
# 要求：遍历店铺列表 shops（每项如 {"name": "老王拉面", "rating": 4.8, "tags": ["面食", "实惠"]}），
#       只保留 rating >= min_rating 的店铺，统计其 "tags" 中每个标签出现的次数，
#       返回统计字典 {标签: 次数}（无符合项返回 {}）。
#
# 输入输出样例：
# - shops = [
#       {"name": "老王拉面", "rating": 4.8, "tags": ["面食", "实惠"]},
#       {"name": "路边快餐", "rating": 3.5, "tags": ["实惠", "盖饭"]},
#       {"name": "阿婆水饺", "rating": 4.5, "tags": ["面食", "干净"]},
#   ]
#   count_hot_tags(shops, 4.5) -> {"面食": 2, "实惠": 1, "干净": 1}
# - count_hot_tags([], 4.0) -> {}
# ====================================================================
def count_hot_tags(shops, min_rating):
    # TODO: 请在此作答
    hot = {}
    for shop in shops:
        if shop["rating"] >= min_rating:
            hot_tags = shop["tags"]
            for hot_tag in hot_tags:
                hot[hot_tag] = hot.get(hot_tag,0) + 1
    return hot


# ====================================================================
# 第 7 题（20 分｜压轴综合实战：清洗去空 + 条件筛选 + 总额与分类汇总 + JSON 存盘）
# 考察点：第 1 章全链路综合（1.4 列表遍历、1.5 字典累加与组装、1.6 .strip() 存回变量与 return 位置、
#         1.7 with open(..., "w", encoding="utf-8") + json.dump、1.8 纯数字求和与条件筛选）
#
# 要求：遍历消费记录列表 records（已经是列表，每项如 {"category": " 餐饮 ", "amount": 25}），依次完成：
#   1. 准备总金额 total = 0 和分类汇总字典 summary = {}；
#   2. 取出每条记录的 "category" 并去掉首尾空格存回变量；
#   3. 若分类非空 且 "amount" >= min_amount，同时把金额累加进 total 和 summary 对应分类下；
#   4. 循环结束后，组装报告字典 report = {"total": total, "by_category": summary}；
#   5. 将 report 用 UTF-8 编码、ensure_ascii=False、indent=2 写入 filepath 对应的 JSON 文件；
#   6. 返回 report（无符合项时返回并写入 {"total": 0, "by_category": {}}）。
#
# 输入输出样例：
# - records = [
#       {"category": " 餐饮 ", "amount": 25},
#       {"category": "   ", "amount": 50},
#       {"category": "零食", "amount": 8},
#       {"category": "餐饮", "amount": 15},
#       {"category": "交通", "amount": 20},
#   ]
#   build_and_save_report(records, 15, "report.json")
#   -> 返回：{"total": 60, "by_category": {"餐饮": 40, "交通": 20}}
#   -> 同时 report.json 里保存了上述 report 字典内容
# ====================================================================
def build_and_save_report(records, min_amount, filepath):
    # TODO: 请在此作答
    total  = 0
    summary = {}
    for record in records:
        s = record["category"].strip()
        if s and record["amount"] >= min_amount:
            summary[s] = summary.get(s,0) + record["amount"]
            total += record["amount"]
    report ={"total": total, "by_category": summary}
    with open(filepath,"w",encoding="utf-8")as f:
        json.dump(report,f,ensure_ascii=False,indent = 2)   
    return report    



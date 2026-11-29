"""
====================================================================
2026-11-28 周日大测（第 1 章 1.1~1.8 毕业综合验收｜本周周日大测提前版）
====================================================================
【本次定位】综合覆盖第 1 章 1.1~1.8 核心基本功（重点验收 1.4 循环与下标定位）
【试卷难度】适中偏实战
【满分与时间】满分 100 分｜共 7 题｜建议用时 40~55 分钟
【作答纪律】
  1. 闭卷独立完成，不翻看旧项目代码或笔记；
  2. 第 1 题请在 `# 错误 1：` ~ `# 错误 3：` 后用大白话写明【行号 / 错在哪 / 怎么改】；
  3. 第 2 题请直接修改函数里的 Bug，使其通过所有样例；
  4. 第 3~7 题请在函数体 `# TODO: 请在此作答` 下方补全代码（写完可删掉 `pass`）；
  5. 卡住可以向老师要提示，但会按提示阶梯酌情扣分（1 级扣 20%，2 级扣 40%，3~4 级不计独立得分）；
  6. 做完后回复“交卷”，由老师运行验证并逐题批改记分。
====================================================================
"""

import json


# ====================================================================
# 第 1 题（12 分｜读代码找错，共 3 处，每处 4 分）
# 考察点：1.4 列表不误用 .split()、1.4 相邻比较 range(len(...) - 1) 防越界、1.6 return 位置
#
# 下面函数想实现：把原始店名列表 raw_shops（注意：raw_shops 已经是列表，
# 例如 [" 拉面 ", "", "拉面", "饺子"]）清洗去空后，统计相邻两项相同的次数并返回。
# 请找出代码中的 3 处错误，在下方 "# 作答：" 处写明【行号 / 错在哪 / 怎么改】（无需运行）。
#
#   1  def count_repeat_shops(raw_shops):
#   2      clean = []
#   3      for s in raw_shops.split("\n"):
#   4          if s.strip():
#   5              clean.append(s.strip())
#   6      return clean
#   7      count = 0
#   8      for i in range(len(clean)):
#   9          if clean[i] == clean[i + 1]:
#  10              count += 1
#  11      return count
#
# 作答：
# 错误 1：34,不能return,这一行应该删掉
# 错误 2：36,括号里没有减一。for i in range(len(clean) - 1):
# 错误 3：列表不能.split(),改成for s in raw_shops:
# ====================================================================


# ====================================================================
# 第 2 题（12 分｜改 Bug 实战，共 2 处，每处 6 分）
# 考察点：1.2 or 字符串默认值、1.4 1 起始编号转 [i - 1] 下标
#
# 场景：用户按屏幕上看到的 1、2、3 编号选择菜单选项（允许输入前后带空格）；
#       若用户直接回车（输入为空或纯空格），则默认选择第 1 项（"1"）。
#       若输入合法，返回对应选项；若输入不合法（如 "0"、"9"、"abc"），返回 None。
# 下面函数里埋了 2 个 Bug，请直接修改函数代码使其满足上述要求。
#
# 输入输出样例：
# - pick_option(["拉面", "盖饭", "饺子"], "")      -> "拉面"
# - pick_option(["拉面", "盖饭", "饺子"], " 2 ")   -> "盖饭"
# - pick_option(["拉面", "盖饭", "饺子"], "3")     -> "饺子"
# - pick_option(["拉面", "盖饭", "饺子"], "0")     -> None
# - pick_option(["拉面", "盖饭", "饺子"], "abc")   -> None
# ====================================================================
def pick_option(options, raw_input):
    raw = raw_input.strip() or "1"
    if raw.isdigit() and 1 <= int(raw) <= len(options):
        return options[int(raw) - 1]
    return None


# ====================================================================
# 第 3 题（12 分｜核心函数手写：按 1 起始编号删除元素）
# 考察点：1.2 输入校验、1.3 .pop()、1.4 [i - 1] 下标
#
# 要求：根据输入的编号字符串 raw_num（从 1 开始），去掉首尾空格后判断：
#       - 若为纯数字且整数值在 1 到 len(items) 之间，用 .pop(...) 弹出并返回对应元素；
#       - 否则返回 None，且不要修改原列表 items。
#
# 输入输出样例：
# - items = ["晴天", "夜曲", "稻香"]
#   remove_by_number(items, " 2 ") -> 返回 "夜曲"，此时 items 变为 ["晴天", "稻香"]
# - remove_by_number(items, "0")   -> 返回 None，items 不变
# - remove_by_number(items, "abc") -> 返回 None，items 不变
# ====================================================================
def remove_by_number(items, raw_num):
    # TODO: 请在此作答
    num = raw_num.strip()
    if num.isdigit() and 1 <= int(num) <= len(items):
        return items.pop(int(num) - 1)
    return None   



# ====================================================================
# 第 4 题（14 分｜核心函数手写：range(len(...)) 编号格式化）
# 考察点：1.1 f-string、1.3 .append()、1.4 range(len(...)) 遍历全部下标
#
# 要求：传入玩家名字列表 players，返回带名次编号的字符串列表，
#       每项格式为 f"第{i + 1}名: {players[i]}"；
#       如果 players 是空列表 []，返回 []。
#
# 输入输出样例：
# - build_rank_lines(["小明", "小红", "阿强"]) -> ["第1名: 小明", "第2名: 小红", "第3名: 阿强"]
# - build_rank_lines([]) -> []
# ====================================================================
def build_rank_lines(players):
    # TODO: 请在此作答
    names = []
    for i in range(len(players)):
        names.append(f"第{i + 1}名: {players[i]}")
    return names    



# ====================================================================
# 第 5 题（14 分｜核心函数手写：相邻下标比较与计数）
# 考察点：1.4 range(len(...) - 1) 与 [i + 1] 比较、1.5/1.8 整数计数器
#
# 要求：给定连续多天的商品价格列表 prices，统计“后一天价格严格小于前一天”
#       （即 prices[i + 1] < prices[i]）一共出现了多少次，返回次数（整数）。
#       如果少于 2 天，返回 0。
#
# 输入输出样例：
# - count_price_drops([30, 28, 28, 25, 29, 20]) -> 3  （30->28, 28->25, 29->20）
# - count_price_drops([10]) -> 0
# - count_price_drops([])   -> 0
# ====================================================================
def count_price_drops(prices):
    # TODO: 请在此作答
    time = 0
    for i in range(len(prices) - 1):
        if prices[i + 1] < prices[i]:
            time += 1       
    return time       


# ====================================================================
# 第 6 题（16 分｜核心函数手写：条件筛选 + 字典分类累加）
# 考察点：1.5 字典 .get(k, 0) 累加与引号规则、1.8 条件筛选
#
# 要求：遍历消费记录列表 records（每项格式如 {"category": "餐饮", "amount": 35}），
#       只保留 amount >= min_amount 的记录，按 "category" 分类累加总金额，
#       返回汇总字典 {分类名: 总金额}；若没有符合条件的记录，返回 {}。
#
# 输入输出样例：
# - records = [
#       {"category": "餐饮", "amount": 35},
#       {"category": "零食", "amount": 8},
#       {"category": "餐饮", "amount": 25},
#       {"category": "交通", "amount": 15},
#   ]
#   sum_valid_expenses(records, 15) -> {"餐饮": 60, "交通": 15}
# - sum_valid_expenses([], 10) -> {}
# ====================================================================
def sum_valid_expenses(records, min_amount):
    # TODO: 请在此作答
    total_price = {}
    for record in records:
        name = record["category"]
        if record["amount"] >= min_amount:
            total_price[name] = total_price.get(name, 0) + record["amount"]
    return total_price


# ====================================================================
# 第 7 题（20 分｜综合实战题：歌词清洗 + 写字典 + 相邻配对 + JSON 存盘）
# 考察点：第 1 章全链路综合（1.4 列表清洗与相邻配对 + 1.5 字典写入 + 1.6 return + 1.7 JSON）
#
# 要求：编写函数 save_cleaned_song(songs, title, raw_lines, filepath)，依次完成：
#   1. raw_lines 已经是列表（list），去掉每行首尾空格并过滤空行，得到列表 clean；
#   2. 把清洗后的歌词写入字典 songs：songs[title] = clean；
#   3. 用相邻下标循环生成上下句配对列表 pairs，每项格式为 f"{clean[i]} -> {clean[i + 1]}"
#      （若 clean 少于 2 句，pairs 为 []）；
#   4. 将更新后的 songs 用 UTF-8 编码、ensure_ascii=False、indent=2 写入 filepath 对应的 JSON 文件；
#   5. 返回 pairs。
#
# 输入输出样例：
# - songs = {}
# - raw_lines = [" 故事的小黄花 ", "", " 从出生那年就飘着 ", "  ", " 童年的荡秋千 "]
# - save_cleaned_song(songs, "晴天", raw_lines, "test_songs.json")
#   -> 返回：["故事的小黄花 -> 从出生那年就飘着", "从出生那年就飘着 -> 童年的荡秋千"]
#   -> 此时 songs 为：{"晴天": ["故事的小黄花", "从出生那年就飘着", "童年的荡秋千"]}
#   -> 同时 test_songs.json 里保存了上述 songs 字典内容
# ====================================================================
def save_cleaned_song(songs, title, raw_lines, filepath):
    # TODO: 请在此作答
    clean = []
    for line in raw_lines:
        if line.strip():
           clean.append(line.strip())       
    songs[title] = clean       
    pairs = []
    for i in range(len(clean) - 1):
        pairs.append(f"{clean[i]} -> {clean[i + 1]}") 
    with open(filepath,"w",encoding="utf-8")as f:
        json.dump(songs,f,ensure_ascii=False,indent=2)
    return pairs        


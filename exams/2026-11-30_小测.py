"""
====================================================================
2026-11-30 Python 第 1 章毕业通关短测（闭卷）
====================================================================
【本次定位】专治最后 3 个顽疾（列表不用 .split() / 单编号别套 for / 综合题字典与收尾）
           ≥ 85 分即第 1 章 8/8 正式毕业，直接开启第 2 章 SQLite！
【试卷难度】适中（通关冲刺）
【满分与时间】满分 100 分｜共 3 题｜建议用时 10~15 分钟
【作答纪律】
  1. 闭卷独立完成，不翻看旧代码、不查资料；
  2. 第 1 题请在 `# 错误 1：` ~ `# 错误 3：` 后用大白话写明【行号 / 错在哪 / 怎么改】；
  3. 第 2~3 题请在函数体 `# TODO: 请在此作答` 下方补全代码（写完可删掉 `pass`）；
  4. 卡住可以向老师要提示，但会按提示阶梯酌情扣分（1 级扣 20%，2 级扣 40%，3~4 级不计独立得分）；
  5. 写完直接回复“交卷”，由老师运行验证并逐题批改记分。
====================================================================
"""

import json


# ====================================================================
# 第 1 题（25 分｜读代码找 Bug，共 3 处：错误 1 占 9 分，错误 2、3 各 8 分）
# 考察点：列表压根不能用 .split()、方法不漏 ()、open() 写入模式 "w"
#
# 下面函数想实现：把原始打卡标签列表 raw_items（注意：raw_items 已经是列表，
# 例如 [" 早餐 ", "", "午饭", " 早餐"]）去空清洗后统计每个标签出现次数，
# 写入 filepath 对应的 JSON 文件并返回统计字典。
# 请找出代码中的 3 处错误，在下方 "# 作答：" 处写明【行号 / 错在哪 / 怎么改】（无需运行）。
#
#   1  def save_item_counts(raw_items, filepath):
#   2      counts = {}
#   3      for item in raw_items.split("\n"):
#   4          name = intem.strip
#   5          if name:
#   6              counts[name] = counts.get(name, 0) + 1
#   7      with open(filepath, encoding="utf-8") as f:
#   8          json.dump(counts, f, ensure_ascii=False, indent=2)
#   9      return counts
#
# 作答：
# 错误 1：32,for item in raw_items:
# 错误 2：33 name = intem.strip()
# 错误 3：36,with open(filepath,"w" ,encoding="utf-8") as f:
# ====================================================================


# ====================================================================
# 第 2 题（30 分｜核心函数手写：单个编号校验 + .pop() 删除并返回）
# 考察点：单输入不套 for、.isdigit()、1 <= int(...) <= len(列表)、.pop([i - 1])
#
# 要求：raw_num 是单个编号字符串（从 1 开始）；去掉首尾空格后，
#       若为纯数字且整数值在 1 到 len(tasks) 之间，用 .pop(...) 删除并返回该任务；
#       否则返回 None，且不要修改原列表 tasks。
#       （注意：也适用于两位数编号，例如 10 个任务时传 "10"）
#
# 输入输出样例：
# - tasks = ["写作业", "背单词", "跑步"]
#   finish_task_by_num(tasks, " 2 ") -> 返回 "背单词"，此时 tasks 变为 ["写作业", "跑步"]
# - finish_task_by_num(tasks, "0")   -> 返回 None，tasks 不变
# - finish_task_by_num(tasks, "abc") -> 返回 None，tasks 不变
# ====================================================================
def finish_task_by_num(tasks, raw_num):
    # TODO: 请在此作答
    num = raw_num.strip()
    if num.isdigit() and 1 <= int(num) <= len(tasks):
      return tasks.pop(int(num) -1)
    return None  


# ====================================================================
# 第 3 题（45 分｜综合实战：清洗去空 + 条件筛选 + 总时长与字典分类汇总 + JSON 存盘）
# 考察点：列表遍历、.strip() 存回变量、字典累加、纯数字求和、with open("w")+json.dump、return 位置
#
# 要求：遍历学习打卡记录列表 logs（已经是列表，每项如 {"topic": " Python ", "mins": 40}），依次完成：
#   1. 准备总时长 total_mins = 0 与分类时长字典 by_topic = {}；
#   2. 取出每条记录的 "topic" 去掉首尾空格存回变量；
#   3. 若主题非空 且 "mins" >= min_mins，同时把本次分钟数累加进 total_mins 和 by_topic 对应主题下；
#   4. 循环结束后，组装字典 report = {"total_mins": total_mins, "by_topic": by_topic}；
#   5. 用 UTF-8 编码、ensure_ascii=False、indent=2 将 report 写入 filepath 对应的 JSON 文件；
#   6. 返回 report（无符合项时写入并返回 {"total_mins": 0, "by_topic": {}}）。
#
# 输入输出样例：
# - logs = [
#       {"topic": " Python ", "mins": 40},
#       {"topic": "   ", "mins": 30},
#       {"topic": "英语", "mins": 10},
#       {"topic": "Python", "mins": 25},
#       {"topic": "SQL", "mins": 20},
#   ]
#   save_study_summary(logs, 20, "study_report.json")
#   -> 返回并写入：{"total_mins": 85, "by_topic": {"Python": 65, "SQL": 20}}
# ====================================================================
def save_study_summary(logs, min_mins, filepath):
    # TODO: 请在此作答
  total_mins = 0
  by_topic = {}
  for log in logs:
    topics = log["topic"].strip()
    if topics and log["mins"] >= min_mins:
      by_topic[topics] = by_topic.get(topics,0) + log["mins"]
      total_mins += log["mins"]
  report = {"total_mins": total_mins, "by_topic": by_topic}    
  with open(filepath,"w",encoding="utf-8")as f:
    json.dump(report,f,ensure_ascii= False, indent= 2)
  return report  
      

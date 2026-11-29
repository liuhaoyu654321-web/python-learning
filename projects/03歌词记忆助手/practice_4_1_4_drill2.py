# 🟡 挖空练习 4：第 1.4 节 0 提示冲刺 3 连刷（巩固 range(len(...)) 与下标取值）
# 【看懂优先级】🔴 现在要看懂并亲手写（核心基本功）｜🟡 看大意就行｜🟢 现在完全不用管（自动测试外壳）
# 本次目标：0 提示独立一次写对全部 3 题！
# 顺手避坑清单：
#   1) range(len(列表)) 才是“把长度变成 0,1,2... 队列”，不要写成 list(列表)
#   2) 从列表取元素用 列表[下标]（方括号 []），不是 {}
#   3) .strip() 去空格后，append 时也要放 r.strip()


# 🔴 题 1（约 5 行）：用 range(len(...)) 给歌名加上 1 起始编号
def format_numbered_songs(titles):
    """给歌名列表 titles 加上从 1 开始的编号，返回新的字符串列表。

    功能要求：
    1. 创建空列表 lines
    2. 用 for i in range(len(titles)): 遍历每个下标
    3. 把 f"{i + 1}. {titles[i]}" 追加到 lines（注意是 .append(...)，不是 = 覆盖）
    4. 返回 lines

    输入样例：
    - format_numbered_songs(["晴天", "夜曲"]) -> ["1. 晴天", "2. 夜曲"]
    - format_numbered_songs([]) -> []
    """
    # TODO: 请在这里补全代码（约 5 行，写完删掉下面的 pass）
    lines = []
    for i in range(len(titles)):
        lines.append(f"{i+1}. {titles[i]}")
    return lines


# 🔴 题 2（约 5 行）：计算相邻两局的分数变化（后一局 - 前一局）
def calc_score_changes(scores):
    """给定每局得分列表 scores，返回每一局相比前一局的分数变化列表。

    功能要求：
    1. 创建空列表 changes
    2. 用下标循环遍历到倒数第二项（注意 - 1 防越界）
    3. 把「后一局减前一局」的数字结果放进 changes（用方括号 [] 取值）
    4. 返回 changes（少于 2 局返回 []）

    输入样例：
    - calc_score_changes([10, 15, 12, 20]) -> [5, -3, 8]
    - calc_score_changes([8]) -> []
    - calc_score_changes([]) -> []
    """
    # TODO: 请在这里补全代码（约 5 行，写完删掉下面的 pass）
    changes = []
    for i in range(len(scores) - 1):
        changes.append(scores[i+1] - scores[i])
    return changes    


# 🔴 题 3（约 8 行）：综合题——清洗词表空项 + 找出相邻重复的词
def clean_and_find_same(raw_words):
    """把原始词表 raw_words 去空格清洗后，找出相邻重复出现的词列表。

    功能要求：
    1. 创建空列表 clean，遍历 raw_words，去掉首尾空格后过滤掉空项，把干净的词放进 clean
    2. 创建空列表 same，用下标循环比较相邻两项：如果当前项等于下一项，就把当前项加进 same
    3. 返回 same

    输入样例：
    - raw_words = [" 晴天 ", "", "晴天", "  ", "夜曲", "七里香", "七里香"]
    - 清洗后 clean = ["晴天", "晴天", "夜曲", "七里香", "七里香"]
    - 期望返回：["晴天", "七里香"]
    """
    # TODO: 请在这里补全代码（约 8 行，写完删掉下面的 pass）
    clean  = []
    for r in raw_words:
        if r.strip():
           clean.append(r.strip())
    same = []
    for i in range(len(clean) - 1 ):
        if clean[i] == clean[i+1]:
            same.append(clean[i])
    return same    



# --- 下方是自动测试外壳，不用修改 ---

# 🟢 不用管：运行本文件会自动检查 3 道题是否全部通过
if __name__ == "__main__":
    print("=== 测试题 1：format_numbered_songs ===")
    assert format_numbered_songs(["晴天", "夜曲"]) == ["1. 晴天", "2. 夜曲"], "编号格式不对！"
    assert format_numbered_songs([]) == [], "空列表应返回 []！"
    print("[通过] 题 1 全部正确！")

    print("\n=== 测试题 2：calc_score_changes ===")
    assert calc_score_changes([10, 15, 12, 20]) == [5, -3, 8], "分数变化计算不对！"
    assert calc_score_changes([8]) == [], "只有 1 局应返回 []！"
    assert calc_score_changes([]) == [], "空列表应返回 []！"
    print("[通过] 题 2 全部正确！")

    print("\n=== 测试题 3：clean_and_find_same ===")
    sample = [" 晴天 ", "", "晴天", "  ", "夜曲", "七里香", "七里香"]
    res3 = clean_and_find_same(sample)
    print("题 3 输出：", res3)
    assert res3 == ["晴天", "七里香"], f"期望 ['晴天', '七里香']，实际：{res3}"
    assert clean_and_find_same(["只有一首"]) == [], "只有 1 条记录应返回 []！"
    assert clean_and_find_same(["", "   "]) == [], "全空记录应返回 []！"
    print("[通过] 题 3 全部正确！")

    print("\n🎉 恭喜！0 提示冲刺 3 连刷全部通过，第 1.4 节彻底稳了！")

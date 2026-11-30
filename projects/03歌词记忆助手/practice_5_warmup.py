# 🟡 挖空练习 5：补测前 2 题极速热身（专治昨天 5 处细节回潮）
# 【看懂优先级】🔴 现在要看懂并亲手写（核心基本功）｜🟡 看大意就行｜🟢 现在完全不用管（自动测试外壳）
# 自查口诀：
#   1) 列表直接 for x in 列表:，不要 .split()
#   2) 删除元素用 .pop(int(num) - 1)；下标循环用 range(len(...))，相邻比较要 - 1
#   3) 写完通读 3 秒查拼写与 return 位置


# 🔴 题 1（约 7~8 行）：列表清洗去空 + 统计相邻两项相同的次数
def count_same_neighbors(raw_names):
    """把原始名字列表 raw_names 去空清洗后，统计相邻两项相同的次数并返回。

    功能要求：
    1. 注意：raw_names 已经是列表（list），不是多行字符串！
    2. 建空列表 clean，遍历 raw_names，去掉每项首尾空格并过滤空项后放进 clean
    3. 建计数器 count = 0，用下标循环比较相邻两项，若 clean[i] == clean[i + 1] 则 count += 1（注意防越界）
    4. 返回 count（少于 2 项返回 0）

    输入样例：
    - count_same_neighbors([" 拉面 ", "", "拉面", "  ", "饺子", "饺子"]) -> 2
    - count_same_neighbors([" 拉面 ", "盖饭"]) -> 0
    - count_same_neighbors(["拉面"]) -> 0
    """
    # TODO: 请在这里补全代码（约 7~8 行，写完删掉下面的 pass）
    clean = []
    for name in raw_names:
        if name.strip():
            clean.append(name.strip())
    count = 0
    for i in range(len(clean) - 1):
        if clean[i] == clean[i +1 ]:
            count += 1
    return count        


       


# 🔴 题 2（约 7~8 行）：按 1 起始编号删除元素 + 用 range(len(...)) 重新编号
def remove_and_renumber(items, raw_num):
    """根据输入的编号字符串 raw_num 删除 items 中的对应元素，再返回带 1 起始编号的列表。

    功能要求：
    1. 去掉 raw_num 首尾空格
    2. 若它是纯数字且转成整数后在 1 到 len(items) 之间，用 .pop(...) 从 items 中删除对应的 0 起始下标元素；
       不合法（如 "0"、"99"、"abc"、""）则不删除
    3. 建空列表 lines，用 for i in range(len(items)): 把 f"{i + 1}. {items[i]}" 依次放进 lines
    4. 返回 lines（若 items 为空返回 []）

    输入样例：
    - items = ["晴天", "夜曲", "稻香"]
    - remove_and_renumber(items, " 2 ") -> 返回 ["1. 晴天", "2. 稻香"]，同时 items 变为 ["晴天", "稻香"]
    - remove_and_renumber(items, "0")   -> 返回 ["1. 晴天", "2. 稻香"]，items 不变
    - remove_and_renumber([], "1")      -> 返回 []
    """
    # TODO: 请在这里补全代码（约 7~8 行，写完删掉下面的 pass）
    num = raw_num.strip()
    if num.isdigit() and 1 <= int(num) <= len(items):
        items.pop(int(num) - 1)
    lines = []
    for i in range(len(items)):
        lines.append(f"{i+1}. {items[i]}")
    return lines    



# --- 下方是自动测试外壳，不用修改 ---

# 🟢 不用管：运行本文件会自动检查 2 道题是否全部通过
if __name__ == "__main__":
    print("=== 测试题 1：count_same_neighbors ===")
    assert count_same_neighbors([" 拉面 ", "", "拉面", "  ", "饺子", "饺子"]) == 2, "清洗后应有 2 处相邻相同！"
    assert count_same_neighbors([" 拉面 ", "盖饭"]) == 0, "没有相邻相同应返回 0！"
    assert count_same_neighbors(["拉面"]) == 0, "只有 1 项应返回 0！"
    assert count_same_neighbors(["", "  "]) == 0, "全空列表应返回 0！"
    print("[通过] 题 1 全部正确！")

    print("\n=== 测试题 2：remove_and_renumber ===")
    songs = ["晴天", "夜曲", "稻香"]
    assert remove_and_renumber(songs, " 2 ") == ["1. 晴天", "2. 稻香"], "删除后重新编号结果不对！"
    assert songs == ["晴天", "稻香"], f"原列表未正确删除，实际：{songs}"
    assert remove_and_renumber(songs, "0") == ["1. 晴天", "2. 稻香"], "编号 0 不应删除元素！"
    assert songs == ["晴天", "稻香"], "编号 0 不应修改原列表！"
    assert remove_and_renumber(songs, "abc") == ["1. 晴天", "2. 稻香"], "非法输入不应删除元素！"
    assert songs == ["晴天", "稻香"], "非法输入不应修改原列表！"
    assert remove_and_renumber([], "1") == [], "空列表应返回 []！"
    print("[通过] 题 2 全部正确！")

    print("\n🎉 热身通关！手感已拉满，可以随时开第 1 章毕业补测了！")

# 🟡 第 2.3 节挖空练习（零分步提示）：requests 调外部 HTTP API（状态码校验 + 嵌套 JSON 取值）
# 【看懂优先级】🔴 现在要亲手写（两道核心函数）｜🟡 看大意就行（接口地址常量）｜🟢 现在完全不用管（底部自动测试代码）
#
# 【requests 极简速查表】
# 1. 发请求：resp = requests.get(URL, params={"键": 值}, timeout=8)
# 2. 验状态码：if resp.status_code != 200:  （注意 status_code 不加括号）
# 3. 解析 JSON：data = resp.json()          （注意 json() 必须加括号）

import requests

# 🟡 看大意就行：两个真实开放接口地址
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
MEAL_URL = "https://www.themealdb.com/api/json/v1/1/search.php"


# 🔴 题 1（字典套字典 + 状态码校验）：查询指定经纬度的当前气温
def get_current_temp(lat, lon):
    """需求：用 requests.get 请求 WEATHER_URL，传参数
      params={"latitude": lat, "longitude": lon, "current_weather": "true"}，timeout=8。
    - 如果状态码不是 200，直接返回 None。
    - 如果成功，从返回 JSON（结构：{"current_weather": {"temperature": 19.2, ...}}）
      中取出当前气温并返回。

    输入输出样例：
      - get_current_temp(31.23, 121.47) -> 19.2（一个数字，int 或 float）
      - get_current_temp(999, 999)      -> None（非法经纬度，接口返回 400）
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    resp = requests.get(WEATHER_URL, params = {"latitude":lat, "longitude": lon, "current_weather": "true"},timeout=8)
    if resp.status_code != 200:
      return None
    data = resp.json()  
    weather = data["current_weather"]
    return weather["temperature"]

# 🔴 题 2（字典套列表再套字典 + 空值兜底）：按关键词查询菜名列表
def get_meal_names(keyword):
    """需求：先去掉 keyword 首尾空格，若为空直接返回 []（不用发请求）。
    否则请求 MEAL_URL，传参数 params={"s": 清洗后的关键词}，timeout=8。
    - 状态码不是 200，或返回的 JSON（结构：{"meals": [{"strMeal": "菜名", ...}, ...]}）
      里 "meals" 为 None 时，返回 []。
    - 否则返回所有菜名（每道菜的 "strMeal"）组成的列表。

    输入输出样例：
      - get_meal_names("   ")           -> []
      - get_meal_names("zzznosuchfood") -> []
      - get_meal_names("chicken")       -> ["Chicken Handi", "Chicken Mandi", ...]
    """
    # TODO: 自己拆步骤实现（写完删掉下面的 pass）
    word = keyword.strip()
    if not word:
        return []
    resp = requests.get(MEAL_URL, params={"s": word}, timeout=8)
    if resp.status_code != 200:
        return []
    data = resp.json()
    meals = data["meals"]
    if not meals:
        return []
    result = []
    for item in meals:
        result.append(item["strMeal"])
    return result
    




# 🟢 不用管：自动测试代码（写完直接运行本文件检查对错）
if __name__ == "__main__":
    print("=== 测试题 1：get_current_temp ===")
    t1 = get_current_temp(31.23, 121.47)
    t2 = get_current_temp(999, 999)
    print("上海当前气温：", t1, "->", "✅ 通过" if isinstance(t1, (int, float)) else "❌ 未通过")
    print("非法坐标兜底：", t2, "->", "✅ 通过" if t2 is None else "❌ 未通过")

    print("\n=== 测试题 2：get_meal_names ===")
    m1 = get_meal_names("   ")
    m2 = get_meal_names("zzznosuchfood")
    m3 = get_meal_names("chicken")
    print("空关键词：", m1, "->", "✅ 通过" if m1 == [] else "❌ 未通过")
    print("查无此菜：", m2, "->", "✅ 通过" if m2 == [] else "❌ 未通过")
    ok3 = isinstance(m3, list) and len(m3) > 0 and "Chicken Handi" in m3
    print(f"搜 chicken（共 {len(m3) if isinstance(m3, list) else 0} 道，前 2 道：{m3[:2] if isinstance(m3, list) else m3}）->", "✅ 通过" if ok3 else "❌ 未通过")
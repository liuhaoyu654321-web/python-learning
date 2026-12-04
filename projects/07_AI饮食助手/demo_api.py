# 🟢 第 2.3 节示范 Demo：用 requests 调外部 HTTP API（查菜品信息）
# 【看懂优先级】🔴 现在要看懂（发请求、查状态码、嵌套字典/列表取值）｜🟡 看大意就行（params 拼参数与超时）｜🟢 现在完全不用管（入口套话）

import requests

# 🟡 看大意就行：接口地址（TheMealDB 免费开放菜品接口）
URL = "https://www.themealdb.com/api/json/v1/1/search.php"


# 🔴 核心函数：按关键词查菜品，返回前 3 道菜的列表
def search_meals(keyword):
    # 🟡 发送 GET 请求，params 会自动拼成 ?s=chicken，timeout=8 防止卡死
    resp = requests.get(URL, params={"s": keyword}, timeout=8)

    # 🔴 第 1 步：先检查状态码（200 才表示请求成功）
    if resp.status_code != 200:
        print("请求失败，状态码：", resp.status_code)
        return []

    # 🔴 第 2 步：把返回的 JSON 转成 Python 字典
    data = resp.json()
    print("DEBUG:", type(data), list(data.keys()))  # 亲眼看清最外层是什么

    # 🔴 第 3 步：从嵌套结构里取值（字典 -> "meals" 对应的列表 -> 每道菜的字典）
    meals = data.get("meals") or []
    result = []
    for item in meals[:3]:
        result.append({
            "name": item["strMeal"],
            "category": item["strCategory"],
            "area": item["strArea"],
        })
    return result


# 🟢 不用管：直接运行本文件时执行
if __name__ == "__main__":
    dishes = search_meals("chicken")
    for d in dishes:
        print(f"- {d['name']}｜分类：{d['category']}｜菜系：{d['area']}")

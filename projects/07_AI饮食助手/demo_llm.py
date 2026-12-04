# 🟢 第 2.4 节示范 Demo：用 DeepSeek 大模型估算食物热量和蛋白质（返回结构化 JSON）
# 【看懂优先级】🔴 现在要看懂（读密钥、发 POST 请求、查状态码、拆 JSON）｜🟡 看大意就行（headers 和 payload 结构）｜🟢 现在完全不用管（路径与入口套话）

import json
import os
import requests
from dotenv import load_dotenv

# 🟢 不用管：自动加载当前文件夹里的 .env 文件
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

URL = "https://api.deepseek.com/chat/completions"


# 🔴 核心函数：把一句话发给 DeepSeek，返回 {"calories": 整数, "protein": 整数}
def estimate_nutrition(food_text):
    # 🔴 第 1 步：从 .env 环境变量读出密钥（绝不把密钥写死在代码里）
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("找不到 DEEPSEEK_API_KEY，请先检查 .env 文件！")
        return None

    # 🟡 看大意就行：告诉对方身份（headers）和要问什么（payload）
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": '你是营养师，只返回 JSON，格式：{"calories": 整数, "protein": 整数,"comment":"十字以内点评"}'},
            {"role": "user", "content": f"估算热量(kcal)和蛋白质(g)：{food_text}"},
        ],
        "response_format": {"type": "json_object"},
    }

    # 🔴 第 2 步：发 POST 请求并验状态码（不是 200 就失败）
    resp = requests.post(URL, headers=headers, json=payload, timeout=20)
    if resp.status_code != 200:
        print("请求失败：", resp.status_code, resp.text)
        return None

    # 🔴 第 3 步：拆两层——先拆接口回包，再把大模型回复的 JSON 文本变成字典
    data = resp.json()
    reply_text = data["choices"][0]["message"]["content"]
    return json.loads(reply_text)


# 🟢 不用管：直接运行本文件时测试
if __name__ == "__main__":
    result = estimate_nutrition("晚餐：一碗牛肉面加一个卤蛋")
    print("估算结果：", result)
    print("热量：", result["calories"], "点评：", result["comment"])

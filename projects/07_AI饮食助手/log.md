# 07_AI饮食助手 变更日志

- `2026-12-03 22:35`｜**创建**｜新建主线项目 V1 `food_log.py`（🟡 挖空模式、零分步提示版）：搭好命令行菜单与日汇总外壳，挖空 `init_db` / `add_meal` / `get_meals_by_date` 三个 SQLite 核心函数待手写。
- `2026-12-03 23:35`｜**修改**｜完成 `init_db` / `add_meal` / `get_meals_by_date` 全部 3 个 SQLite 核心函数手写（🟡 排错提示后全绿通过），终端日汇总功能可正常运行。
- `2026-12-04 01:56`｜**创建**｜新建第 2.3 节示范 Demo `demo_api.py`（🟢 示范模式）：用 `requests` 调用 TheMealDB 开放菜品接口，演示状态码校验与嵌套 JSON 取值。
- `2026-12-04 02:21`｜**创建**｜新建第 2.3 节挖空练习 `practice_1_http_api.py`（🟡 挖空模式、零分步提示）：挖空 `get_current_temp`（字典套字典 + 状态码校验）与 `get_meal_names`（字典套列表再套字典 + 空值兜底）两题。
- `2026-12-04 14:24`｜**修改**｜完成 `practice_1_http_api.py` 全部 2 题（🟡 第 4 级提示后写出，5/5 自动测试全绿通过）：跑通 Open-Meteo 气温查询（含 400 状态码兜底）与 TheMealDB 菜名提取。
- `2026-12-04 14:33`｜**创建**｜新建第 2.4 节示范 Demo `demo_llm.py` 与 `.env.example`（🟢 示范模式）：通过 `.env` 读取 DeepSeek 密钥，用 `requests.post` 请求结构化 JSON 估算食物热量与蛋白质。
- `2026-12-04 15:20`｜**修改**｜完成 `demo_llm.py` 原地微改（🟠 第 2 步）：新增 `"comment"` 点评字段、替换餐食输入并单独拆字段打印，DeepSeek 实测跑通。

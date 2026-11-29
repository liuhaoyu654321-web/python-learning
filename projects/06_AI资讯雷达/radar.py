# AI 资讯雷达 V1：抓 RSS / GitHub → 关键词或大模型打分 → SQLite 去重 → 写日报（可推送飞书/企微群）
# 【看懂优先级】🔴 现在要看懂｜🟡 看大意就行｜🟢 现在完全不用管
# 运行：../../.venv/bin/python radar.py    （或双击 运行雷达.command）
import html, json, os, re, sqlite3, warnings
import xml.etree.ElementTree as ET
warnings.filterwarnings("ignore")  # 🟢 屏蔽 Mac 自带 Python 的 SSL 版本警告（不影响使用）
from datetime import date, datetime, timedelta
import requests
from dotenv import load_dotenv

HERE = os.path.dirname(os.path.abspath(__file__))  # 🟢 本文件所在文件夹
load_dotenv(os.path.join(HERE, ".env"))  # 🟡 把 .env 里的密钥读进环境变量（没有 .env 也照样能跑）
with open(os.path.join(HERE, "sources.json"), encoding="utf-8") as f:  # 🟡 资讯源和关键词都放在 JSON 里
    CONFIG = json.load(f)
HEADERS = {"User-Agent": "Mozilla/5.0 (AI-Radar learning project)"}  # 🟢


# 🟢 工具函数：去掉 HTML 标签、压成一行、截断长度
def clean(text, limit=160):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    return " ".join(text.split())[:limit]


# 🟢 工具函数：在 XML 节点里找名字叫 names 之一的子节点
def child(node, *names):
    for c in node:
        if c.tag.split("}")[-1] in names:
            return c
    return None


# 🟡 抓一个 RSS/Atom 源 → 统一变成 [{"title", "link", "summary", "source"}, ...]
def fetch_feed(name, url):
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()  # 🟡 状态码不是 200 就直接报错，交给 main 里的 except
    items = []
    for node in ET.fromstring(resp.content).iter():
        if node.tag.split("}")[-1] not in ("item", "entry"):  # RSS 叫 item，Atom 叫 entry
            continue
        title, link = child(node, "title"), child(node, "link")
        desc = child(node, "description", "summary", "content")
        if title is None or link is None:
            continue
        items.append({"title": clean(title.text, 120), "link": (link.get("href") or link.text or "").strip(),
                      "summary": clean(desc.text if desc is not None else ""), "source": name})
    return items[:CONFIG["per_source"]]


# 🟡 调 GitHub 搜索接口：最近 30 天新建、星数 >300 的 Python AI 项目（2.3 节会细讲 requests + 嵌套 JSON）
#    只按"新建 + 星数"排会刷出刷星的诱饵仓库，所以加了门槛；看到陌生仓库也别直接下载运行
def fetch_github():
    since = (date.today() - timedelta(days=30)).isoformat()
    params = {"q": f"{CONFIG['github_query']} created:>{since}", "sort": "stars", "per_page": 10}
    resp = requests.get("https://api.github.com/search/repositories", params=params, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    items = []
    for repo in resp.json()["items"]:  # 🔴 返回的 JSON 是字典，["items"] 是列表，每个 repo 又是字典
        items.append({"title": f"{repo['full_name']} ⭐{repo['stargazers_count']}", "link": repo["html_url"],
                      "summary": clean(repo["description"]), "source": "GitHub 新项目"})
    return items


# 🟡 SQLite：一张表记住"看过的链接"，下次就不会重复推（2.1~2.2 节会挖空让你手写）
def open_db():
    conn = sqlite3.connect(os.path.join(HERE, "radar.db"))
    conn.execute("CREATE TABLE IF NOT EXISTS items (link TEXT PRIMARY KEY, title TEXT, source TEXT,"
                 " score INTEGER, tag TEXT, note TEXT, day TEXT)")
    return conn


# 🔴 现在要看懂：三段式筛选——建空列表 → for 遍历 → 没见过的才 .append()
def only_new(conn, items):
    new = []
    seen = []
    for it in items:
        if it["link"] in seen:
            continue
        seen.append(it["link"])
        if conn.execute("SELECT 1 FROM items WHERE link = ?", (it["link"],)).fetchone() is None:
            new.append(it)
    return new


def save(conn, items):  # 🟡 把这批条目写进数据库，commit 才算真正存盘
    for it in items:
        conn.execute("INSERT OR IGNORE INTO items VALUES (?, ?, ?, ?, ?, ?, ?)",
                     (it["link"], it["title"], it["source"], it["score"], it["tag"], it["note"], str(date.today())))
    conn.commit()


def hit(word, text):  # 🟢 英文词按整词匹配（避免 rag 误中 storage），中文直接看包不包含
    if word.isascii():
        return re.search(r"\b" + re.escape(word) + r"\b", text) is not None
    return word in text


# 🔴 现在要看懂：没有大模型时的"确定性打分"——字典分类计数，数每个分类命中几个关键词
def score_by_keywords(item, keywords):
    text = (item["title"] + " " + item["summary"]).lower()
    hits = {}
    for tag in keywords:
        for word in keywords[tag]:
            if hit(word, text):
                hits[tag] = hits.get(tag, 0) + 1
    if not hits:
        return 1, "其他"
    best = max(hits, key=hits.get)  # 🟢 命中最多的那个分类
    return min(5, 1 + 2 * sum(hits.values())), best


PROMPT = """你是资讯筛选助手。读者：正在学 Python 和 AI 应用开发，2027 年 3 月在国内求职 AI 实施/自动化/Agent 开发岗。
给每条资讯打分并分类，只输出 JSON：{"items": [{"id": 0, "score": 3, "tag": "...", "note": "..."}]}
- score：1~5，对这位读者的实用价值（5=能直接用到项目或面试，1=无关）
- tag：只能从 TAGS 里选一个
- note：一句中文说明为什么值得看（不超过 30 字），score≤2 时留空"""


# 🟡 有 LLM_API_KEY 时：每 20 条打一包发给大模型，用它的打分覆盖关键词打分（2.4 节重点）
def ai_review(items):
    key = os.getenv("LLM_API_KEY")
    if not key:
        return False
    base = os.getenv("LLM_BASE_URL", "https://api.deepseek.com").rstrip("/")
    tags = json.dumps(list(CONFIG["keywords"]) + ["其他"], ensure_ascii=False)
    for start in range(0, len(items), 20):
        batch = items[start:start + 20]
        lines = [f"{i}. [{it['source']}] {it['title']}｜{it['summary']}" for i, it in enumerate(batch)]  # 🟢
        body = {"model": os.getenv("LLM_MODEL", "deepseek-chat"), "temperature": 0.2,
                "response_format": {"type": "json_object"},
                "messages": [{"role": "system", "content": PROMPT.replace("TAGS", tags)},
                             {"role": "user", "content": "\n".join(lines)}]}
        resp = requests.post(f"{base}/chat/completions", json=body, timeout=90,
                             headers={"Authorization": f"Bearer {key}"})
        resp.raise_for_status()
        content = resp.json()["choices"][0]["message"]["content"]
        for r in json.loads(re.search(r"\{.*\}", content, re.S).group())["items"]:
            if 0 <= int(r["id"]) < len(batch):  # 🟡 防大模型编出不存在的编号
                it = batch[int(r["id"])]
                it["score"], it["tag"], it["note"] = int(r["score"]), r.get("tag") or "其他", r.get("note") or ""
    return True


# 🔴 现在要看懂：挑出 ≥3 分的 → 按分类装进字典 {分类: [条目, ...]} → 拼成 Markdown 文本
def build_report(items, mode):
    good = []
    for it in items:
        if it["score"] >= 3:
            good.append(it)
    good = sorted(good, key=lambda x: -x["score"])[:CONFIG["report_top"]]  # 🟢 高分排前面，只留前 N 条
    groups = {}
    for it in good:
        if it["tag"] not in groups:
            groups[it["tag"]] = []
        groups[it["tag"]].append(it)
    lines = [f"# AI 资讯雷达 {datetime.now():%m-%d %H:%M}", f"新内容 {len(items)} 条，精选 {len(good)} 条（{mode}打分）", ""]
    for tag in groups:
        lines.append(f"## {tag}")
        for it in groups[tag]:
            note = f" —— {it['note']}" if it["note"] else ""
            lines.append(f"- {'★' * it['score']} [{it['title']}]({it['link']})｜{it['source']}{note}")
        lines.append("")
    return "\n".join(lines)


# 🟡 有 WEBHOOK_URL 时推送到群：企业微信直接认 Markdown，飞书要包成"卡片"（3.5 节重点）
def push(text):
    url = os.getenv("WEBHOOK_URL")
    if not url:
        return
    if "qyapi.weixin.qq.com" in url:
        body = {"msgtype": "markdown", "markdown": {"content": text[:4000]}}
    else:
        md = re.sub(r"^#+ (.*)$", r"**\1**", text, flags=re.M)  # 🟢 飞书卡片不认 # 标题，改成加粗
        body = {"msg_type": "interactive", "card": {"elements": [{"tag": "markdown", "content": md}]}}
    resp = requests.post(url, json=body, timeout=15)
    print("📮 推送结果：", resp.status_code, resp.text[:120])


# 🔴 现在要看懂：主流程 = 抓取 → 去重 → 打分 → 写日报 → 入库 → 推送；任何一步出错都有兜底
def main():
    items = []
    for src in CONFIG["feeds"]:
        try:
            got = fetch_feed(src["name"], src["url"])
            items += got
            print(f"✅ {src['name']}：{len(got)} 条")
        except Exception as e:  # 🔴 一个源挂了不影响其他源
            print(f"⚠️ {src['name']} 抓取失败：{e}")
    try:
        items += fetch_github()
        print("✅ GitHub 新项目：已抓取")
    except Exception as e:
        print(f"⚠️ GitHub 抓取失败：{e}")
    conn = open_db()
    new = only_new(conn, items)
    print(f"共 {len(items)} 条，没看过的 {len(new)} 条")
    if not new:
        print("没有新内容，晚点再来～")
        return
    for it in new:
        it["score"], it["tag"] = score_by_keywords(it, CONFIG["keywords"])
        it["note"] = ""
    mode = "关键词"
    try:
        if ai_review(new):
            mode = "大模型"
    except Exception as e:  # 🔴 大模型超时/没钱/格式错 → 退回关键词打分，程序不崩
        print(f"⚠️ 大模型打分失败，改用关键词打分：{e}")
    report = build_report(new, mode)
    path = os.path.join(HERE, "日报", f"{date.today()}.md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:  # 🟡 "a" 追加模式：同一天跑多次都记在一个文件里
        f.write(report + "\n")
    save(conn, new)
    print("\n" + report + f"\n📄 日报已保存：{path}")
    push(report)


if __name__ == "__main__":
    main()

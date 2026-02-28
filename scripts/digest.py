"""arXiv Daily Digest - 抓取论文 + AI摘要 + 推送"""
import os, json, re, requests, urllib.parse, xml.etree.ElementTree as ET
from datetime import datetime
from openai import OpenAI

KEYWORDS = os.environ.get("KEYWORDS", "machine learning")
MODEL = os.environ.get("MODEL_NAME", "deepseek-chat")
LANG = os.environ.get("LANGUAGE", "Chinese")
WEBHOOK = os.environ.get("WEBHOOK_URL", "")
PAPERS_DIR = "papers"
RECORD_FILE = f"{PAPERS_DIR}/record.json"

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL", "https://api.deepseek.com/v1"),
)

def fetch_arxiv(keywords, max_results=20):
    query = "+OR+".join(f"all:{k.strip()}" for k in keywords.split(","))
    url = f"http://export.arxiv.org/api/query?search_query={query}&sortBy=submittedDate&sortOrder=descending&max_results={max_results}"
    resp = requests.get(url, timeout=30)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(resp.text)
    papers = []
    for entry in root.findall("a:entry", ns):
        aid = entry.find("a:id", ns).text.split("/abs/")[-1]
        papers.append({
            "id": aid,
            "title": " ".join(entry.find("a:title", ns).text.split()),
            "authors": [a.find("a:name", ns).text for a in entry.findall("a:author", ns)],
            "summary": " ".join(entry.find("a:summary", ns).text.split()),
            "link": f"https://arxiv.org/abs/{aid}",
            "categories": [c.get("term") for c in entry.findall("a:category", ns)],
        })
    return papers

def load_seen():
    if os.path.exists(RECORD_FILE):
        return set(json.load(open(RECORD_FILE)))
    return set()

def save_seen(ids):
    os.makedirs(PAPERS_DIR, exist_ok=True)
    json.dump(sorted(ids), open(RECORD_FILE, "w"))

def detect_github(summary):
    m = re.search(r"https?://github\.com/([\w.-]+)/([\w.-]+)", summary)
    if not m:
        return None
    owner, repo = m.group(1), m.group(2).rstrip(".,)")
    info = {"url": f"https://github.com/{owner}/{repo}"}
    try:
        r = requests.get(f"https://api.github.com/repos/{owner}/{repo}", timeout=5)
        if r.status_code == 200:
            d = r.json()
            info["stars"] = d.get("stargazers_count", 0)
            info["updated"] = d.get("pushed_at", "")[:10]
    except Exception:
        pass
    return info

def summarize(paper):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": f"You are a professional paper analyst. Output in {LANG}. Be concise."},
            {"role": "user", "content": f"分析以下论文，输出五维结构化摘要：\n\n标题：{paper['title']}\n摘要：{paper['summary']}\n\n严格按格式输出（每项一行）：\nTL;DR：（一句话概括）\n动机：（为什么做这个研究）\n方法：（核心技术路线，重直觉不堆术语）\n结果：（主要发现）\n意义：（对领域的推动）"},
        ],
        temperature=0.3,
    )
    return resp.choices[0].message.content.strip()

def format_paper(paper, ai_summary, github):
    authors = ", ".join(paper["authors"][:3])
    if len(paper["authors"]) > 3:
        authors += " 等"
    code = "📭 暂无开源代码"
    if github:
        code = f"💻 {github['url']}"
        if "stars" in github:
            code += f" ⭐{github['stars']}"
        if "updated" in github:
            code += f" | 最后更新 {github['updated']}"
    return f"📄 **{paper['title']}**\n👤 {authors} | 🔗 {paper['link']}\n🏷️ {', '.join(paper['categories'][:3])}\n\n{ai_summary}\n代码：{code}"

def push_webhook(text):
    if not WEBHOOK:
        return
    requests.post(WEBHOOK, json={"msg_type": "text", "content": {"text": text}}, timeout=10)

def main():
    seen = load_seen()
    papers = fetch_arxiv(KEYWORDS)
    new_papers = [p for p in papers if p["id"] not in seen][:5]
    if not new_papers:
        print("📭 今日无新论文")
        push_webhook("📭 今日无新论文")
        return
    results = []
    for p in new_papers:
        ai = summarize(p)
        gh = detect_github(p["summary"])
        results.append(format_paper(p, ai, gh))
        seen.add(p["id"])
    output = f"# 📚 arXiv Daily Digest — {datetime.now().strftime('%Y-%m-%d')}\n\n" + "\n\n---\n\n".join(results)
    os.makedirs(PAPERS_DIR, exist_ok=True)
    with open(f"{PAPERS_DIR}/{datetime.now().strftime('%Y-%m-%d')}.md", "w") as f:
        f.write(output)
    save_seen(seen)
    push_webhook(output)
    print(f"✅ 推送 {len(new_papers)} 篇论文")

if __name__ == "__main__":
    main()

import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
import json
import time

keyword = input("Enter the keyword to search: ")

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/143.0.0.0"})

results = {"ekantipur": [], "setopati": [], "onlinekhabar": [], "nepal_news": []}

# Ekantipur
try:
    resp = session.get(f"https://ekantipur.com/search/2026/{quote(keyword)}", timeout=30)
    soup = BeautifulSoup(resp.text, "lxml")
    for art in soup.select("article"):
        a = art.select_one("h2 a")
        if a:
            url = a["href"]
            if url.startswith('/'):
                url = f"https://ekantipur.com{url}"
            results["ekantipur"].append({"title": a.get_text(strip=True), "url": url})
except Exception as e:
    print(f"Ekantipur error: {e}")

if keyword.isalpha() and keyword.isascii():
    # English Setopati
    try:
        resp = session.get("https://en.setopati.com/search", params={"keyword": keyword}, timeout=30)
        soup = BeautifulSoup(resp.text, "lxml")
        for item in soup.select("div.items.col-md-4"):
            a = item.find("a", href=True)
            title = item.select_one("span.main-title")
            if a and title:
                results["setopati"].append({"title": title.get_text(strip=True), "url": a["href"]})
    except Exception as e:
        print(f"Setopati error: {e}")
else:
    # Setopati
    try:
        resp = session.get("https://www.setopati.com/search", params={"keyword": keyword}, timeout=30)
        soup = BeautifulSoup(resp.text, "lxml")
        for item in soup.select("div.items.col-md-4"):
            a = item.find("a", href=True)
            title = item.select_one("span.main-title")
            if a and title:
                results["setopati"].append({"title": title.get_text(strip=True), "url": a["href"]})
    except Exception as e:
        print(f"Setopati error: {e}")

# Onlinekhabar
try:
    API_URL = "https://search.onlinekhabar.com/indexes/ok_posts/search"
    API_HEADERS = {
        "accept": "*/*",
        "accept-language": "en-US,en;q=0.9",
        "authorization": "Bearer fc9653f7c8e5f1765fd73d6899b128832b83b59ba5bdfe1fa08379f911a1ddeb",
        "origin": "https://www.onlinekhabar.com",
        "referer": "https://www.onlinekhabar.com/",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/143.0.0.0",
    }
    
    LIMIT = 20
    MAX_PAGES = 3
    offset = 0
    
    for page in range(1, MAX_PAGES + 1):
        params = {
            "q": keyword,
            "limit": LIMIT,
            "offset": offset,
            "sort": "timeStamp:desc",
        }
        
        resp = requests.get(API_URL, headers=API_HEADERS, params=params, timeout=30)
        
        if resp.status_code != 200:
            break
        
        data = resp.json()
        hits = data.get("hits", [])
        
        if not hits:
            break
        
        for post in hits:
            slug = post.get("slug")
            title = post.get("title")
            if slug and title:
                results["onlinekhabar"].append({
                    "title": title,
                    "url": f"https://www.onlinekhabar.com/{slug}"
                })
        
        offset += LIMIT
        time.sleep(0.3)

except Exception as e:
    print(f"Onlinekhabar error: {e}")

# Nepal News
try:
    resp = session.get(f"https://www.nepalnews.com/?s={quote(keyword)}", timeout=30)
    soup = BeautifulSoup(resp.text, "lxml")
    for item in soup.select("div.card.h-100"):
        a = item.find("a", href=True)
        title = item.select_one("h5.title.large-title")
        if a and title:
            results["nepal_news"].append({"title": title.get_text(strip=True), "url": a["href"]})
except Exception as e:
    print(f"Nepal News error: {e}")

with open(f"{keyword}_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"Done. Ekantipur: {len(results['ekantipur'])}, Setopati: {len(results['setopati'])}, Onlinekhabar: {len(results['onlinekhabar'])}, Nepal News: {len(results['nepal_news'])}")

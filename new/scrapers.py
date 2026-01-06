import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
import time
from config import *

# base class for scrapers
class NewsScraper:
    
    def __init__(self, keyword):
        self.keyword = keyword
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})
        self.results = []
    
    def scrape(self):

        raise NotImplementedError("CHILD Class should have scrape() method!")
    
    def get_results(self):
        return self.results


class EkantipurScraper(NewsScraper):
    
    def scrape(self):

        try:
            url = EKANTIPUR_SEARCH_URL.format(keyword=quote(self.keyword))
            resp = self.session.get(url, timeout=TIMEOUT)
            soup = BeautifulSoup(resp.text, "lxml")
            
            for article in soup.select("article"):
                a = article.select_one("h2 a")
                if a:
                    url = a["href"]
                    # adds base url
                    if url.startswith('/'):
                        url = f"{EKANTIPUR_BASE_URL}{url}"
                    
                    self.results.append({
                        "title": a.get_text(strip=True),
                        "url": url
                    })
        except Exception as e:
            print(f"Ekantipur error: {e}")
        
        return self.results


class SetopatiScraper(NewsScraper):
    
    def scrape(self):
        
        try:
            # check if english or nepali
            keyword_no_space = self.keyword.replace(" ", "")
            if keyword_no_space.isalpha() and keyword_no_space.isascii():
                url = SETOPATI_EN_SEARCH_URL
            else:
                url = SETOPATI_SEARCH_URL
            
            resp = self.session.get(url, params={"keyword": self.keyword}, timeout=TIMEOUT)
            soup = BeautifulSoup(resp.text, "lxml")
            
            for item in soup.select("div.items.col-md-4"):
                a = item.find("a", href=True)
                title = item.select_one("span.main-title")
                
                if a and title:
                    self.results.append({
                        "title": title.get_text(strip=True),
                        "url": a["href"]
                    })
        except Exception as e:
            print(f"Setopati error: {e}")
        
        return self.results


class OnlinekhabarScraper(NewsScraper):
    
    def scrape(self):
        
        try:
            offset = 0
            
            for page in range(1, ONLINEKHABAR_MAX_PAGES + 1):
                params = {
                    "q": self.keyword,
                    "limit": ONLINEKHABAR_LIMIT,
                    "offset": offset,
                    "sort": "timeStamp:desc",
                }
                
                resp = requests.get(
                    ONLINEKHABAR_API_URL, 
                    headers=ONLINEKHABAR_API_HEADERS, 
                    params=params, 
                    timeout=TIMEOUT
                )
                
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
                        self.results.append({
                            "title": title,
                            "url": f"{ONLINEKHABAR_BASE_URL}/{slug}"
                        })
                
                offset += ONLINEKHABAR_LIMIT
                
                time.sleep(ONLINEKHABAR_DELAY)
                
        except Exception as e:
            print(f"Onlinekhabar error: {e}")
        
        return self.results


class NepalNewsScraper(NewsScraper):
    
    def scrape(self):
        
        try:
            url = NEPAL_NEWS_SEARCH_URL.format(keyword=quote(self.keyword))
            resp = self.session.get(url, timeout=TIMEOUT)
            soup = BeautifulSoup(resp.text, "lxml")
            
            for item in soup.select("div.card.h-100"):
                a = item.find("a", href=True)
                title = item.select_one("h5.title.large-title")
                
                if a and title:
                    self.results.append({
                        "title": title.get_text(strip=True),
                        "url": a["href"]
                    })
        except Exception as e:
            print(f"Nepal News error: {e}")
        
        return self.results

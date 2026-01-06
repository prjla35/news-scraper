import json
from scrapers import EkantipurScraper, SetopatiScraper, OnlinekhabarScraper, NepalNewsScraper

def main():
    keyword = input("Enter the keyword to search: ")
    
    # creating scrapers
    ekantipur = EkantipurScraper(keyword)
    setopati = SetopatiScraper(keyword)
    onlinekhabar = OnlinekhabarScraper(keyword)
    nepal_news = NepalNewsScraper(keyword)
    
    print("scraping ekantipur")
    ekantipur.scrape()
    
    print("scraping setopati")
    setopati.scrape()
    
    print("scraping onlinekhabar")
    onlinekhabar.scrape()
    
    print("scraping nepal news")
    nepal_news.scrape()
    
    # get all results
    results = {
        "ekantipur": ekantipur.get_results(),
        "setopati": setopati.get_results(),
        "onlinekhabar": onlinekhabar.get_results(),
        "nepal_news": nepal_news.get_results()
    }
    
    # save to file
    output_file = f"{keyword}_results.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\nDone! Results saved to {output_file}")
    print(f"ekantipur: {len(results['ekantipur'])} articles")
    print(f"setopati: {len(results['setopati'])} articles")
    print(f"onlinekhabar: {len(results['onlinekhabar'])} articles")
    print(f"nepal news: {len(results['nepal_news'])} articles")

if __name__ == "__main__":
    main()

import unittest
from scrapers import EkantipurScraper, SetopatiScraper, OnlinekhabarScraper, NepalNewsScraper

# Test the scrapers
class TestScrapers(unittest.TestCase):
    
    def test_ekantipur_scraper(self):
        scraper = EkantipurScraper("test")
        self.assertEqual(scraper.keyword, "test")
        self.assertEqual(len(scraper.results), 0)
    
    def test_setopati_scraper(self):
        scraper = SetopatiScraper("test")
        self.assertEqual(scraper.keyword, "test")
        self.assertEqual(len(scraper.results), 0)
    
    def test_onlinekhabar_scraper(self):
        scraper = OnlinekhabarScraper("test")
        self.assertEqual(scraper.keyword, "test")
        self.assertEqual(len(scraper.results), 0)
    
    def test_nepal_news_scraper(self):
        scraper = NepalNewsScraper("test")
        self.assertEqual(scraper.keyword, "test")
        self.assertEqual(len(scraper.results), 0)
    
    def test_get_results(self):
        #test get_results method
        scraper = EkantipurScraper("test")
        results = scraper.get_results()
        self.assertIsInstance(results, list)

if __name__ == '__main__':
    unittest.main()

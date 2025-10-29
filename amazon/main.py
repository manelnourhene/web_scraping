from api_scraping.scraper_api import scrape_amazon_api
from bs4_scraping.bs4_scraper import scrape_amazon_bs4
from utils.ss import save_to_csv

def main():
    print("=== Scraping via API ===")
    api_data = scrape_amazon_api()

    print("=== Scraping via BeautifulSoup ===")
    bs4_data = scrape_amazon_bs4()

    save_to_csv("data/api_results.json", "data/api_results.csv")
    save_to_csv("data/bs4_results.json", "data/bs4_results.csv")

    print("✅ TP terminé : les deux méthodes ont été appliquées avec succès.")

if __name__ == "__main__":
    main()

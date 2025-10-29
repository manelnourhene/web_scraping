import requests
from bs4 import BeautifulSoup
import json
import time
import random

HEADERS = {
    # Headers pour simuler un navigateur
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0",
    "Accept-Language": "fr-FR,fr;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Referer": "https://www.google.com/"
}

# URL de recherche Amazon pour la catégorie "high tech"
BASE_URL = "https://www.amazon.fr/s?k=high+tech"

def scrape_amazon_bs4(pages=2):
    products = []
    for page in range(1, pages + 1):
        print(f"Scraping page {page}...")
        url = f"{BASE_URL}&page={page}"
        response = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(response.text, "lxml")


        items = soup.select(".s-result-item[data-component-type='s-search-result']")
        for item in items:
            name = item.h2.text.strip() if item.h2 else None
            price = item.select_one(".a-price-whole")
            price = price.text.strip().replace(",", ".") if price else None
            rating = item.select_one(".a-icon-alt")
            rating = rating.text.strip() if rating else None
            availability = "Disponible" if item.select_one(".a-button-primary") else "Non spécifié"
            
            products.append({
                "name": name,
                "price": price,
                "description": None,  # description pas visible sur la page liste
                "rating": rating,
                "availability": availability
            })
        time.sleep(random.uniform(1.5, 3.0))

    with open("../data/bs4_results.json", "w", encoding="utf-8") as f:
        json.dump(products, f, ensure_ascii=False, indent=4)
    print(f"[OK] {len(products)} produits enregistrés via BeautifulSoup.")
    return products

if __name__ == "__main__":
    scrape_amazon_bs4()

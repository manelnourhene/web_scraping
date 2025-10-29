import requests
import json
import os

 # Configuration
API_KEY = "bdd757ad1bc9775d26ca5f16f95d7df5" 
CATEGORY = "high tech"

def scrape_amazon_api():
    """Scrape Amazon via RainforestAPI, sinon fallback sur FakeStoreAPI."""
    url = "https://api.rainforestapi.com/request"
    params = {
        "api_key": API_KEY,
        "type": "search",
        "amazon_domain": "amazon.fr",
        "search_term": CATEGORY,
        "category_id": "electronics"
    }

    print("📡 Requête vers l'API Rainforest en cours...")
    response = requests.get(url, params=params)

    # Si erreur HTTP ou clé invalide
    if response.status_code != 200 or "not valid" in response.text.lower():
        print("⚠️ API Rainforest indisponible ou clé invalide. Passage à FakeStoreAPI...")
        return scrape_fakestore_api()

    data = response.json()
    if not data.get("search_results"):
        print("⚠️ Aucun produit trouvé via Rainforest. Passage à FakeStoreAPI...")
        return scrape_fakestore_api()

    products = []
    for item in data.get("search_results", []):
        products.append({
            "name": item.get("title"),
            "price": item.get("price", {}).get("value"),
            "currency": item.get("price", {}).get("currency"),
            "description": item.get("snippet"),
            "rating": item.get("rating"),
            "availability": item.get("availability", "Inconnu"),
            "link": item.get("link")
        })

    save_products(products)
    return products


def scrape_fakestore_api():
    
    url = "https://fakestoreapi.com/products/category/electronics"
    print("📡 Requête vers FakeStoreAPI (secours)...")
    response = requests.get(url)

    if response.status_code != 200:
        print("❌ Erreur FakeStoreAPI :", response.status_code)
        return []

    data = response.json()

    products = []
    for item in data:
        products.append({
            "name": item.get("title"),
            "price": item.get("price"),
            "currency": "USD",
            "description": item.get("description"),
            "rating": item.get("rating", {}).get("rate"),
            "availability": "Disponible",
            "link": item.get("image")
        })

    save_products(products)
    return products


def save_products(products):
    """Sauvegarde dans le dossier data/"""
    output_path = os.path.join(os.path.dirname(__file__), "..", "data", "api_results.json")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(products, f, ensure_ascii=False, indent=4)
    print(f"[OK] {len(products)} produits enregistrés dans {output_path}")


if __name__ == "__main__":
    produits = scrape_amazon_api()

    if produits:
        print("\n--- Exemple de produit ---")
        print(json.dumps(produits[0], indent=2, ensure_ascii=False))
    else:
        print("\n⚠️ Aucun produit disponible.")

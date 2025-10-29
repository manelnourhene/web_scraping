import requests
import urllib.parse
import re
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}


def find_jumia_product_link(query, pause=0.8):
    """
    Recherche sur Jumia DZ sans BeautifulSoup :
    - Envoie une requête HTTP vers la page de recherche.
    - Extrait le premier lien produit à l'aide d'une expression régulière.
    - Si aucun lien trouvé, retourne une recherche Google (fallback).
    """
    base = "https://www.jumia.com.dz"
    search_url = base + "/catalog/?q=" + urllib.parse.quote_plus(query)
    try:
        resp = requests.get(search_url, headers=HEADERS, timeout=10)
        html = resp.text
    except Exception:
        return f"https://www.google.com/search?q={urllib.parse.quote_plus(query + ' site:jumia.com.dz')}"

    time.sleep(pause)

    # --- Extraire le premier lien produit Jumia ---
    # Exemple de structure : <a href="/hp-laptop-15s..." class="core"
    match = re.search(r'<a\s+href="(/[^"]+)"\s+class="core"', html)
    if match:
        relative_link = match.group(1)
        if relative_link.startswith("http"):
            return relative_link
        return base + relative_link

    # Si aucun produit trouvé → fallback Google
    return f"https://www.google.com/search?q={urllib.parse.quote_plus(query + ' site:jumia.com.dz')}"


def normalize_query_for_jumia(title):
    """Nettoie le titre du produit pour améliorer la recherche sur Jumia."""
    t = title.lower()
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    # Enlever les mots inutiles
    t = re.sub(r"\b(for|with|the|and|usb|version|plus|model|series|inch|internal|external|portable)\b", " ", t)
    t = " ".join(t.split())
    # Prendre 2 ou 3 mots-clés max
    return " ".join(t.split()[:3])


def scrape_api(category="informatique", limit=20):
    """
    Récupère les produits depuis FakeStoreAPI et tente de trouver le lien réel sur Jumia.
    Sans utiliser BeautifulSoup.
    """
    url = "https://fakestoreapi.com/products"
    print("[🌐] Connexion à l'API FakeStore...")
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
    except Exception as e:
        print("[❌] Erreur connexion API:", e)
        return []

    if response.status_code != 200:
        print(f"[❌] Erreur {response.status_code} lors de la requête API.")
        return []

    data = response.json()
    results = []
    count = 0

    for item in data:
        title = item.get("title", "")
        if not title:
            continue

        if category not in item.get("category", "").lower() and category not in title.lower():
            continue

        query = normalize_query_for_jumia(title)
        jumia_link = find_jumia_product_link(query)

        results.append({
            "Nom": title,
            "Prix ($)": item.get("price"),
            "Catégorie": item.get("category"),
            "Description": item.get("description"),
            "Recherche utilisée": query,
            "Lien Jumia": jumia_link
        })

        count += 1
        if count >= limit:
            break

    print(f"[✔] {len(results)} produits traités et liés à Jumia (sans BeautifulSoup).")
    return results

import requests
import pandas as pd
import os
import time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup


# === MÉTHODE 1 : SCRAPING VIA API (FakeStoreAPI, simulation) ===
def scrape_api(category="informatique", limit=20):
    """
    Simulation d'une récupération de produits via une API publique.
    Les liens Jumia sont générés dynamiquement à partir du nom du produit.
    """
    url = "https://fakestoreapi.com/products"
    print("[🌐] Connexion à l'API FakeStore...")

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print(f"[❌] Erreur lors de la requête API : {e}")
        return []

    category = category.lower()
    filtered = []

    for item in data:
        if category in item["category"].lower() or category in item["title"].lower():
            # Génération du lien Jumia (simulé)
            encoded_name = urllib.parse.quote(item["title"])
            jumia_link = f"https://www.jumia.com.dz/catalog/?q={encoded_name}"

            filtered.append({
                "Nom": item["title"],
                "Prix ($)": item["price"],
                "Catégorie": item["category"],
                "Description": item["description"],
                "Lien Jumia": jumia_link
            })
        if len(filtered) >= limit:
            break

    print(f"[✔] {len(filtered)} produits trouvés correspondant à '{category}' via l'API.")
    return filtered


# === MÉTHODE 2 : SCRAPING DIRECT (Jumia avec Selenium + BeautifulSoup) ===
def scrape_jumia_informatique(limit=20):
    """
    Récupération des produits directement depuis Jumia (section informatique).
    """
    url = "https://www.jumia.com.dz/ordinateurs-accessoires-informatique/"
    options = Options()
    options.add_argument("--headless=new")  # plus rapide sur Chrome récent
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    print("[ℹ] Lancement du navigateur Chrome (headless)...")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get(url)
    print("[⌛] Chargement de la page...")
    time.sleep(5)

    # Analyse du contenu HTML
    soup = BeautifulSoup(driver.page_source, "html.parser")
    driver.quit()

    products = []
    for item in soup.find_all("article", class_="prd"):
        core = item.find("a", class_="core")

        if not core:
            continue

        name = core.get("data-gtm-name", "N/A")
        brand = core.get("data-gtm-brand", "N/A")
        link = "https://www.jumia.com.dz" + core["href"]

        price_tag = item.find("div", class_="prc")
        price = price_tag.text.strip() if price_tag else "N/A"

        products.append({
            "Nom": name,
            "Prix": price,
            "Marque": brand,
            "Lien": link
        })

        if len(products) >= limit:
            break

    print(f"[✔] {len(products)} produits extraits depuis Jumia.")
    return products


# === SAUVEGARDE DES DONNÉES ===
def save_results(data, json_path, csv_path):
    """
    Sauvegarde des données extraites dans des fichiers JSON et CSV.
    """
    if not data:
        print("[⚠️] Aucune donnée à sauvegarder.")
        return

    os.makedirs(os.path.dirname(json_path), exist_ok=True)

    df = pd.DataFrame(data)
    df.to_json(json_path, orient="records", indent=2, force_ascii=False)
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")

    print(f"[💾] Données sauvegardées dans :\n- {json_path}\n- {csv_path}")


# === MAIN ===
if __name__ == "__main__":
    print("=== 🌍 SCRAPING VIA API (FakeStore Simulation) ===")
    api_results = scrape_api("electronics", limit=20)
    save_results(api_results, "data/api_results.json", "data/api_results.csv")

    print("\n=== 🧠 SCRAPING VIA BeautifulSoup (Jumia) ===")
    bs_results = scrape_jumia_informatique(limit=50)
    save_results(bs_results, "data/bs_results.json", "data/bs_results.csv")

    print("\n=== 📊 ANALYSE COMPARATIVE ===")
    print(f"API : {len(api_results)} produits trouvés")
    print(f"Jumia (scraping direct) : {len(bs_results)} produits trouvés")

    print("\n✅ Exécution terminée.")

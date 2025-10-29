from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

def scrape_jumia_informatique(limit=20):
    """
    Scrape les produits de la catégorie 'Informatique' sur Jumia Algérie.
    Utilise Selenium + BeautifulSoup pour extraire le nom, le prix, la marque et le lien du produit.
    """

    url = "https://www.jumia.com.dz/ordinateurs-accessoires-informatique/"

    # --- Configuration du navigateur ---
    options = Options()
    options.add_argument("--headless")  # exécution sans interface
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    print("[ℹ] Lancement du navigateur Chrome (headless)...")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get(url)

    print("[⌛] Chargement de la page...")
    time.sleep(5)  # attendre le chargement complet (JS inclus)

    soup = BeautifulSoup(driver.page_source, "html.parser")
    driver.quit()

    products = []

    print("[🔍] Extraction des produits en cours...")
    for item in soup.find_all("article", class_="prd"):
        core = item.find("a", class_="core")

        name = core.get("data-gtm-name", "N/A") if core else "N/A"
        brand = core.get("data-gtm-brand", "N/A") if core else "N/A"
        link = "https://www.jumia.com.dz" + core["href"] if core else "N/A"

        # ✅ Récupération du prix visible (et non le data-gtm-price)
        price_tag = item.find("div", class_="prc")
        if price_tag:
            price_text = price_tag.text.strip()
            # Nettoyage du format (ex: "3,900 DA" → "3900")
            price_clean = (
                price_text.replace("DA", "")
                .replace(",", "")
                .replace("\u202f", "")  # espace insécable
                .strip()
            )
        else:
            price_clean = "N/A"

        products.append({
            "Nom": name,
            "Prix (DA)": price_clean,
            "Marque": brand,
            "Lien": link
        })

        if len(products) >= limit:
            break

    # --- Sauvegarde ---
    os.makedirs("data", exist_ok=True)
    df = pd.DataFrame(products)
    df.to_json("data/bs_results.json", orient="records", indent=2, force_ascii=False)
    df.to_csv("data/bs_results.csv", index=False, encoding="utf-8-sig")

    print(f"[✔] {len(df)} produits extraits et enregistrés dans data/bs_results.csv")

    return df

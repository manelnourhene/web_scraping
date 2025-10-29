import pandas as pd
import os
from src.api_scraper import scrape_api_weather
from src.direct_scraper import scrape_weather_direct, scrape_meteo_algérie
from src.utils import save_results

def main():
    # === PARTIE 1 : API (OpenWeatherMap) ===
    print("=== 🌍 SCRAPING VIA API (OpenWeatherMap) ===")
    villes = ["Algiers", "Oran", "Annaba", "Constantine", "Tamanrasset", "Bejaia"]
    
    # Appel correct de la fonction
    api_results = scrape_api_weather(villes)

    # === PARTIE 2 : Scraping direct Météo ===
    print("\n=== 🌦️ SCRAPING DIRECT MÉTÉO ===")
    direct_results = scrape_weather_direct()
    
    # Scraping supplémentaire pour sites algériens
    direct_results += scrape_meteo_algérie()

    # === PARTIE 3 : Sauvegarde et analyse ===
    print("\n=== 💾 SAUVEGARDE DES DONNÉES ===")
    
    if api_results:
        save_results(api_results, "data/api_results.json", "data/api_results.csv")
    
    if direct_results:
        save_results(direct_results, "data/direct_weather_results.json", "data/direct_weather_results.csv")

    # === PARTIE 4 : Analyse comparative ===
    print("\n=== 📊 ANALYSE COMPARATIVE ===")
    print(f"API (OpenWeatherMap) : {len(api_results)} villes")
    print(f"Scraping Direct : {len(direct_results)} sources\n")

    if api_results:
        df_api = pd.DataFrame(api_results)
        print("📈 Aperçu des données API OpenWeather:")
        print(df_api[['ville', 'temperature', 'description', 'humidite']].head())
        
        # Statistiques simples
        temp_moyenne = df_api['temperature'].mean()
        print(f"\n📊 Température moyenne: {temp_moyenne:.1f}°C")

    if direct_results:
        df_direct = pd.DataFrame(direct_results)
        print("\n🌐 Aperçu des données Scraping Direct:")
        print(df_direct.head())

if __name__ == "__main__":
    main()
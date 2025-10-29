import requests
import json
import csv
import os

API_KEY = "428f9f8e453c33d7181059277892a266"  # Ta clé API
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def scrape_api_weather(villes):
    """Récupère les données météo via l'API OpenWeatherMap"""
    resultats = []
    
    print("=== 🌍 SCRAPING VIA API (OpenWeatherMap) ===")
    for ville in villes:
        print(f"[🌤️] Récupération des données météo pour : {ville}")
        params = {
            "q": ville + ",DZ",  # Ajout du pays (Algérie) pour plus de précision
            "appid": API_KEY,
            "units": "metric",
            "lang": "fr"
        }

        try:
            response = requests.get(BASE_URL, params=params)
            if response.status_code == 200:
                data = response.json()
                meteo = {
                    "ville": ville,
                    "pays": data.get("sys", {}).get("country", "N/A"),
                    "temperature": data["main"]["temp"],
                    "temperature_min": data["main"]["temp_min"],
                    "temperature_max": data["main"]["temp_max"],
                    "ressentie": data["main"]["feels_like"],
                    "humidite": data["main"]["humidity"],
                    "pression": data["main"]["pressure"],
                    "description": data["weather"][0]["description"],
                    "vent_vitesse": data["wind"]["speed"],
                    "vent_direction": data["wind"].get("deg", "N/A"),
                    "visibilite": data.get("visibility", "N/A"),
                    "lever_soleil": data["sys"]["sunrise"],
                    "coucher_soleil": data["sys"]["sunset"]
                }
                resultats.append(meteo)
                print(f"[✅] {ville} → {meteo['temperature']}°C, {meteo['description']}")
            else:
                print(f"[❌] Erreur {response.status_code} pour {ville}: {response.json().get('message', 'Unknown error')}")

        except Exception as e:
            print(f"[⚠️] Erreur de connexion pour {ville}: {e}")

    # Sauvegarde des données
    if resultats:
        save_weather_data(resultats)
    else:
        print("[⚠️] Aucune donnée à sauvegarder.")

    return resultats

def save_weather_data(resultats):
    """Sauvegarde les données météo en JSON et CSV"""
    if not os.path.exists("data"):
        os.makedirs("data")

    json_path = "data/api_results.json"
    csv_path = "data/api_results.csv"

    # Sauvegarde JSON
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(resultats, f, indent=4, ensure_ascii=False)

    # Sauvegarde CSV
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        if resultats:
            writer = csv.DictWriter(f, fieldnames=resultats[0].keys())
            writer.writeheader()
            writer.writerows(resultats)

    print(f"[💾] Données sauvegardées dans :\n - {json_path}\n - {csv_path}")
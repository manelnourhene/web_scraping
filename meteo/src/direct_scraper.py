import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

def scrape_weather_direct():
    """
    Scraping direct de sites météo alternatifs (exemple avec weather.com)
    """
    print("=== 🌦️ SCRAPING DIRECT MÉTÉO ===")
    
    # Exemple avec un site météo public (à adapter selon le site cible)
    url = "https://weather.com/fr-DZ/temps/aujour/l/AGXX0001:1:AG"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        print("[🌐] Connexion au site météo...")
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            resultats = []
            
            # Extraction des données météo (structure à adapter selon le site)
            # Ceci est un exemple générique
            ville = "Alger"
            
            # Recherche des éléments météo (sélecteurs à ajuster)
            temperature_elem = soup.find('span', class_=re.compile(r'temperature|temp', re.I))
            description_elem = soup.find('div', class_=re.compile(r'description|phrase', re.I))
            
            if temperature_elem or description_elem:
                meteo_data = {
                    "ville": ville,
                    "source": "Scraping Direct",
                    "temperature": temperature_elem.get_text().strip() if temperature_elem else "N/A",
                    "description": description_elem.get_text().strip() if description_elem else "N/A",
                    "url_source": url
                }
                resultats.append(meteo_data)
                print(f"[✅] Données scrapées pour {ville}")
            else:
                print("[⚠️] Structure du site non reconnue, adaptation nécessaire")
                
            return resultats
        else:
            print(f"[❌] Erreur {response.status_code} lors du scraping direct")
            return []
            
    except Exception as e:
        print(f"[⚠️] Erreur lors du scraping direct: {e}")
        return []

def scrape_meteo_algérie():
    """
    Scraping d'un site météo algérien spécifique
    """
    print("[🇩🇿] Tentative de scraping météo Algérie...")
    # Tu peux ajouter ici des sites météo algériens spécifiques
    # Par exemple: http://www.meteo.dz/
    
    return []  # Retourne une liste vide pour l'instant
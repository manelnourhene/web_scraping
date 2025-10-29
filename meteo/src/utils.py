import pandas as pd
import os
import json

def save_results(data, json_path, csv_path):
    """Sauvegarde les données en JSON et CSV"""
    if not data:
        print("[⚠️] Aucune donnée à sauvegarder.")
        return
    
    os.makedirs("data", exist_ok=True)
    
    # Sauvegarde JSON
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    # Sauvegarde CSV
    df = pd.DataFrame(data)
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    
    print(f"[💾] Données sauvegardées dans :\n - {json_path}\n - {csv_path}")
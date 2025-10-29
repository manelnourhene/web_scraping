import pandas as pd
import json

def save_to_csv(json_path, csv_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    df = pd.DataFrame(data)
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"[OK] Données sauvegardées dans {csv_path}")

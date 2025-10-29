# import json
# import pandas as pd
# import os

# def save_results(data, filename):
#     os.makedirs("data", exist_ok=True)

#     if filename.endswith(".json"):
#         with open(f"data/{filename}", "w", encoding="utf-8") as f:
#             json.dump(data, f, ensure_ascii=False, indent=4)

#     elif filename.endswith(".csv"):
#         df = pd.DataFrame(data)
#         df.to_csv(f"data/{filename}", index=False, encoding="utf-8-sig")

#     print(f"[✔] Résultats enregistrés dans data/{filename}")
import json
import pandas as pd

def save_results(data, json_path, csv_path):
    try:
        pd.DataFrame(data).to_csv(csv_path, index=False)
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"[✔] Résultats enregistrés dans {json_path}")
        print(f"[✔] Résultats enregistrés dans {csv_path}")
    except Exception as e:
        print(f"[✘] Erreur lors de la sauvegarde : {e}")

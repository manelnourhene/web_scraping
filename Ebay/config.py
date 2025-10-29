# === CONFIGURATION EBAY RÉELLE ===
EBAY_CONFIG = {
    'app_id': "manelnou-scraping-SBX-3c58f86bd-bf177418",
    'access_token': "v^1.1#i^1#p^1#r^0#f^0#I^3#t^H4sIAAAAAAAA/...", 
    'endpoint': "https://svcs.sandbox.ebay.com/services/search/FindingService/v1",
    'category_id': '9355',  # Smartphones réels
    'query': 'smartphone',
    'results_per_page': 50
}

OUTPUT_FILES = {
    'json': 'results/ebay_real_products.json',
    'csv': 'results/ebay_real_products.csv'
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "fr-FR,fr;q=0.9",
    "X-EBAY-SOA-SECURITY-APPNAME": "manelnou-scraping-SBX-3c58f86bd-bf177418",
}
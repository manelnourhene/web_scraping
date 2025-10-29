import requests
import json
import time
from config import EBAY_CONFIG, OUTPUT_FILES, HEADERS

class EbayAPIReal:
    def __init__(self):
        self.endpoint = EBAY_CONFIG['endpoint']
        self.app_id = EBAY_CONFIG['app_id']
        self.access_token = EBAY_CONFIG['access_token']
        self.headers = {
            'X-EBAY-SOA-OPERATION-NAME': 'findItemsByKeywords',
            'X-EBAY-SOA-SERVICE-VERSION': '1.13.0',
            'X-EBAY-SOA-REQUEST-DATA-FORMAT': 'JSON',
            'X-EBAY-SOA-SECURITY-APPNAME': self.app_id,
            'X-EBAY-SOA-GLOBAL-ID': 'EBAY-FR',
            **HEADERS
        }
    
    def fetch_real_products(self, keyword="smartphone", limit=50):
        """Récupère les VRAIS produits eBay avec votre token"""
        print(f"🔑 Utilisation de votre App ID: {self.app_id}")
        
        payload = {
            "keywords": keyword,
            "paginationInput": {
                "entriesPerPage": limit,
                "pageNumber": 1
            },
            "itemFilter": [
                {
                    "name": "ListingType", 
                    "value": ["FixedPrice"]
                },
                {
                    "name": "HideDuplicateItems",
                    "value": "true"
                }
            ],
            "sortOrder": "BestMatch"
        }
        
        print("🔄 Connexion à l'API eBay SANDBOX...")
        
        try:
            start_time = time.time()
            response = requests.post(
                self.endpoint, 
                headers=self.headers, 
                json=payload,
                timeout=30
            )
            
            response_time = time.time() - start_time
            print(f"⏱️  Temps de réponse: {response_time:.2f}s")
            print(f"📡 Statut HTTP: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ Réponse API reçue avec succès!")
                return self._parse_real_response(data)
            else:
                print(f"❌ Erreur API: {response.status_code}")
                print(f"📄 Détails: {response.text[:500]}...")
                return []
                
        except requests.exceptions.Timeout:
            print("❌ Timeout - L'API ne répond pas")
            return []
        except Exception as e:
            print(f"❌ Erreur de connexion: {e}")
            return []
    
    def _parse_real_response(self, data):
        """Parse la VRAIE réponse de l'API eBay"""
        try:
            print("🔍 Analyse de la structure de réponse...")
            
            # Debug: voir la structure
            print(f"Clés principales: {list(data.keys())}")
            
            items = []
            
            # Méthode robuste d'extraction
            if 'findItemsByKeywordsResponse' in data:
                response_data = data['findItemsByKeywordsResponse']
                if isinstance(response_data, list) and response_data:
                    search_result = response_data[0].get('searchResult', [{}])
                    if search_result and isinstance(search_result, list):
                        items = search_result[0].get('item', [])
            
            print(f"📦 {len(items)} items bruts extraits")
            
            parsed_items = []
            for i, item in enumerate(items):
                try:
                    parsed_item = self._parse_single_item(item)
                    if parsed_item:
                        parsed_items.append(parsed_item)
                        print(f"✅ Item {i+1} parsé: {parsed_item['price']} {parsed_item['currency']}")
                    
                except Exception as e:
                    print(f"⚠️ Erreur sur l'item {i+1}: {e}")
                    continue
            
            print(f"🎯 {len(parsed_items)} produits réels parsés avec succès!")
            return parsed_items
            
        except Exception as e:
            print(f"❌ Erreur d'analyse globale: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def _parse_single_item(self, item):
        """Parse un seul item eBay"""
        try:
            # Extraction sécurisée du prix
            selling_status = item.get('sellingStatus', {})
            if isinstance(selling_status, list):
                selling_status = selling_status[0] if selling_status else {}
            
            current_price = selling_status.get('currentPrice', {})
            if isinstance(current_price, list):
                current_price = current_price[0] if current_price else {}
            
            price_value = current_price.get('__value__', '0')
            currency = current_price.get('@currencyId', 'USD')
            
            # Extraction du titre
            title = item.get('title', [''])[0] if isinstance(item.get('title'), list) else item.get('title', '')
            
            # Extraction catégorie
            primary_category = item.get('primaryCategory', [{}])
            if isinstance(primary_category, list):
                primary_category = primary_category[0] if primary_category else {}
            category_name = primary_category.get('categoryName', [''])[0] if isinstance(primary_category.get('categoryName'), list) else primary_category.get('categoryName', '')
            
            # Extraction condition
            condition = item.get('condition', [{}])
            if isinstance(condition, list):
                condition = condition[0] if condition else {}
            condition_name = condition.get('conditionDisplayName', ['Non spécifié'])[0] if isinstance(condition.get('conditionDisplayName'), list) else condition.get('conditionDisplayName', 'Non spécifié')
            
            # URL
            item_url = item.get('viewItemURL', [''])[0] if isinstance(item.get('viewItemURL'), list) else item.get('viewItemURL', '')
            
            # Conversion prix
            try:
                price = float(price_value)
            except (ValueError, TypeError):
                price = 0.0
            
            return {
                'item_id': item.get('itemId', [''])[0] if isinstance(item.get('itemId'), list) else item.get('itemId', ''),
                'title': title,
                'category': category_name,
                'price': price,
                'currency': currency,
                'condition': condition_name,
                'item_url': item_url,
                'location': item.get('location', [''])[0] if isinstance(item.get('location'), list) else item.get('location', ''),
                'listing_type': item.get('listingInfo', [{}])[0].get('listingType', [''])[0] if item.get('listingInfo') else ''
            }
            
        except Exception as e:
            print(f"❌ Erreur parsing item: {e}")
            return None
    
    def save_real_data(self, products):
        """Sauvegarde les VRAIES données"""
        if not products:
            print("❌ Aucune donnée à sauvegarder")
            return
        
        try:
            # Sauvegarde JSON
            with open(OUTPUT_FILES['json'], 'w', encoding='utf-8') as f:
                json.dump(products, f, indent=2, ensure_ascii=False, default=str)
            print(f"💾 Données réelles sauvegardées: {OUTPUT_FILES['json']}")
            
            # Sauvegarde CSV
            self._save_to_csv(products)
            
        except Exception as e:
            print(f"❌ Erreur sauvegarde: {e}")
    
    def _save_to_csv(self, products):
        """Sauvegarde en CSV"""
        import csv
        try:
            with open(OUTPUT_FILES['csv'], 'w', newline='', encoding='utf-8') as f:
                if products:
                    writer = csv.DictWriter(f, fieldnames=products[0].keys())
                    writer.writeheader()
                    writer.writerows(products)
            print(f"📊 CSV généré: {OUTPUT_FILES['csv']}")
        except Exception as e:
            print(f"❌ Erreur CSV: {e}")
    
    def display_real_products(self, products, limit=10):
        """Affiche les produits réels"""
        if not products:
            print("❌ Aucun produit à afficher")
            return
        
        print(f"\n📱 PRODUITS EBAY RÉELS (Top {limit}):")
        print("=" * 80)
        
        for i, product in enumerate(products[:limit]):
            print(f"{i+1:2d}. {product['title'][:70]}...")
            print(f"    💰 Prix: {product['price']:8.2f} {product['currency']} | 📍 {product['location'][:30]}")
            print(f"    🏷️  Condition: {product['condition']}")
            print()
import csv
import json
from datetime import datetime

class DataProcessor:
    def __init__(self):
        self.products = []
    
    def add_products(self, products):
        """Ajoute des produits au processeur"""
        self.products.extend(products)
    
    def save_to_csv(self, filename):
        """Sauvegarde les produits en CSV"""
        if not self.products:
            print("❌ Aucune donnée à sauvegarder")
            return
        
        # Nettoyer les données avant sauvegarde
        cleaned_products = []
        for product in self.products:
            cleaned_product = {}
            for key, value in product.items():
                # Convertir toutes les valeurs en string et nettoyer
                if isinstance(value, list):
                    cleaned_product[key] = ', '.join(str(v) for v in value) if value else ""
                else:
                    cleaned_product[key] = str(value) if value is not None else ""
            cleaned_products.append(cleaned_product)
        
        fieldnames = cleaned_products[0].keys()
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(cleaned_products)
            
            print(f"✅ Données sauvegardées en CSV: {filename}")
            print(f"📊 Total d'enregistrements: {len(cleaned_products)}")
        except Exception as e:
            print(f"❌ Erreur lors de la sauvegarde CSV: {e}")
    
    def get_total_products(self):
        """Retourne le nombre total de produits"""
        return len(self.products)
    
    def _clean_value(self, value):
        """Nettoie et convertit une valeur en string"""
        if value is None:
            return ""
        if isinstance(value, list):
            return ', '.join(str(v) for v in value) if value else ""
        return str(value)
    
    def filter_by_price_range(self, min_price, max_price):
        """Filtre les produits par fourchette de prix"""
        filtered = []
        for product in self.products:
            try:
                price = float(product['price']) if product['price'] else 0
                if min_price <= price <= max_price:
                    filtered.append(product)
            except (ValueError, TypeError):
                continue
        return filtered
    
    def sort_by_price(self, ascending=True):
        """Trie les produits par prix"""
        def get_price(product):
            try:
                return float(product['price']) if product['price'] else 0
            except (ValueError, TypeError):
                return 0
        
        return sorted(self.products, key=get_price, reverse=not ascending)
    
    def display_products_table(self, products=None, limit=10):
        """Affiche les produits sous forme de tableau"""
        if products is None:
            products = self.products
        
        products_to_display = products[:limit]
        
        print(f"\n{'='*100}")
        print(f"{'TITRE':<50} {'PRIX':<12} {'CONDITION':<20} {'ID':<15}")
        print(f"{'='*100}")
        
        for product in products_to_display:
            # Nettoyer toutes les valeurs pour l'affichage
            title = self._clean_value(product['title'])
            title = title[:47] + '...' if len(title) > 50 else title
            
            price = self._clean_value(product['price'])
            currency = self._clean_value(product['currency'])
            price_display = f"{price} {currency}"
            
            condition = self._clean_value(product['condition'])
            condition = condition[:17] + '...' if len(condition) > 20 else condition
            
            item_id = self._clean_value(product['item_id'])
            item_id = item_id[:12] + '...' if len(item_id) > 15 else item_id
            
            print(f"{title:<50} {price_display:<12} {condition:<20} {item_id:<15}")
        
        if len(products) > limit:
            print(f"... et {len(products) - limit} autres produits")
        print(f"{'='*100}")
    
    def display_price_range_products(self, min_price, max_price, limit=5):
        """Affiche les produits d'une fourchette de prix spécifique"""
        filtered = self.filter_by_price_range(min_price, max_price)
        print(f"\n🎯 PRODUITS ENTRE {min_price} ET {max_price} USD ({len(filtered)} produits):")
        self.display_products_table(filtered, limit)
    
    def get_basic_stats(self):
        """Retourne des statistiques basiques"""
        if not self.products:
            return {}
        
        prices = []
        for p in self.products:
            try:
                price = float(p['price']) if p['price'] else 0
                if price > 0:
                    prices.append(price)
            except (ValueError, TypeError):
                continue
        
        conditions = {}
        currencies = {}
        
        for product in self.products:
            condition = self._clean_value(product['condition'])
            conditions[condition] = conditions.get(condition, 0) + 1
            
            currency = self._clean_value(product['currency'])
            currencies[currency] = currencies.get(currency, 0) + 1
        
        return {
            'total_products': len(self.products),
            'price_stats': {
                'min': min(prices) if prices else 0,
                'max': max(prices) if prices else 0,
                'average': sum(prices) / len(prices) if prices else 0
            },
            'conditions_distribution': conditions,
            'currencies_distribution': currencies
        }
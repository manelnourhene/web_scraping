from ebay_api import EbayAPIReal
import os

def main():
    print("=== SCRAPING EBAY RÉEL ===")
    print("🔗 Connexion avec votre VRAI token eBay...")
    
    # Création dossier results
    os.makedirs('results', exist_ok=True)
    
    # Initialisation API
    ebay_api = EbayAPIReal()
    
    # Récupération données RÉELLES
    print("\n1. 📡 Récupération des données eBay SANDBOX...")
    real_products = ebay_api.fetch_real_products(keyword="iPhone", limit=20)
    
    if not real_products:
        print("❌ Aucune donnée réelle récupérée - Vérifiez votre token et App ID")
        return
    
    print(f"\n✅ SUCCÈS: {len(real_products)} PRODUITS RÉELS eBay!")
    
    # Affichage
    ebay_api.display_real_products(real_products, limit=10)
    
    # Sauvegarde
    ebay_api.save_real_data(real_products)
    
    # Statistiques réelles
    if real_products:
        prices = [p['price'] for p in real_products if p['price'] > 0]
        if prices:
            avg_price = sum(prices) / len(prices)
            print(f"\n📈 STATISTIQUES RÉELLES:")
            print(f"   • Produits trouvés: {len(real_products)}")
            print(f"   • Prix moyen: {avg_price:.2f} {real_products[0]['currency']}")
            print(f"   • Fourchette: {min(prices):.2f} - {max(prices):.2f}")
            print(f"   • Total valeur: {sum(prices):.2f} {real_products[0]['currency']}")
    
    print(f"\n🎯 TERMINÉ! Données sauvegardées dans 'results/'")

if __name__ == "__main__":
    main()
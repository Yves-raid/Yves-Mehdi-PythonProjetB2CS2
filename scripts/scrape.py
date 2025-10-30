# scrape.py
import requests
import time
import argparse
from parsers import get_category_links, parse_list_page, parse_product_page
from utils import write_csv, download_file, ensure_directory, clean_filename
from settings import BASE_URL, HEADERS, DEFAULT_DELAY, CSV_OUTPUT_DIR, IMAGES_OUTPUT_DIR, TEST_OUTPUT_DIR

def scrape_category(category_url, category_name, delay=DEFAULT_DELAY, test_mode=False):
    """Scrape tous les livres d'une catégorie"""
    all_books = []
    current_url = category_url
    
    output_dir = TEST_OUTPUT_DIR if test_mode else CSV_OUTPUT_DIR
    images_dir = TEST_OUTPUT_DIR if test_mode else IMAGES_OUTPUT_DIR
    
    while current_url:
        print(f"Scraping page: {current_url}")
        
        response = requests.get(current_url, headers=HEADERS)
        response.raise_for_status()
        
        # Parser la page liste
        product_urls, next_page_url = parse_list_page(response.text, current_url)
        
        for product_url in product_urls:
            try:
                # Télécharger et parser la page produit
                product_response = requests.get(product_url, headers=HEADERS)
                product_response.raise_for_status()
                
                book_data = parse_product_page(product_response.text, product_url)
                all_books.append(book_data)
                print(f"  ✓ {book_data['title']}")
                
                # Télécharger l'image - CHEMIN CORRIGÉ
                if book_data['image_url']:
                    image_filename = f"{book_data['upc'] or clean_filename(book_data['title'][:50])}.jpg"
                    # Chemin corrigé sans duplication de dossier
                    image_path = f"{images_dir}/{category_name}/{image_filename}"
                    
                    success = download_file(book_data['image_url'], image_path)
                    if success:
                        print(f"    📸 Image sauvegardée: {image_path}")
                    else:
                        print(f"    ❌ Erreur image: {book_data['image_url']}")
                
                time.sleep(delay)
                
            except Exception as e:
                print(f"  ✗ Erreur sur {product_url}: {e}")
        
        # Passer à la page suivante
        current_url = next_page_url
        if current_url:
            time.sleep(delay)
    
    return all_books

def main():
    """Fonction principale avec arguments"""
    parser = argparse.ArgumentParser(description='Scraper Books to Scrape')
    parser.add_argument('--test', action='store_true', help='Mode test (limité)')
    parser.add_argument('--delay', type=float, default=DEFAULT_DELAY, help='Délai entre requêtes')
    parser.add_argument('--category', type=str, help='Catégorie spécifique à scraper')
    
    args = parser.parse_args()
    
    print("🚀 Démarrage du scraper Books to Scrape")
    
    # Créer les répertoires - CHEMINS CORRIGÉS
    output_dir = TEST_OUTPUT_DIR if args.test else CSV_OUTPUT_DIR
    images_dir = TEST_OUTPUT_DIR if args.test else IMAGES_OUTPUT_DIR
    
    # Chemins directs sans sous-dossier en double
    ensure_directory(output_dir)
    ensure_directory(images_dir)
    
    # Récupérer les catégories
    print("📚 Récupération des catégories...")
    categories = get_category_links()
    
    # Filtrer par catégorie si spécifiée
    if args.category:
        categories = [(name, url) for name, url in categories if args.category.lower() in name.lower()]
        if not categories:
            print(f"❌ Catégorie '{args.category}' non trouvée")
            return
    
    print(f"🎯 {len(categories)} catégories trouvées")
    
    # Limiter en mode test
    if args.test:
        categories = categories[:2]
        print(f"🧪 Mode test - scraping {len(categories)} catégories")
    
    for category_name, category_url in categories:
        print(f"\n📖 Scraping catégorie: {category_name}")
        print(f"🔗 URL: {category_url}")
        
        try:
            books = scrape_category(category_url, category_name, args.delay, args.test)
            print(f"✅ {len(books)} livres trouvés dans {category_name}")
            
            # Sauvegarder en CSV - CHEMIN CORRIGÉ
            csv_filename = f"{output_dir}/{category_name}.csv"  # Pas de sous-dossier csv/
            write_csv(books, csv_filename)
            print(f"💾 CSV sauvegardé: {csv_filename}")
            
        except Exception as e:
            print(f"❌ Erreur avec la catégorie {category_name}: {e}")
        
        print("⏳ Pause entre les catégories...")
        time.sleep(args.delay * 2)

if __name__ == "__main__":
    main()
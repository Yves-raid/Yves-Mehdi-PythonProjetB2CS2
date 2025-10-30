# parsers.py
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from settings import BASE_URL, HEADERS
import requests

def get_category_links(homepage_url=BASE_URL):
    """Récupère tous les liens de catégories depuis la page d'accueil"""
    response = requests.get(homepage_url, headers=HEADERS)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'html.parser')
    category_links = []
    
    category_elements = soup.select('.side_categories ul li ul li a')
    
    for element in category_elements:
        category_name = element.get_text(strip=True)
        category_url = element.get('href')
        full_url = urljoin(homepage_url, category_url)
        category_links.append((category_name, full_url))
    
    return category_links

def parse_list_page(html_content, base_url):
    """Parse une page liste et retourne les URLs des produits + page suivante"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # URLs des produits
    product_urls = []
    product_elements = soup.select('h3 a')
    
    for element in product_elements:
        link = element.get('href')
        full_url = urljoin(base_url, link)
        product_urls.append(full_url)
    
    # URL de la page suivante
    next_button = soup.select_one('li.next a')
    next_page_url = None
    if next_button:
        next_page = next_button.get('href')
        next_page_url = urljoin(base_url, next_page)
    
    return product_urls, next_page_url

def parse_product_page(html_content, product_url):
    """Parse une page produit et retourne les données"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Extraction des données
    title_element = soup.find('h1')
    title = title_element.get_text(strip=True) if title_element else None
    
    price_element = soup.select_one('.price_color')
    price = price_element.get_text(strip=True) if price_element else None
    
    availability_element = soup.select_one('.availability')
    availability = availability_element.get_text(strip=True) if availability_element else None
    
    # Rating
    rating_element = soup.select_one('.star-rating')
    rating = 0
    if rating_element:
        rating_classes = rating_element.get('class', [])
        rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
        for class_name in rating_classes:
            if class_name in rating_map:
                rating = rating_map[class_name]
                break
    
    # Informations du tableau
    upc = None
    product_type = None
    price_excl_tax = None
    price_incl_tax = None
    tax = None
    availability_text = None
    num_reviews = None
    
    table = soup.find('table', class_='table table-striped')
    if table:
        rows = table.find_all('tr')
        for row in rows:
            th = row.find('th')
            if th:
                th_text = th.get_text(strip=True)
                td = row.find('td')
                td_text = td.get_text(strip=True) if td else None
                
                if 'UPC' in th_text:
                    upc = td_text
                elif 'Product Type' in th_text:
                    product_type = td_text
                elif 'Price (excl. tax)' in th_text:
                    price_excl_tax = td_text
                elif 'Price (incl. tax)' in th_text:
                    price_incl_tax = td_text
                elif 'Tax' in th_text:
                    tax = td_text
                elif 'Availability' in th_text:
                    availability_text = td_text
                elif 'Number of reviews' in th_text:
                    num_reviews = td_text
    
    # URL de l'image
    image_element = soup.select_one('.item.active img')
    image_url = None
    if image_element:
        image_relative_url = image_element.get('src')
        image_url = urljoin(product_url, image_relative_url) if image_relative_url else None
    
    return {
        'title': title,
        'price': price,
        'availability': availability,
        'rating': rating,
        'upc': upc,
        'product_type': product_type,
        'price_excl_tax': price_excl_tax,
        'price_incl_tax': price_incl_tax,
        'tax': tax,
        'availability_text': availability_text,
        'num_reviews': num_reviews,
        'image_url': image_url,
        'product_url': product_url
    }
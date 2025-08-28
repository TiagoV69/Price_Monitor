import requests
from bs4 import BeautifulSoup
import re # Este modulo es de expresiones regulares para limpiar los precios

def scrape_product_data(url: str):
    """
    Visita una URL de producto, extrae el título y el precio.
    
    OJITOOP: Los selectores de CSS son específicos para Amazon.com
    y pueden cambiar. Esto es la parte más frágil del scraper.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
        "DNT": "1", # Do Not Track Request Header
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1"
    }

    try:
        # peticion para obtener el HTML
        response = requests.get(url, headers=headers)
        response.raise_for_status() # Lanza un error si la petición falla (ej. 404)

        # se analiza el HTML con Beautiful Soup
        soup = BeautifulSoup(response.content, "lxml")

        #  extrae el titulo del producto
        # El tItulo en Amazon suele estar en un <span> con el id 'productTitle'
        title_element = soup.find(id="productTitle")
        title = title_element.get_text(strip=True) if title_element else None

        # extraemos el precio en Amazon es mas maluco, a menudo en un <span> con clase 'a-price-whole' o similar
        price_text = None
        price_element = soup.select_one(".a-price .a-offscreen") #  este es como un selector mas robusto
        if price_element:
            price_text = price_element.get_text(strip=True)
        
        price = None
        if price_text:
            # limpiamos el precio: quitamos simbolos de moneda y comas
            cleaned_price = re.sub(r'[^\d.]', '', price_text)
            if cleaned_price:
                price = float(cleaned_price)

        return {"name": title, "price": price}

    except requests.exceptions.RequestException as e:
        print(f"Error al hacer la petición a {url}: {e}")
        return None
    except Exception as e:
        print(f"Ocurrió un error inesperado al scrapear {url}: {e}")
        return None
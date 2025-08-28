from app.services.scraper import scrape_product_data

# URL de ejemplo de Amazon.com
test_url = "https://www.amazon.com/-/es/PlayStation%C2%AE5-console-slim-PlayStation-5/dp/B0CL61F39H?crid=2Y3OW5KFNV6HB&dib=eyJ2IjoiMSJ9.uZ5H2BR2hXfTo8WhlBZpxOjdRR4Uqax56lIS3XHlfULXX3E9-JgT-Ctq1sZLQJBYnBrHKalKotDy4na1ZKogNMVxx8sY0H4R9rHu23N_REI0H4N8YOyT2Q_qP_mqmvtL2njimQQ8K8YgZ6jpMPEfx8xc-MeIqckju0buTYPtG8-WnedCEyzq9n4di99iieYy-ZBHHPvF_WszlRdUEcj3JStJkUt590hE-rq_bIZeXqs.uqTkfuKQ0ODcTt4TeyzIVWI6FrY5j79oWrfRt0xIp5k&dib_tag=se&keywords=playstation%2B5&qid=1755801435&sprefix=p%2Caps%2C127&sr=8-1&th=1" 

print(f"Iniciando scraping para: {test_url}")
data = scrape_product_data(test_url)

if data:
    print("\n--- ¡Datos extraídos exitosamente! ---")
    print(f"Nombre: {data.get('name')}")
    print(f"Precio: {data.get('price')}")
    print("-------------------------------------")
else:
    print("\n--- Falló la extracción de datos ---")
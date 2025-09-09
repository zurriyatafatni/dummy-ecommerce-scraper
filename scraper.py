import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "http://books.toscrape.com/catalogue/category/books/fiction_10/index.html"
products = []

for page in range(1, 3):  # only 2 pages for demo
    url = BASE_URL.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    for product in soup.select(".product_pod"):
        title = product.h3.a["title"]
        price = product.select_one(".price_color").text
        stock = product.select_one(".availability").text.strip()
        
        products.append({
            "title": title,
            "price": price,
            "stock": stock
        })

# Save to CSV
df = pd.DataFrame(products)
df.to_csv("products.csv", index=False)

print("Scraping complete. Saved to products.csv")

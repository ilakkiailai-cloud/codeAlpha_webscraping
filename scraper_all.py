import requests
from bs4 import BeautifulSoup
import csv
import time

all_books = []

for page in range(1, 51):
    if page == 1:
        url = "http://books.toscrape.com/index.html"
    else:
        url = f"http://books.toscrape.com/catalogue/page-{page}.html"
    
    print(f"Scraping page {page}/50...")
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    print(f"  Status: {response.status_code}")
    
    soup = BeautifulSoup(response.text, "lxml")
    found = soup.find_all("article", class_="product_pod")
    print(f"  Books found: {len(found)}")

    for book in found:
        title = book.find("h3").find("a")["title"]
        price = book.find("p", class_="price_color").get_text(strip=True)
        rating = book.find("p", class_="star-rating")["class"][1]
        all_books.append({
            "page": page,
            "title": title,
            "price": price,
            "rating": rating
        })

    time.sleep(1)

with open("all_books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["page","title","price","rating"])
    writer.writeheader()
    writer.writerows(all_books)

print(f"DONE! Total: {len(all_books)} books saved!")

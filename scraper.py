import requests
from bs4 import BeautifulSoup
import csv

url = "http://books.toscrape.com"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
print("Status:", response.status_code)

soup = BeautifulSoup(response.text, "lxml")
books = []

for book in soup.find_all("article", class_="product_pod"):
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").get_text(strip=True)
    rating = book.find("p", class_="star-rating")["class"][1]
    books.append({"title": title, "price": price, "rating": rating})
    print(f"{title[:40]} | {price} | {rating}")

with open("books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price", "rating"])
    writer.writeheader()
    writer.writerows(books)

print(f"Done! {len(books)} books saved to books.csv")

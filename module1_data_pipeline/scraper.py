import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time
import csv

categories = {
    "Mystery": "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html",
    "Romance": "https://books.toscrape.com/catalogue/category/books/romance_8/index.html",
    "Historical Fiction": "https://books.toscrape.com/catalogue/category/books/historical-fiction_4/index.html"
}

all_books = []

for category, url in categories.items():

    print("\nScraping category:", category)
    category_count = 0

    while url:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text
            rating = book.find("p", class_="star-rating")["class"][1]
            availability = book.find("p", class_="availability").get_text(strip=True)
            book_url = urljoin(url, book.h3.a["href"])

            all_books.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Availability": availability,
                "Category": category,
                "Book_URL": book_url
            })

            category_count += 1

        next_page = soup.select_one("li.next a")

        if next_page:
            url = urljoin(url, next_page["href"])
            time.sleep(1)
        else:
            url = None

    print("Books collected:", category_count)

print("\nTotal books collected:", len(all_books))

# Save collected books into a CSV file
columns = [
    "Title",
    "Price",
    "Rating",
    "Availability",
    "Category",
    "Book_URL"
]

with open("data/raw_books.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(all_books)

print("Data saved successfully to data/raw_books.csv")

print("\nFirst 5 records:")

for book in all_books[:5]:
    print(book)
import csv

exchange_rate = 115

rating_values = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

cleaned_books = []
seen_books = set()

total_records = 0
missing_records = 0
duplicate_records = 0
invalid_records = 0

# Read the raw data
with open("data/raw_books.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for book in reader:
        total_records += 1

        # Remove unnecessary spaces
        book = {
            key: (value or "").strip()
            for key, value in book.items()
        }

        # Check missing values
        if not all(book.values()):
            missing_records += 1
            continue

        # Check duplicate books
        if book["Book_URL"] in seen_books:
            duplicate_records += 1
            continue

        # Convert price and rating
        try:
            price_gbp = float(book["Price"].replace("£", ""))
            rating = rating_values[book["Rating"]]

            if price_gbp < 0:
                raise ValueError("Invalid price")

        except (ValueError, KeyError):
            invalid_records += 1
            continue

        price_inr = round(price_gbp * exchange_rate, 2)

        cleaned_books.append({
            "Title": book["Title"],
            "Price_GBP": price_gbp,
            "Price_INR": price_inr,
            "Rating": rating,
            "Availability": book["Availability"],
            "Category": book["Category"],
            "Book_URL": book["Book_URL"]
        })

        seen_books.add(book["Book_URL"])

# Save the cleaned data
columns = [
    "Title",
    "Price_GBP",
    "Price_INR",
    "Rating",
    "Availability",
    "Category",
    "Book_URL"
]

with open("data/cleaned_books.csv", "w",
          newline="", encoding="utf-8-sig") as file:

    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(cleaned_books)

# Display cleaning summary
print("Data Cleaning Summary")
print("-" * 35)

print("Total raw records:", total_records)
print("Missing records removed:", missing_records)
print("Duplicate records removed:", duplicate_records)
print("Invalid records removed:", invalid_records)
print("Total cleaned records:", len(cleaned_books))

print("\nData saved to data/cleaned_books.csv")

print("\nFirst 5 cleaned records:")

for book in cleaned_books[:5]:
    print(book)
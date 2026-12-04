import sqlite3
import csv

# Connect to the database
conn = sqlite3.connect("data/bookstore.db")
cursor = conn.cursor()

# Enable foreign key constraints
cursor.execute("PRAGMA foreign_keys = ON")

# Create tables using the SQL schema
with open("module1_data_pipeline/schema.sql", "r") as file:
    cursor.executescript(file.read())

print("Database tables created successfully")

# Read the cleaned CSV file
with open("data/cleaned_books.csv", "r",
          encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    for book in reader:

        # Insert category
        cursor.execute("""
            INSERT OR IGNORE INTO categories (category_name)
            VALUES (?)
        """, (book["Category"],))

        # Get the category ID
        cursor.execute("""
            SELECT category_id
            FROM categories
            WHERE category_name = ?
        """, (book["Category"],))

        category_id = cursor.fetchone()[0]

        # Insert book details
        cursor.execute("""
            INSERT OR IGNORE INTO books (
                title,
                price_gbp,
                price_inr,
                rating,
                availability,
                book_url,
                category_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            book["Title"],
            float(book["Price_GBP"]),
            float(book["Price_INR"]),
            int(book["Rating"]),
            book["Availability"],
            book["Book_URL"],
            category_id
        ))

# Save database changes
conn.commit()

# Count categories
cursor.execute("SELECT COUNT(*) FROM categories")
total_categories = cursor.fetchone()[0]

# Count books
cursor.execute("SELECT COUNT(*) FROM books")
total_books = cursor.fetchone()[0]

print("\nDatabase Summary")
print("-" * 35)
print("Total categories:", total_categories)
print("Total books:", total_books)

# Display book count by category
cursor.execute("""
    SELECT categories.category_name, COUNT(books.book_id)
    FROM categories
    JOIN books
        ON categories.category_id = books.category_id
    GROUP BY categories.category_id
    ORDER BY categories.category_id
""")

print("\nBooks by category:")

for category, count in cursor.fetchall():
    print(category, ":", count)

conn.close()

print("\nDatabase saved to data/bookstore.db")
import sqlite3
import csv
from pathlib import Path

# Connect to the existing database
conn = sqlite3.connect("data/bookstore.db")
cursor = conn.cursor()

# Create a folder for query results
output_folder = Path("reports/sql_results")
output_folder.mkdir(parents=True, exist_ok=True)

# Read SQL queries
with open("module1_data_pipeline/queries.sql", "r") as file:
    sql_code = file.read()

queries = sql_code.split(";")

query_number = 0

for query in queries:

    query = query.strip()

    if not query:
        continue

    query_number += 1

    print("\nQuery", query_number)
    print("-" * 50)

    cursor.execute(query)

    rows = cursor.fetchall()

    columns = [column[0] for column in cursor.description]

    print("Columns:", columns)

    # Display the first 5 results
    for row in rows[:5]:
        print(row)

    print("Total results:", len(rows))

    # Save complete results to CSV
    file_path = output_folder / f"query_{query_number}.csv"

    with open(file_path, "w", newline="",
              encoding="utf-8-sig") as file:

        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)

    print("Results saved to:", file_path)

conn.close()

print("\nAll SQL queries executed successfully")
# Bookstore Data Analytics & AI Support Assistant

## Project Overview

This project focuses on collecting book data from a website, processing the collected data, storing it in a database and performing data analysis.

The project is divided into three modules:

- Data Pipeline
- Data Analytics and Machine Learning
- AI Support Assistant

## Module 1: Data Pipeline

The first module collects book information from Books to Scrape using Python, Requests and BeautifulSoup.

Website: https://books.toscrape.com/

### Tools Used

- Python 3.14
- Requests
- BeautifulSoup
- CSV
- SQLite
- SQL
- VS Code

### Data Collection

Book information was collected from three categories:

| Category | Number of Books |
|---|---:|
| Mystery | 32 |
| Romance | 35 |
| Historical Fiction | 26 |
| Total | 93 |

Pagination was implemented to collect books from multiple pages.

### Data Cleaning

The collected data was checked for missing values, duplicates and invalid records. Prices were converted from GBP to INR using a fixed demonstration exchange rate of 115 INR per GBP. Book ratings were converted from text into numerical values.

All 93 records passed the cleaning checks.

Python's built-in CSV library was used because a Windows Application Control policy prevented Pandas from loading in the local environment.

### Database

The cleaned data was stored in a SQLite database containing two tables:

- categories
- books

Primary and foreign keys were used to establish a relationship between the tables.

### SQL Analysis

Eight SQL queries were executed using filtering, sorting, joins and aggregate functions.

### Key Findings

- Romance contains the highest number of books.
- Romance has the highest average price of INR 3902.38.
- Mystery has the lowest average price of INR 3647.69.
- 35 books are priced below INR 3000.
- 19 books have ratings of four or above and are priced below INR 4000.

### How to Run

Install the required libraries:

`python -m pip install -r requirements.txt`

Run the scripts in the following order:

1. `python module1_data_pipeline/scraper.py`
2. `python module1_data_pipeline/data_cleaning.py`
3. `python module1_data_pipeline/database.py`
4. `python module1_data_pipeline/run_queries.py`

The collected data, cleaned data and SQLite database are stored in the data folder. SQL query results are available in the reports/sql_results folder.

## Project Status

- Module 1: Completed implementation
- Module 2: Pending
- Module 3: Pending

This project uses a practice bookstore website for educational and portfolio purposes.
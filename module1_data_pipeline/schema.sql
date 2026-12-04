CREATE TABLE IF NOT EXISTS categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    price_gbp REAL NOT NULL CHECK (price_gbp >= 0),
    price_inr REAL NOT NULL CHECK (price_inr >= 0),
    rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    availability TEXT NOT NULL,
    book_url TEXT NOT NULL UNIQUE,
    category_id INTEGER NOT NULL,

    FOREIGN KEY (category_id)
        REFERENCES categories(category_id)
);
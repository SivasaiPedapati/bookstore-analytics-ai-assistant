-- Query 1: Display all books
SELECT * FROM books;


-- Query 2: Find books priced below Rs. 3000
SELECT title, price_inr, rating
FROM books
WHERE price_inr < 3000
ORDER BY price_inr;


-- Query 3: Find highly rated and affordable books
SELECT title, price_inr, rating
FROM books
WHERE rating >= 4 AND price_inr < 4000
ORDER BY rating DESC, price_inr;


-- Query 4: Find the top 5 most expensive books
SELECT title, price_inr
FROM books
ORDER BY price_inr DESC
LIMIT 5;


-- Query 5: Display books with their category names
SELECT b.title, c.category_name, b.price_inr, b.rating
FROM books b
JOIN categories c
ON b.category_id = c.category_id;


-- Query 6: Calculate average price by category
SELECT c.category_name,
       ROUND(AVG(b.price_inr), 2) AS average_price
FROM books b
JOIN categories c
ON b.category_id = c.category_id
GROUP BY c.category_name
ORDER BY average_price DESC;


-- Query 7: Count books in each category
SELECT c.category_name,
       COUNT(b.book_id) AS total_books
FROM categories c
JOIN books b
ON c.category_id = b.category_id
GROUP BY c.category_name
ORDER BY total_books DESC;


-- Query 8: Find minimum and maximum prices
SELECT c.category_name,
       MIN(b.price_inr) AS minimum_price,
       MAX(b.price_inr) AS maximum_price
FROM books b
JOIN categories c
ON b.category_id = c.category_id
GROUP BY c.category_name;
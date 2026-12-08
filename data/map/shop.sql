-- The sample shop's products table for the map week (MAP tasks 19 and 20).
-- Synthetic data, made up for the course kit. Load it into the map database:
--   docker exec -i genai-lab-postgres-1 psql -U genai -d map < ~/genai-kit/data/map/shop.sql
-- Running it again replaces the table with a fresh copy.

DROP TABLE IF EXISTS products;

CREATE TABLE products (
    sku          TEXT PRIMARY KEY,
    name         TEXT NOT NULL,
    category     TEXT NOT NULL,
    price_rupees INTEGER NOT NULL,
    stock        INTEGER NOT NULL,
    rating       NUMERIC(2,1),
    added_on     DATE NOT NULL
);

INSERT INTO products (sku, name, category, price_rupees, stock, rating, added_on) VALUES
    ('KIT-001', 'Steel Water Bottle 1L', 'kitchen', 649, 42, 4.5, DATE '2021-03-14'),
    ('KIT-002', 'Non-stick Frying Pan 26cm', 'kitchen', 1299, 8, 4.2, DATE '2020-07-02'),
    ('KIT-003', 'Steel Lunch Box 3-tier', 'kitchen', 899, 5, 4.4, DATE '2022-01-19'),
    ('KIT-004', 'Ceramic Mug Set of 4', 'kitchen', 799, 25, 4.0, DATE '2019-11-08'),
    ('KIT-005', 'Pressure Cooker 5L', 'kitchen', 2499, 3, 4.6, DATE '2023-05-27'),
    ('KIT-006', 'Glass Storage Jars Set of 6', 'kitchen', 1149, 17, 3.9, DATE '2024-02-11'),
    ('KIT-007', 'Steel Spice Box', 'kitchen', 549, 31, 4.3, DATE '2019-06-23'),
    ('ELE-001', 'Wireless Mouse', 'electronics', 799, 60, 4.1, DATE '2021-09-30'),
    ('ELE-002', 'Bluetooth Speaker', 'electronics', 2999, 14, 4.3, DATE '2022-12-05'),
    ('ELE-003', 'Noise-cancelling Headphones', 'electronics', 12999, 6, 4.7, DATE '2024-08-17'),
    ('ELE-004', 'USB-C Charger 65W', 'electronics', 1899, 40, 4.4, DATE '2023-03-03'),
    ('ELE-005', '27-inch Monitor', 'electronics', 18499, 4, 4.5, DATE '2025-01-22'),
    ('ELE-006', 'Laptop 14-inch 16GB', 'electronics', 49999, 2, 4.6, DATE '2025-10-09'),
    ('ELE-007', 'Smartwatch Strap', 'electronics', 399, 85, 3.8, DATE '2020-04-12'),
    ('BOO-001', 'Python for Beginners', 'books', 499, 22, 4.6, DATE '2019-02-14'),
    ('BOO-002', 'The Data Cookbook', 'books', 899, 9, 4.2, DATE '2021-07-21'),
    ('BOO-003', 'Short Stories for Long Trains', 'books', 299, 50, 4.0, DATE '2020-10-30'),
    ('BOO-004', 'Learning SQL Step by Step', 'books', 649, 13, 4.4, DATE '2023-06-08'),
    ('BOO-005', 'A Field Guide to Birds', 'books', 1199, 7, 4.8, DATE '2022-09-15'),
    ('BOO-006', 'Children''s Picture Atlas', 'books', 349, 0, 4.5, DATE '2024-11-01'),
    ('CLO-001', 'Cotton Shirt', 'clothing', 999, 34, 4.0, DATE '2021-04-04'),
    ('CLO-002', 'Rain Jacket', 'clothing', 2499, 12, 4.3, DATE '2022-06-18'),
    ('CLO-003', 'Running Shoes', 'clothing', 3499, 19, 4.5, DATE '2023-08-25'),
    ('CLO-004', 'Wool Socks Pack of 3', 'clothing', 449, 70, 4.1, DATE '2019-12-12'),
    ('CLO-005', 'Denim Jacket', 'clothing', 2999, 5, 4.2, DATE '2024-03-29'),
    ('CLO-006', 'Kids'' Raincoat', 'clothing', 1099, 23, 4.4, DATE '2025-06-14'),
    ('CLO-007', 'Hoodie', 'clothing', 1499, 41, 3.7, DATE '2020-01-26'),
    ('GAR-001', 'Steel Garden Trowel', 'garden', 349, 28, 4.1, DATE '2020-03-18'),
    ('GAR-002', 'Watering Can 10L', 'garden', 599, 16, 4.0, DATE '2021-05-07'),
    ('GAR-003', 'Tomato Seeds', 'garden', 99, 200, 4.3, DATE '2022-02-22'),
    ('GAR-004', 'Folding Garden Chair', 'garden', 1799, 9, 3.9, DATE '2023-04-15'),
    ('GAR-005', 'Hose Pipe 15m', 'garden', 1349, 11, 4.2, DATE '2024-07-03'),
    ('GAR-006', 'Plant Pots Set of 5', 'garden', 699, 37, 4.6, DATE '2026-02-10'),
    ('SPO-001', 'Yoga Mat', 'sports', 899, 45, 4.4, DATE '2020-08-08'),
    ('SPO-002', 'Cricket Bat', 'sports', 2799, 8, 4.5, DATE '2021-11-11'),
    ('SPO-003', 'Football', 'sports', 799, 26, 4.1, DATE '2022-04-30'),
    ('SPO-004', 'Badminton Racket Pair', 'sports', 1299, 14, 4.0, DATE '2023-10-20'),
    ('SPO-005', 'Steel Dumbbells 5kg Pair', 'sports', 1999, 6, 4.7, DATE '2025-03-05'),
    ('SPO-006', 'Cycling Helmet', 'sports', 2299, 10, 4.3, DATE '2026-07-19'),
    ('SPO-007', 'Skipping Rope', 'sports', 249, 90, 3.6, DATE '2019-09-02');

SELECT count(*) AS products_loaded FROM products;

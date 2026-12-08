-- DataDesk's schema: the staging table and the five tables the model may read.
-- load_shop.py runs this file first, so it must run again safely on a database that already has the tables.
-- Columns, types, keys and NOT NULL come from ~/genai-kit/data/shop/README.md ("The five tables").

-- TODO(task 8): DROP TABLE IF EXISTS for all six tables (children first: returns, order_lines, orders,
-- products, customers, raw_sales), so a second run starts clean.

-- The staging table: the CSV's ten columns, all text. COPY fills it; load.sql cleans it into the five tables.
-- It stays in the database but outside ALLOWED_TABLES: the model never reads it.
CREATE TABLE raw_sales (
    invoice      text,
    stock_code   text,
    description  text,
    quantity     text,
    invoice_date text,
    price        text,
    customer_id  text,
    country      text,
    sheet        text,
    sheet_row    text
);

-- TODO(task 8): customers   (customer_id, country)
-- TODO(task 8): products    (stock_code, description)
-- TODO(task 8): orders      (invoice_no, customer_id, ordered_at, country, is_cancelled)
-- TODO(task 8): order_lines (line_id, invoice_no, stock_code, quantity, unit_price)
-- TODO(task 8): returns     (return_id, invoice_no, stock_code, quantity, returned_on, reason)
-- Each with its primary key, the foreign keys between them and NOT NULL as the README says.

-- TODO(task 8): the five indexes for joins and filters named in task 8, step 5.

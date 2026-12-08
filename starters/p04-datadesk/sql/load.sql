-- Cleans raw_sales into the five tables. load_shop.py runs it after COPY has filled raw_sales.
-- The rules and the order come from ~/genai-kit/data/shop/README.md ("The three load rules").

-- TODO(task 8): one DELETE on raw_sales for the three rules:
--   1. the first sheet's rows dated from 2010-12-01 (the overlap with the second sheet)
--   2. invoices starting with A (bad-debt adjustments)
--   3. rows with price 0 (stock adjustments and free lines)

-- TODO(task 8): INSERT ... SELECT into customers, then products, then orders, then order_lines,
-- in that order (each table's foreign keys need the rows before it). Stock codes become
-- upper(trim(stock_code)); text columns are cast to the README's types; MIN() decides where
-- one customer, product or invoice has more than one value. returns.csv is loaded by load_shop.py.

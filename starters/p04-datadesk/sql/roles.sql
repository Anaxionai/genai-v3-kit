-- The read-only role that runs the model's SQL. Run it as genai:
--   docker exec -i genai-lab-postgres-1 psql -U genai -d datadesk < sql/roles.sql
-- On a second run "role already exists" is expected; the statements after it still run.

-- TODO(task 14): create the login role datadesk_reader with the lab practice password (task 14, step 1).
-- TODO(task 14): GRANT SELECT on exactly the five allowed tables (never raw_sales).
-- TODO(task 14): the role's two settings: a 15-second statement_timeout and read-only transactions.

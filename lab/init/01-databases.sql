-- The course databases, created once when the lab's PostgreSQL starts with an empty volume.
-- PostgreSQL runs this file itself (it is mounted into /docker-entrypoint-initdb.d).
-- To run it again: docker compose --profile db down -v, then docker compose --profile db up -d.
--
--   map         the map week's shop table (load ~/genai-kit/data/map/shop.sql into it)
--   datadesk    P4 DataDesk
--   docanswer   P5 DocAnswer Pro, P11 DocAnswer live
--   refunddesk  P6 RefundDesk (LangGraph checkpoints and store too), P10
--   capstone    your capstone
-- Each one gets the vector extension (pgvector), so any of them can store embeddings.

CREATE DATABASE map OWNER genai;
CREATE DATABASE datadesk OWNER genai;
CREATE DATABASE docanswer OWNER genai;
CREATE DATABASE refunddesk OWNER genai;
CREATE DATABASE capstone OWNER genai;

\connect map
CREATE EXTENSION IF NOT EXISTS vector;
\connect datadesk
CREATE EXTENSION IF NOT EXISTS vector;
\connect docanswer
CREATE EXTENSION IF NOT EXISTS vector;
\connect refunddesk
CREATE EXTENSION IF NOT EXISTS vector;
\connect capstone
CREATE EXTENSION IF NOT EXISTS vector;

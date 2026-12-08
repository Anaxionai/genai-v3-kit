-- DocAnswer live: users, history, the answer cache and feedback, in the docanswer database.
-- Apply it (Git Bash, lab running):
--   docker exec -i genai-lab-postgres-1 psql -U genai -d docanswer < auth.sql
-- Write each statement so a second run does no harm (IF NOT EXISTS), because you apply this file
-- again in tasks 8 and 19 and on Cloud SQL.

-- TODO(task 7): users (username text primary key, team text not null, password_hash text not null).

-- TODO(task 7): history (id bigserial primary key, username text references users, question text,
-- answer text, sources text, created_at timestamptz default now()).

-- TODO(task 8): answer_cache (key text primary key, team, question, answer, sources,
-- created_at timestamptz default now(), hits int default 0).

-- TODO(task 19): ALTER TABLE history ADD COLUMN IF NOT EXISTS for trace_id, route, cache_hit,
-- latency_ms and cost_inr.

-- TODO(task 19): feedback (trace_id text, username text references users, rating smallint
-- (1 or -1, a CHECK), comment text, created_at timestamptz default now()).

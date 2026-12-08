-- DocAnswer Pro's index in the lab's docanswer database (pgvector).
-- Apply it: docker exec -i genai-lab-postgres-1 psql -U genai -d docanswer < schema.sql

-- TODO(task 8): documents: doc_id (the primary key), team, title, pages, file_hash.

-- TODO(task 8): chunks: id (the primary key, "<doc_id>#<n>"), doc_id referencing documents ON DELETE CASCADE,
-- team, title, heading, page, text, embedding vector(768), content_hash.

-- TODO(task 8): an index on chunks(team), and an HNSW index on the embedding for cosine distance.

-- TODO(task 9): the generated tsv column on chunks (from heading and text) and its GIN index.

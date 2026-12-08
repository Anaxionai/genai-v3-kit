"""One way to open the docanswer database: DATABASE_URL, with pgvector's types registered. Given."""

import os


def connect():
    """Open DATABASE_URL with psycopg and register pgvector, so vectors go in and out as numpy arrays.

    Call it for every connection: register_vector works per connection.
    """
    import psycopg
    from pgvector.psycopg import register_vector

    conn = psycopg.connect(os.environ["DATABASE_URL"])
    register_vector(conn)
    return conn

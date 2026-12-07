import psycopg

from pgvector.psycopg import register_vector
from app.database import get_connection

def insert_chunks(chunks):
    conn = get_connection()
    register_vector(conn)

    query = """
        INSERT INTO code_chunks (
            chunk_type, chunk_name, file_path,
            start_line, end_line, content,
            embedding, repository_url
        )
        VALUES (
            %(chunk_type)s, %(chunk_name)s, %(file_path)s,
            %(start_line)s, %(end_line)s, %(content)s,
            %(embedding)s, %(repository_url)s
        );
    """

    try:
        with conn.cursor() as cur:
            cur.executemany(query, chunks)

        conn.commit()

        print("Chunks inserted into database successfully")

    except psycopg.Error as e:
        conn.rollback()
        print(f"Chunks insertion failed, rolled back: {e}")
        raise

    finally:
        conn.close()

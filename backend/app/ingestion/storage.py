import psycopg

from pgvector.psycopg import register_vector
from app.database import get_connection
from pgvector import Vector

def insert_chunks(chunks):
    conn = get_connection()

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
        register_vector(conn)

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


def search_chunks(query_embedding: list[float], repository_url: str, limit: int = 5):
    conn = get_connection()

    search_query = """
        SELECT
            chunk_name,
            file_path,
            start_line,
            end_line,
            content,
            embedding <=> %s AS distance,
            id
        FROM code_chunks
        WHERE repository_url = %s
        ORDER BY distance
        LIMIT %s;
    """

    try:
        register_vector(conn)

        with conn.cursor() as cur:
            cur.execute(search_query, (Vector(query_embedding), repository_url, limit))
            
            results = cur.fetchall()

            return results

    except psycopg.Error as e:
        print(f"Semantic search failed: {e}")
        raise

    finally:
        conn.close()

def search_chunks_by_keyword(user_query: str, repository_url: str, limit: int = 5):
    conn = get_connection()

    search_query = """
        SELECT
            chunk_name,
            file_path,
            start_line,
            end_line,
            content
        FROM code_chunks
        WHERE repository_url = %s
        AND (
            chunk_name ILIKE %s
            OR content ILIKE %s
        )
        LIMIT %s;
    """

    try:
        with conn.cursor() as cur:
            cur.execute(search_query, (repository_url, f"%{user_query}%", f"%{user_query}%", limit))

            results = cur.fetchall()

            return results

    except psycopg.Error as e:
        print(f"Keyword search failed: {e}")
        raise

    finally:
        conn.close()


def search_chunks_by_fts(user_query: str, repository_url: str, limit: int = 5):
    conn = get_connection()

    search_query = """
        SELECT
            chunk_name,
            file_path,
            start_line,
            end_line,
            content,
            ts_rank(
                search_vector,
                plainto_tsquery('simple', %s)
            ) AS rank,
            id
        FROM code_chunks
        WHERE repository_url = %s
        AND search_vector @@ plainto_tsquery('simple', %s)
        ORDER BY rank DESC
        LIMIT %s;
    """

    try:
        with conn.cursor() as cur:
            cur.execute(search_query, (user_query, repository_url, user_query, limit))

            results = cur.fetchall()

            return results
    except psycopg.Error as e:
        print(f"FTS failed: {e}")
        raise

    finally:
        conn.close()

def reciprocal_rank_fusion(semantic_results: list[tuple], zoekt_results: list[tuple], k=60):
    scores = {}
    chunk_data = {}

    for rank, result in enumerate(semantic_results, start=1):
        identity = result[-1]

        score = 1 / (k + rank)

        scores[identity] = score
        chunk_data[identity] = result

    for rank, result in enumerate(zoekt_results, start=1):
        identity = result[-1]
        
        score = 1 / (k + rank)

        scores[identity] = scores.get(identity, 0) + score
        chunk_data.setdefault(identity, result)

    ranked_results = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    final_results = []

    for identity, score in ranked_results:
        final_results.append({
            "chunk": chunk_data[identity],
            "rrf_score": score
        })
    
    return final_results
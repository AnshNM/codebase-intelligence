import psycopg

from pgvector.psycopg import register_vector
from app.database import get_connection
from pgvector import Vector


def replace_repository_chunks(chunks, repository_url):
    if not chunks:
        raise ValueError("Cannot replace repository with empty chunks")

    for chunk in chunks:
        if chunk["repository_url"] != repository_url:
            raise ValueError("Repository URL mismatch")

        if chunk.get("embedding") is None:
            raise ValueError("Missing embedding")

    conn = get_connection()

    delete_query = """
        DELETE FROM code_chunks
        WHERE repository_url = %s;
    """

    insert_query = """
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
        with conn.transaction():
            register_vector(conn)

            with conn.cursor() as cur:
                cur.execute(delete_query, (repository_url,))

                deleted_count = cur.rowcount

                cur.executemany(insert_query, chunks)

        print(f"Old chunks deleted: {deleted_count}")
        print(f"New chunks inserted: {len(chunks)}")
        print("Repository indexed successfully")

    except Exception as e:
        print(f"Repository indexing failed: {e}")
        raise

    finally:
        conn.close()


def search_chunks(
    query_embedding: list[float],
    repository_url: str,
    limit: int = 5
):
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
            cur.execute(
                search_query,
                (Vector(query_embedding), repository_url, limit)
            )

            results = cur.fetchall()

            return results

    except psycopg.Error as e:
        print(f"Semantic search failed: {e}")
        raise

    finally:
        conn.close()


def reciprocal_rank_fusion(
    semantic_results: list[tuple],
    zoekt_results: list[tuple],
    k=60
):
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
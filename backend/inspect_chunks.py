from app.database import get_connection

repository_url = "https://github.com/expressjs/express"

conn = get_connection()

try:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT
                COUNT(*),
                COUNT(embedding),
                COUNT(*) - COUNT(embedding),
                COUNT(DISTINCT file_path)
            FROM code_chunks
            WHERE repository_url = %s;
        """, (repository_url,))

        total, embedded, missing, files = cur.fetchone()

        print("Total chunks:", total)
        print("Embedded chunks:", embedded)
        print("Missing embeddings:", missing)
        print("Distinct files:", files)

        cur.execute("""
            SELECT chunk_name, start_line, end_line
            FROM code_chunks
            WHERE repository_url = %s
              AND file_path LIKE '%%lib/application.js'
            ORDER BY start_line;
        """, (repository_url,))

        print("\n--- APPLICATION CHUNKS ---")

        for row in cur.fetchall():
            print(row)

finally:
    conn.close()
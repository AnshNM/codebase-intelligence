import requests
from pathlib import Path

from app.database import get_connection

ZOEKT_URL = "http://localhost:6070/api/search"


def search_code(query: str):
    response = requests.post(
        ZOEKT_URL,
        json={"Q": query},
        timeout=30
    )

    response.raise_for_status()

    return response.json()

def map_zoekt_results_to_chunks(zoekt_results, repository_url, repo_path):
    files = zoekt_results.get("Result", {}).get("Files") or []

    if not files:
        return []

    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, chunk_name, file_path,
                       start_line, end_line, content
                FROM code_chunks
                WHERE repository_url = %s;
                """,
                (repository_url,)
            )
            chunks = cur.fetchall()

        matched_chunks = {}

        chunks_by_file = {}

        for chunk in chunks:
            chunk_id, name, path, start, end, content = chunk

            relative_path = Path(path).resolve().relative_to(
                Path(repo_path).resolve()
            )

            chunks_by_file.setdefault(str(relative_path), []).append(chunk)


        for file in files:
            zoekt_path = file["FileName"]

            file_chunks = chunks_by_file.get(zoekt_path, [])

            for match in file["LineMatches"]:
                line_number = match["LineNumber"]
                zoekt_score = match["Score"]

                for chunk in file_chunks:
                    chunk_id, name, path, start, end, content = chunk

                    if start <= line_number <= end:
                        if chunk_id not in matched_chunks:
                            matched_chunks[chunk_id] = {
                                "data": (
                                    name,
                                    path,
                                    start,
                                    end,
                                    content,
                                    zoekt_score,
                                    chunk_id
                                ),
                                "score": zoekt_score
                            }
                        else:
                            matched_chunks[chunk_id]["score"] = max(
                                matched_chunks[chunk_id]["score"],
                                zoekt_score
                            )

        ranked_chunks = sorted(
            matched_chunks.values(),
            key=lambda item: item["score"],
            reverse=True
        )

        return [item["data"] for item in ranked_chunks]

    finally:
        conn.close()
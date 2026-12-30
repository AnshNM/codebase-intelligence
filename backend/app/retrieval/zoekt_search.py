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

def map_zoekt_results_to_chunks(zoekt_results, repository_url, repo_path, query):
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
                        if name == "res.send":
                            print("\n--- EXACT MATCH TRACE ---")
                            print("Zoekt file:", zoekt_path)
                            print("Database file:", path)
                            print("Matched line:", line_number)
                            print("Chunk range:", start, end)
                            print("Score:", zoekt_score)
                            print("Chunk ID:", chunk_id)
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
            key=lambda item: (
                item["data"][0] == query.strip(),
                item["score"]
            ),
            reverse=True
        )

        print("\n--- ZOEKT DIAGNOSTICS ---")

        print("Total matched files:", len(files))
        print("Total mapped chunks:", len(ranked_chunks))

        for file in files:
            if file["FileName"] == "lib/response.js":
                print("\nFound lib/response.js in raw results")

        for match in file["LineMatches"]:
            print(
                "Line:", match["LineNumber"],
                "Score:", match["Score"]
            )

        print("\n--- RES.SEND RANK ---")

        for rank, item in enumerate(ranked_chunks, start=1):
            if item["data"][0] == "res.send":
                print(
                    "Rank:", rank,
                    "File:", item["data"][1],
                    "Score:", item["score"]
                )

        return [item["data"] for item in ranked_chunks]

    finally:
        conn.close()
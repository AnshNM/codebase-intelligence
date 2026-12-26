from app.retrieval.zoekt_search import (
    search_code,
    map_zoekt_results_to_chunks
)

from app.ingestion.storage import (
    search_chunks,
    reciprocal_rank_fusion
)

from app.embeddings.gemini_embeddings import generate_query_embedding


repository_url = "https://github.com/expressjs/express"
query = "createApplication"

query_embedding = generate_query_embedding(query)

semantic_results = search_chunks(
    query_embedding,
    repository_url,
    20
)

zoekt_raw_results = search_code(query)

zoekt_results = map_zoekt_results_to_chunks(
    zoekt_raw_results,
    repository_url,
    "../../gemini-api-practice/sample_repo"
)

final_results = reciprocal_rank_fusion(
    semantic_results,
    zoekt_results
)

for rank, item in enumerate(final_results[:5], start=1):
    chunk = item["chunk"]

    print(f"\nRank: {rank}")
    print("Chunk:", chunk[0])
    print("File:", chunk[1])
    print("Lines:", chunk[2], "-", chunk[3])
    print("RRF Score:", item["rrf_score"])
from app.embeddings.gemini_embeddings import generate_query_embedding

from app.retrieval.zoekt_search import (
    search_code,
    map_zoekt_results_to_chunks
)

from app.ingestion.storage import (
    search_chunks,
    reciprocal_rank_fusion
)


def retrieve_chunks(query, repository_url, repo_path, limit=5):

    # Generate query embedding
    query_embedding = generate_query_embedding(query)

    # Semantic search
    semantic_results = search_chunks(
        query_embedding,
        repository_url,
        20
    )

    # Zoekt search
    zoekt_raw_results = search_code(query)

    zoekt_results = map_zoekt_results_to_chunks(
        zoekt_raw_results, repository_url, repo_path
    )

    print("\n--- SEMANTIC RESULTS ---")
    for i, result in enumerate(semantic_results[:10], start=1):
        print(i, result[0], result[1], result[2], result[3])

    print("\n--- ZOEKT RESULTS ---")
    for i, result in enumerate(zoekt_results[:10], start=1):
        print(i, result[0], result[1], result[2], result[3])


    # zoekt_results = map_zoekt_results_to_chunks(
    #     zoekt_raw_results,
    #     repository_url,
    #     repo_path
    # )

    # Hybrid retrieval using RRF
    final_results = reciprocal_rank_fusion(
        semantic_results,
        zoekt_results
    )

    return final_results[:limit]
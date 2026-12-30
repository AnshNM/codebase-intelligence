from app.embeddings.gemini_embeddings import generate_query_embedding

from app.retrieval.zoekt_search import (
    search_code,
    map_zoekt_results_to_chunks
)

from app.ingestion.storage import (
    search_chunks,
    reciprocal_rank_fusion
)

from app.retrieval.query_processor import extract_identifiers


def retrieve_all_strategies(query, repository_url, repo_path):

    # Generate query embedding
    query_embedding = generate_query_embedding(query)

    # Semantic search
    semantic_results = search_chunks(
        query_embedding,
        repository_url,
        20
    )

    # Extract identifiers for lexical search
    identifiers = extract_identifiers(query)

    lexical_query = identifiers[0] if identifiers else query

    # Zoekt search
    zoekt_raw_results = search_code(lexical_query)

    zoekt_results = map_zoekt_results_to_chunks(
        zoekt_raw_results,
        repository_url,
        repo_path,
        lexical_query
    )
    

    # Hybrid retrieval using RRF
    hybrid_results = reciprocal_rank_fusion(
        semantic_results,
        zoekt_results
    )

    return {
        "semantic": semantic_results,
        "zoekt": zoekt_results,
        "hybrid": hybrid_results
    }


def retrieve_chunks(query, repository_url, repo_path, limit=5):

    results = retrieve_all_strategies(
        query,
        repository_url,
        repo_path
    )

    return results["hybrid"][:limit]
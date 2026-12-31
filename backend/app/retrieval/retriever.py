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

def deduplicate_chunks(chunks, limit=20):
    if limit <= 0:
        return []

    seen = set()
    unique_chunks = []

    for chunk in chunks:
        content = chunk[4].strip()

        if content not in seen:
            seen.add(content)
            unique_chunks.append(chunk)

        if len(unique_chunks) == limit:
            break

    return unique_chunks

        
def retrieve_all_strategies(query, repository_url, repo_path):

    # Generate query embedding
    query_embedding = generate_query_embedding(query)

    # Semantic search
    semantic_candidates = search_chunks(
        query_embedding,
        repository_url,
        50
    )

    semantic_results = deduplicate_chunks(
        semantic_candidates,
        limit=20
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


def retrieve_chunks(query, repository_url, repo_path, limit=10):

    results = retrieve_all_strategies(
        query,
        repository_url,
        repo_path
    )

    return results["hybrid"][:limit]
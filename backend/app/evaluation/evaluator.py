from pathlib import Path
from app.evaluation.metrics import (
    hit_at_k,
    recall_at_k,
    reciprocal_rank
)

from app.retrieval.retriever import retrieve_all_strategies

def normalize_chunk(chunk, repo_path):
    chunk_name = chunk[0]
    file_path = chunk[1]

    relative_file_path = Path(file_path).relative_to(repo_path).as_posix()

    return (relative_file_path, chunk_name)



def evaluate_query(retrieved_chunks, expected_chunks, k=5):
    hit_at_k_value = hit_at_k(retrieved_chunks, expected_chunks, k)

    recall_at_k_value = recall_at_k(retrieved_chunks, expected_chunks, k)

    reciprocal_rank_value = reciprocal_rank(retrieved_chunks, expected_chunks, k)

    return {
        "hit_at_k": hit_at_k_value,
        "recall_at_k": recall_at_k_value,
        "reciprocal_rank": reciprocal_rank_value
    }

def normalize_results(results, repo_path):
    normalized_semantic = []

    for result in results["semantic"]:
        normalized_semantic.append(normalize_chunk(result, repo_path))

    normalized_zoekt = []

    for result in results["zoekt"]:
        normalized_zoekt.append(normalize_chunk(result, repo_path))

    normalized_hybrid = []

    for result in results["hybrid"]:
        normalized_hybrid.append(normalize_chunk(result["chunk"], repo_path))

    return {
        "semantic": normalized_semantic,
        "zoekt": normalized_zoekt,
        "hybrid": normalized_hybrid
    }    


def evaluate_strategies(query, expected_chunks, repository_url, repo_path, k=5):
    results = retrieve_all_strategies(query, repository_url, repo_path)

    normalized_results = normalize_results(results, repo_path)

    scores = {}

    for strategy, chunks in normalized_results.items():
        scores[strategy] = evaluate_query(chunks, expected_chunks, k)

    return scores


def evaluate_dataset(dataset, repository_url, repo_path, k=5):
    if not dataset:
        raise ValueError("Evaluation dataset is empty")

    totals = {
        "semantic": {"hit_at_k": 0, "recall_at_k": 0, "reciprocal_rank": 0},
        "zoekt": {"hit_at_k": 0, "recall_at_k": 0, "reciprocal_rank": 0},
        "hybrid": {"hit_at_k": 0, "recall_at_k": 0, "reciprocal_rank": 0}
    }


    for entry in dataset:
        query = entry["query"]
        expected_chunks = entry["expected_chunks"]

        scores = evaluate_strategies(query, expected_chunks, repository_url, repo_path, k)

        print(f"\nQuery: {query}")
        print(f"Category: {entry['category']}")

        for strategy, metrics in scores.items():
            print(
                f"{strategy:<10} "
                f"Hit: {metrics['hit_at_k']} | "
                f"Recall: {metrics['recall_at_k']:.3f} | "
                f"RR: {metrics['reciprocal_rank']:.3f}"
            )

        for strategy, metrics in scores.items():
            for metric, value in metrics.items():
                totals[strategy][metric] += value


    for strategy, metrics in totals.items():
        for metric in metrics:
            totals[strategy][metric] /= len(dataset)

    return totals

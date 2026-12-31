from app.evaluation.triage_dataset import (
    NATURAL_TRIAGE_DATASET,
    prepare_triage_dataset
)
from app.evaluation.evaluator import evaluate_dataset

repository_url = "https://github.com/expressjs/express"
repo_path = "../../gemini-api-practice/sample_repo"

dataset = prepare_triage_dataset(NATURAL_TRIAGE_DATASET)

k = 10

results = evaluate_dataset(
    dataset,
    repository_url,
    repo_path,
    k
)

for strategy, metrics in results.items():
    print(f"\n--- {strategy.upper()} ---")
    print(f"Hit Rate@{k}: {metrics['hit_at_k']:.4f}")
    print(f"Recall@{k}: {metrics['recall_at_k']:.4f}")
    print(f"MRR@{k}: {metrics['reciprocal_rank']:.4f}")
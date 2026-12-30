from app.evaluation.dataset import EVALUATION_DATASET
from app.evaluation.evaluator import evaluate_dataset

repository_url = "https://github.com/expressjs/express"
repo_path = "../../gemini-api-practice/sample_repo"

k = 5

results = evaluate_dataset(
    EVALUATION_DATASET,
    repository_url,
    repo_path,
    k
)

print("\n--- RETRIEVAL EVALUATION ---")
print("Total queries:", len(EVALUATION_DATASET))
print("K:", k)

for strategy, metrics in results.items():
    print(f"\n--- {strategy.upper()} ---")
    print(f"Hit Rate@{k}: {metrics['hit_at_k']:.4f}")
    print(f"Recall@{k}: {metrics['recall_at_k']:.4f}")
    print(f"MRR@{k}: {metrics['reciprocal_rank']:.4f}")
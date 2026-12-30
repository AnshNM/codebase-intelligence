from app.retrieval.retriever import retrieve_all_strategies
from app.evaluation.evaluator import normalize_results

repository_url = "https://github.com/expressjs/express"
repo_path = "../../gemini-api-practice/sample_repo"

queries = [
    "Where is a new Express application created?",
    "Where is middleware registered in the application?",
    "res.send"
]

for query in queries:
    print(f"\nQUERY: {query}")

    results = retrieve_all_strategies(
        query,
        repository_url,
        repo_path
    )

    normalized = normalize_results(results, repo_path)

    for strategy in ["semantic", "zoekt"]:
        print(f"\n--- {strategy.upper()} ---")

        for rank, chunk in enumerate(
            normalized[strategy][:20], start=1
        ):
            print(rank, chunk)
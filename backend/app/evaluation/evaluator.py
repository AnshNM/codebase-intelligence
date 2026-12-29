EVALUATION_DATASET = [
    {
        "query": "createApplication",
        "category": "identifier",
        "expected_chunks": [
            ("lib/express.js", "createApplication")
        ]
    },
    {
        "query": "app.handle",
        "category": "identifier",
        "expected_chunks": [
            ("lib/application.js", "app.handle")
        ]
    },
    {
        "query": "app.listen",
        "category": "identifier",
        "expected_chunks": [
            ("lib/application.js", "app.listen")
        ]
    },
    {
        "query": "res.send",
        "category": "identifier",
        "expected_chunks": [
            ("lib/response.js", "res.send")
        ]
    },
    {
        "query": "Where is a new Express application created?",
        "category": "natural_language",
        "expected_chunks": [
            ("lib/express.js", "createApplication")
        ]
    },
    {
        "query": "Where are incoming HTTP requests handled by the application?",
        "category": "natural_language",
        "expected_chunks": [
            ("lib/application.js", "app.handle")
        ]
    },
    {
        "query": "How does Express start listening for incoming connections?",
        "category": "natural_language",
        "expected_chunks": [
            ("lib/application.js", "app.listen")
        ]
    },
    {
        "query": "Where is middleware registered in the application?",
        "category": "natural_language",
        "expected_chunks": [
            ("lib/application.js", "app.use")
        ]
    },
    {
        "query": "Where are application settings enabled and disabled?",
        "category": "multi_target",
        "expected_chunks": [
            ("lib/application.js", "app.enable"),
            ("lib/application.js", "app.disable")
        ]
    },
    {
        "query": "Where are application settings checked for enabled or disabled status?",
        "category": "multi_target",
        "expected_chunks": [
            ("lib/application.js", "app.enabled"),
            ("lib/application.js", "app.disabled")
        ]
    }
]


from pathlib import Path
from app.evaluation.metrics import (
    hit_at_k,
    recall_at_k,
    reciprocal_rank
)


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

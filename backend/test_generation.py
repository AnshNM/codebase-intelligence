from app.retrieval.retriever import retrieve_chunks

from app.retrieval.context_builder import build_context
from app.generation.gemini_generator import generate_answer

repository_url = "https://github.com/expressjs/express"
repo_path = "../../gemini-api-practice/sample_repo"

query = "createApplication"

retrieved_chunks = retrieve_chunks(
    query,
    repository_url,
    repo_path
)

context = build_context(retrieved_chunks)

answer = generate_answer(query, context)

print("Question: ", query)
print("Answer: ", answer)
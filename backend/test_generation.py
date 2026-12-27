from app.retrieval.retriever import retrieve_chunks

from app.retrieval.context_builder import build_context
from app.generation.gemini_generator import generate_answer

from app.generation.citation_validator import (
    validate_citations,
    resolve_citations,
    get_citation_status
)

import time

repository_url = "https://github.com/expressjs/express"
repo_path = "../../gemini-api-practice/sample_repo"

query = "createApplication"

start = time.perf_counter()
retrieved_chunks = retrieve_chunks(query, repository_url, repo_path)
print(f"Retrieval: {time.perf_counter() - start:.3f}s")

start = time.perf_counter()

context, src_map = build_context(retrieved_chunks)

print(f"Context building: {time.perf_counter() - start:.3f}s")

start = time.perf_counter()
answer = generate_answer(query, context)

print(f"Generation: {time.perf_counter() - start:.3f}s")

start = time.perf_counter()

validation_result = validate_citations(answer, src_map)

resolved_citations = resolve_citations(validation_result, src_map)

citation_status = get_citation_status(validation_result)

print(f"Citation processing: {time.perf_counter() - start:.3f}s")

print("\nAnswer:\n", answer)

print("\nCitation validation:")
print(validation_result)

print("\nResolved citations:")
for citation in resolved_citations:
    print(citation)

print("\nInvalid citations:")
print(validation_result["invalid"])


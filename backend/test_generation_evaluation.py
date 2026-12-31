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

queries = [
    "How does Express initialize an application and its default configuration?",

    "How does Express handle incoming HTTP requests?",

    "Trace the execution flow from application creation to middleware registration and request dispatch.",

    "How does Express distinguish ordinary middleware from mounted sub-applications?",

    "How does Express implement JWT refresh-token rotation internally?"
]


for query in queries:
    print("\n" + "=" * 70)
    print("QUERY:", query)

    retrieved_chunks = retrieve_chunks(
        query,
        repository_url,
        repo_path,
        limit=10
    )

    for k in [5, 10]:
        print(f"\n--- K = {k} ---")

        selected_chunks = retrieved_chunks[:k]

        context, src_map = build_context(selected_chunks)

        print("Context size:", len(context), "characters")

        start = time.perf_counter()

        answer = generate_answer(query, context)

        generation_time = time.perf_counter() - start

        validation_result = validate_citations(answer, src_map)

        resolved_citations = resolve_citations(
            validation_result, src_map
        )

        citation_status = get_citation_status(validation_result)

        print(f"Generation time: {generation_time:.3f}s")

        print("\nAnswer:")
        print(answer)

        print("\nCitation status:", citation_status)

        print("\nResolved citations:")
        for citation in resolved_citations:
            print(citation)
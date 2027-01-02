from app.retrieval.retriever import retrieve_chunks

from app.retrieval.context_builder import build_context
from app.generation.gemini_generator import generate_answer

from app.generation.citation_validator import (
    validate_citations,
    resolve_citations,
    get_citation_status
)



def answer_question(query, repository_url, repo_path, limit):
    retrieved_chunks = retrieve_chunks(
        query, repository_url, repo_path, limit
    )

    context, src_map = build_context(retrieved_chunks)

    answer = generate_answer(query, context)

    validation_result = validate_citations(answer, src_map)

    resolved_citations = resolve_citations(validation_result, src_map)

    citation_status = get_citation_status(validation_result)

    return {
        "answer": answer,
        "citations": resolved_citations,
        "citation_status": citation_status
    }



repository_url = "https://github.com/expressjs/express"
repo_path = "../../gemini-api-practice/sample_repo"

query = "createApplication"

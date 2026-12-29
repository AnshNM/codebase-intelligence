from app.retrieval.retriever import retrieve_chunks
from app.retrieval.context_builder import build_context
from app.generation.gemini_generator import generate_triage_report
from app.generation.citation_validator import (
    validate_citations,
    resolve_citations,
    get_citation_status
)

def triage_issue(issue_title, issue_description, repository_url, repo_path):
    query = f"{issue_title}\n{issue_description}"

    retrieved_chunks = retrieve_chunks(query, repository_url, repo_path)

    for i, result in enumerate(retrieved_chunks, start=1):
        chunk = result["chunk"]

        print(f"\nResult {i}")
        print("Name:", chunk[0])
        print("File:", chunk[1])
        print("Lines:", chunk[2], "-", chunk[3])
        print("RRF Score:", result["rrf_score"])

    context, src_map = build_context(retrieved_chunks)

    answer = generate_triage_report(issue_title, issue_description, context)

    validation_result = validate_citations(answer, src_map)

    resolved_citations = resolve_citations(validation_result, src_map)

    citation_status = get_citation_status(validation_result)

    return {
        "answer": answer,
        "citations": resolved_citations,
        "citation_status": citation_status
    }


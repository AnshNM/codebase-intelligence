from app.retrieval.retriever import retrieve_chunks
from app.retrieval.context_builder import build_context
from app.generation.gemini_generator import generate_triage_report
from app.generation.citation_validator import (
    validate_citations,
    resolve_citations,
    get_citation_status
)

def triage_issue(issue_title, issue_description, repository_url, repo_path, limit=10):
    query = f"{issue_title}\n{issue_description}"

    retrieved_chunks = retrieve_chunks(query, repository_url, repo_path, limit)

    context, src_map = build_context(retrieved_chunks)

    report = generate_triage_report(issue_title, issue_description, context)

    validation_result = validate_citations(report, src_map)

    resolved_citations = resolve_citations(validation_result, src_map)

    citation_status = get_citation_status(validation_result)

    return {
        "report": report,
        "citations": resolved_citations,
        "citation_status": citation_status
    }


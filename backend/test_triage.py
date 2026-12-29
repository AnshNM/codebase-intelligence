
from app.triage.issue_triage import triage_issue

repository_url = "https://github.com/expressjs/express"
repo_path = "../../gemini-api-practice/sample_repo"

issue_title = "Application does not return a response when a route handler calls next()"

issue_description = """
When a route handler calls next() without passing an error,
Express should continue processing the middleware or route handlers
registered after it. Investigate where this behaviour is implemented
and identify the relevant code locations.
"""

result = triage_issue(
    issue_title,
    issue_description,
    repository_url,
    repo_path
)

print("\nIssue Triage Report:\n")
print(result["answer"])

print("\nCitation Status:")
print(result["citation_status"])

print("\nResolved Citations:")
for citation in result["citations"]:
    print(citation)
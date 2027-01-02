import time
from fastapi import FastAPI, Request
from pydantic import BaseModel, Field, HttpUrl, ConfigDict
from typing import Literal

from app.services.qa_service import answer_question
from app.triage.issue_triage import triage_issue



app = FastAPI(
    title="Codebase Intelligence API",
    version="1.0.0"
)

class AskRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    repository_url: HttpUrl
    question: str = Field(min_length=1, max_length=2000)
    limit: int = Field(default=10, ge=1, le=20)

class Citation(BaseModel):
    file_path: str
    start_line: int
    end_line: int
    chunk_name: str

class AskResponse(BaseModel):
    answer: str
    citations: list[Citation]
    citation_status: Literal["valid", "invalid", "missing"]


class TriageRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    repository_url: HttpUrl
    issue_title: str = Field(min_length=1, max_length=300)
    issue_description: str = Field(min_length=1, max_length=10000)
    limit: int = Field(default=10, ge=1, le=20)

class TriageResponse(BaseModel):
    report: str
    citations: list[Citation]
    citation_status: Literal["valid", "invalid", "missing"]

@app.get("/health")
def health_check():
    return {"status": "healthyi"}

@app.get("/repositories/{repo_id}/search")
def search_repository(repo_id: int, query: str, limit: int = 10):
    return {
        "repository_id": repo_id,
        "query": query,
        "limit": limit
    }

@app.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest):
    return answer_question(
        request.question, 
        str(request.repository_url), 
        "../../gemini-api-practice/sample_repo", 
        request.limit
    )

@app.post("/triage", response_model=TriageResponse)
def triage(request: TriageRequest):
    return triage_issue(
        request.issue_title,
        request.issue_description,
        str(request.repository_url),
        "../../gemini-api-practice/sample_repo",
        request.limit
    )

@app.middleware("http")
async def measure_request_time(request: Request, call_next):
    start = time.perf_counter()

    response = await call_next(request)

    elapsed = time.perf_counter() - start

    response.headers["X-Process-Time"] = f"{elapsed:.3f}"

    print(
        f"{request.method} {request.url.path} "
        f"took {elapsed:.3f}s"
    )

    return response
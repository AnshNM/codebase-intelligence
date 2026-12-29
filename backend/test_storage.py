from app.ingestion.repository_ingestion import index_repository
from app.ingestion.storage import replace_repository_chunks
from app.embeddings.gemini_embeddings import generate_embeddings

from pathlib import Path

repo_path = Path("../../gemini-api-practice/sample_repo")
repository_url = "https://github.com/expressjs/express"

chunks, errors = index_repository(repo_path, repository_url)

print("Total chunks extracted:", len(chunks))
print("Parsing errors:", len(errors))

if errors:
    raise ValueError("Parsing errors detected. Aborting indexing.")

if not chunks:
    raise ValueError("No chunks extracted.")

total_chunks = len(chunks)

chunks = generate_embeddings(chunks)

print("Total embedded chunks:", len(chunks))

if len(chunks) != total_chunks:
    raise ValueError("Embedding count mismatch.")

replace_repository_chunks(chunks, repository_url)

print("First chunk keys:", chunks[0].keys())
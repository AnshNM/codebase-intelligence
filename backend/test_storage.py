from app.ingestion.repository_ingestion import index_repository
from app.ingestion.storage import insert_chunks
from app.embeddings.gemini_embeddings import generate_embeddings

from pathlib import Path

repo_path = Path("../../gemini-api-practice/sample_repo")

chunks, errors = index_repository(repo_path, "https://github.com/expressjs/express")

print("Total chunks extracted:", len(chunks))
print("Parsing errors:", len(errors))

chunks = generate_embeddings(chunks)

print("Total embedded chunks:", len(chunks))

insert_chunks(chunks)

print("First chunk keys:", chunks[0].keys() if chunks else "No chunks")
from app.ingestion.repository_ingestion import index_repository
from app.embeddings.gemini_embeddings import generate_embeddings
from app.embeddings.gemini_embeddings import generate_query_embedding

# # Step 1: Extract chunks from the repository
# chunks, errors = index_repository("../../gemini-api-practice/sample_repo")

# print("Chunks:", len(chunks))

# # Step 2: Generate embeddings
# embedded_chunks = generate_embeddings(chunks)

# # Step 3: Verify
# print("Embedded chunks:", len(embedded_chunks))
# print("Embedding dimensions:", len(embedded_chunks[0]["embedding"]))
# print("First chunk:", embedded_chunks[0]["chunk_name"])



query_embedding = generate_query_embedding(
    "Where is the application initialized?"
)

print("Embedding dimensions:", len(query_embedding))
print("First five values:", query_embedding[:5])
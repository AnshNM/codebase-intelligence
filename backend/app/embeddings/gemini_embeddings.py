import time
import math
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()
MODEL = "gemini-embedding-001"


import time

def generate_embeddings(chunks: list[dict]) -> list[dict]:
    batch_size = 100

    for i in range(0, len(chunks), batch_size):
        batch = chunks[i:i + batch_size]
        code = [chunk["content"] for chunk in batch]

        result = client.models.embed_content(
            model=MODEL,
            contents=code,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT"
            )
        )

        if len(result.embeddings) != len(batch):
            raise ValueError("Embedding count mismatch")

        for j in range(len(batch)):
            batch[j]["embedding"] = result.embeddings[j].values

        print(f"Embedded {i + len(batch)}/{len(chunks)}")

        if i + batch_size < len(chunks):
            time.sleep(60)

    return chunks


def generate_query_embedding(query: str) -> list[float]:
    result = client.models.embed_content(
        model=MODEL,
        contents=query,
        config=types.EmbedContentConfig(
            task_type="CODE_RETRIEVAL_QUERY"
        )
    )

    return result.embeddings[0].values
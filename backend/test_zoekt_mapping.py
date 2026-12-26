from app.retrieval.zoekt_search import (
    search_code,
    map_zoekt_results_to_chunks
)

repository_url = "https://github.com/expressjs/express"

zoekt_results = search_code("createApplication")

chunks = map_zoekt_results_to_chunks(
    zoekt_results,
    repository_url
)

for chunk in chunks:
    print(chunk)
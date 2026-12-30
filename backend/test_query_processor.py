from app.retrieval.query_processor import extract_identifiers

queries = [
    "How does app.handle process requests?",
    "Where is createApplication defined?",
    "Why does res.send fail inside app.handle?",
    "Where is middleware registered?",
    "How does generate_embeddings work?",
    "What does `next` do?",
    "How does app.defaultConfiguration work?",
    "Why does User.findById return null?"
]

for query in queries:
    print(query)
    print(extract_identifiers(query))
    print()
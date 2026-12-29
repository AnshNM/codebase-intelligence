from collections import Counter
from pathlib import Path
from app.ingestion.repository_ingestion import index_repository

repo_path = "../../gemini-api-practice/sample_repo"
repository_url = "https://github.com/expressjs/express"

chunks, parse_errors = index_repository(repo_path, repository_url)

chunk_types = Counter()
file_counts = Counter()
anonymous_count = 0

for chunk in chunks:
    chunk_types[chunk["chunk_type"]] += 1
    file_counts[chunk["file_path"]] += 1

    if chunk["chunk_name"].startswith("anonymous_chunk_line_"):
        anonymous_count += 1

print("\n--- PARSER SUMMARY ---")

print("Total chunks:", len(chunks))
print("Parse errors:", len(parse_errors))
print("Anonymous chunks:", anonymous_count)

print("\n--- CHUNK TYPES ---")

for chunk_type, count in chunk_types.items():
    print(chunk_type, count)

print("\n--- PRODUCTION FILES ---")

for file_path, count in sorted(file_counts.items()):
    if "/lib/" in file_path:
        print(Path(file_path).name, count)

print("\n--- PARSE ERRORS ---")

for error in parse_errors:
    print(error)

folder_stats = {}

for chunk in chunks:
    relative_path = Path(chunk["file_path"]).relative_to(repo_path)
    folder = relative_path.parts[0]

    if folder not in folder_stats:
        folder_stats[folder] = {
            "total": 0,
            "anonymous": 0
        }

    folder_stats[folder]["total"] += 1

    if chunk["chunk_name"].startswith("anonymous_chunk_line_"):
        folder_stats[folder]["anonymous"] += 1

print("\n--- FOLDER STATISTICS ---")

for folder, stats in folder_stats.items():
    print(folder, stats)

print("\n--- CONTENT VERIFICATION ---")

for chunk in chunks:
    if chunk["chunk_name"] == "app.handle":
        print(chunk["content"][:200])

print("\n--- CHUNK SIZE ANALYSIS ---")

sizes = [len(chunk["content"]) for chunk in chunks]
sizes.sort()

n = len(sizes)

print("Total chunks:", n)
print("Minimum size:", sizes[0])
print("Maximum size:", sizes[-1])
print("Average size:", round(sum(sizes) / n, 2))
print("Median size:", sizes[n // 2])
print("95th percentile:", sizes[int(n * 0.95)])

print("\n--- TOP 10 LARGEST CHUNKS ---")

largest_chunks = sorted(
    chunks,
    key=lambda chunk: len(chunk["content"]),
    reverse=True
)

for chunk in largest_chunks[:10]:
    print(
        chunk["chunk_name"],
        len(chunk["content"]),
        chunk["file_path"]
    )
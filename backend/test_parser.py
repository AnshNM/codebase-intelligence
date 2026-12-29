from app.parsing.code_parser import parse_file

chunks, has_error = parse_file(
    "sample_constructs.js",
    ".",
    "test"
)

print("Parse errors:", has_error)
print("Total chunks:", len(chunks))

for chunk in chunks:
    print(chunk["chunk_name"], chunk["chunk_type"])
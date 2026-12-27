def build_context(retrieved_chunks):
    context = ""
    src_map = {}

    for i, result in enumerate(retrieved_chunks, start = 1):
        chunk = result["chunk"]

        name = chunk[0]
        file_path = chunk[1]
        start_line = chunk[2]
        end_line = chunk[3]
        content = chunk[4]

        context += f"SOURCE {i}\n"
        context += f"File: {file_path}\n"
        context += f"Lines: {start_line}-{end_line}\n"
        context += f"Chunk: {name}\n"
        context += f"Content:\n{content}\n"

        src_map[i] = {
            "file_path": file_path,
            "start_line": start_line,
            "end_line": end_line,
            "chunk_name": name
        }

    return context, src_map

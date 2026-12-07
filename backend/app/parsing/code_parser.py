import tree_sitter_javascript as tsjs
from tree_sitter import Language, Parser

JS_LANGUAGE = Language(tsjs.language())
parser = Parser(JS_LANGUAGE)


def parse_file(file_path, repo_path, repository_url):
    with open(file_path, "rb") as file:
        source_code = file.read()

    tree = parser.parse(source_code)
    root_node = tree.root_node

    chunks = []

    extract_chunks(root_node, source_code, file_path, repository_url, chunks)

    return chunks, root_node.has_error



def extract_chunks(node, source_code, file_path, repository_url, chunks):
    chunk_type = node.type
    code_node = node
    name_node = None

    if chunk_type in [
        "function_declaration",
        "method_definition",
        "class_declaration"
    ]:
        name_node = node.child_by_field_name("name")

    elif chunk_type == "arrow_function":
        parent = node.parent

        if parent is not None and parent.type == "variable_declarator":
            name_node = parent.child_by_field_name("name")

            if name_node is not None:
                code_node = parent

    if chunk_type in [
        "function_declaration",
        "arrow_function",
        "method_definition",
        "class_declaration"
    ]:
        if name_node is not None:
            chunk_name = source_code[
                name_node.start_byte:name_node.end_byte
            ].decode("utf-8")
        else:
            chunk_name = f"anonymous_chunk_line_{node.start_point.row + 1}"

        start_line = code_node.start_point.row + 1
        end_line = code_node.end_point.row + 1

        content = source_code[
            code_node.start_byte:code_node.end_byte
        ].decode("utf-8")

        chunks.append({
            "chunk_type": chunk_type,
            "chunk_name": chunk_name,
            "file_path": str(file_path),
            "start_line": start_line,
            "end_line": end_line,
            "content": content,
            "repository_url": repository_url
        })

    for child in node.children:
        extract_chunks(child, source_code, file_path, repository_url, chunks)

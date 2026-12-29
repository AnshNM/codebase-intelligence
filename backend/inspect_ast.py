from pathlib import Path
from app.parsing.code_parser import parser

file_path = Path("../../gemini-api-practice/sample_repo/lib/application.js")

source_code = file_path.read_bytes()
tree = parser.parse(source_code)

def inspect(node):
    if node.type in [
        "function_declaration",
        "method_definition",
        "class_declaration",
        "arrow_function",
        "function_expression"
    ]:
        print(
            node.type,
            node.start_point.row + 1,
            node.end_point.row + 1
        )

    for child in node.children:
        inspect(child)

inspect(tree.root_node)
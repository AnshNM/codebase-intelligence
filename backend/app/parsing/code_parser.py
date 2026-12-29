"""JavaScript chunk extraction. Line numbers are one-based and inclusive."""
from pathlib import Path

import tree_sitter_javascript as tsjs
from tree_sitter import Language, Parser

JS_LANGUAGE = Language(tsjs.language())
parser = Parser(JS_LANGUAGE)

DECLARATIONS = {
    "function_declaration", "generator_function_declaration",
    "method_definition", "class_declaration",
}
EXPRESSIONS = {"arrow_function", "function_expression", "generator_function", "class"}
# Parent type -> (field containing the expression, field naming it)
BINDINGS = {
    "variable_declarator": ("value", "name"),
    "assignment_expression": ("right", "left"),
    "pair": ("value", "key"),
}


def parse_file(file_path, repo_path, repository_url):
    source_code = Path(file_path).read_bytes()
    root = parser.parse(source_code).root_node
    chunks = []
    extract_chunks(root, source_code, file_path, repository_url, chunks)
    return chunks, root.has_error


def extract_chunks(node, source_code, file_path, repository_url, chunks):
    emitted = set()

    def text(part):
        return source_code[part.start_byte:part.end_byte].decode("utf-8")

    def emit(part, kind, name):
        span = (part.start_byte, part.end_byte)
        if span in emitted:
            return
        emitted.add(span)
        start = part.start_point.row + 1
        chunks.append({
            "chunk_type": kind,
            "chunk_name": name or f"anonymous_chunk_line_{start}",
            "file_path": str(file_path),
            "start_line": start,
            "end_line": part.end_point.row + 1,
            "content": text(part),
            "repository_url": repository_url,
        })

    def call_name(call):
        callee = call.child_by_field_name("function")
        name = text(callee)[:100] if callee else "call"
        args = call.child_by_field_name("arguments")
        if args and args.named_child_count:
            first = args.named_child(0)
            if first.type in {"string", "template_string"}:
                name += " " + text(first)[:80]
        return name

    def visit(current):
        kind = current.type
        parent = current.parent
        if kind in DECLARATIONS or kind in EXPRESSIONS:
            part = current
            name_node = current.child_by_field_name("name")
            if kind in EXPRESSIONS and parent is not None:
                if parent.type in BINDINGS:
                    value_field, name_field = BINDINGS[parent.type]
                    if parent.child_by_field_name(value_field) == current:
                        part = parent
                        name_node = parent.child_by_field_name(name_field) or name_node
                elif parent.type == "arguments" and not name_node and kind != "class":
                    # Keep the route/event and all sibling callbacks in one call.
                    call = parent.parent
                    if call is not None and call.type == "call_expression":
                        part = call
            if part.type == "call_expression":
                emit(part, "call_expression", call_name(part))
            else:
                if part.parent and part.parent.type == "export_statement":
                    part = part.parent
                emit(part, kind, text(name_node) if name_node else None)

        for child in current.named_children:
            visit(child)

    if node.type != "program":
        visit(node)
        return

    for statement in node.named_children:
        before = len(chunks)
        visit(statement)
        # Keep standalone module setup without duplicating extracted functions.
        if len(chunks) != before:
            continue
        kind = statement.type
        if kind in {"import_statement", "export_statement",
                    "lexical_declaration", "variable_declaration"}:
            emit(statement, kind, text(statement).splitlines()[0][:100])
        elif kind == "expression_statement" and statement.named_child_count:
            expr = statement.named_child(0)
            if expr.type == "call_expression":
                emit(statement, expr.type, call_name(expr))
            elif expr.type == "assignment_expression":
                left = expr.child_by_field_name("left")
                emit(statement, expr.type, text(left) if left else None)

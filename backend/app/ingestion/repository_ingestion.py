import os
from pathlib import Path
from app.parsing.code_parser import parse_file


def discover_files(repo_path, include_tests=False):
    files_list = []

    ignored_dirs = {"node_modules", ".git", "dist", "build"}

    if not include_tests:
        ignored_dirs.update({"test", "tests", "__tests__"})

    for root, dirs, files in os.walk(repo_path):
        dirs[:] = [d for d in dirs if d not in ignored_dirs]

        for file in files:
            extension = os.path.splitext(file)[1].lower()

            if extension in {".js", ".ts"}:
                file_path = Path(root) / file
                files_list.append(file_path)

    return files_list


def index_repository(repo_path, repository_url, include_tests=False):
    files_list = discover_files(repo_path, include_tests)

    all_chunks = []
    parse_errors = []

    for file_path in files_list:
        print("Parsing:", file_path, flush=True)

        chunks, has_errors = parse_file(file_path, repo_path, repository_url)

        all_chunks.extend(chunks)

        if has_errors:
            parse_errors.append(file_path)

    return all_chunks, parse_errors

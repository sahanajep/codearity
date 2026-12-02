from pathlib import Path

from engine.analyzer import (
    analyze_functions,
    analyze_classes,
    analyze_imports,
    analyze_calls
)

from engine.resolver import resolve_imported_calls


def scan_repository(folder_path):
    repository = Path(folder_path)

    if not repository.is_dir():
        raise ValueError("Invalid repository folder")

    results = []

    for file_path in repository.rglob("*.py"):

        if file_path.is_symlink():
            continue

        if any(
            part.startswith(".") or part == "__pycache__"
            for part in file_path.relative_to(repository).parts
        ):
            continue

        source_code = file_path.read_text(encoding="utf-8")

        file_info = {
            "file": str(file_path.relative_to(repository)),
            "functions": analyze_functions(source_code),
            "classes": analyze_classes(source_code),
            "imports": analyze_imports(source_code),
            "calls": analyze_calls(source_code),
            "relationships": resolve_imported_calls(source_code)
        }

        results.append(file_info)

    return results
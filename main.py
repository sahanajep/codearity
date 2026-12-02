from engine.analyzer import (
    analyze_functions,
    analyze_classes,
    analyze_imports,
    analyze_calls
)

from engine.resolver import resolve_imported_calls

file_path = input("Enter Python file path: ")

with open(file_path, "r", encoding="utf-8") as file:
    source_code = file.read()

functions = analyze_functions(source_code)

print("\nFunctions discovered:")

for function in functions:
    print(function)

print(f"\nTotal functions: {len(functions)}")

classes = analyze_classes(source_code)

print("\nClasses discovered:")

for class_info in classes:
    print(class_info)

print(f"\nTotal classes: {len(classes)}")

imports = analyze_imports(source_code)

print("\nImports discovered:")

for import_info in imports:
    print(import_info)

print(f"\nTotal imports: {len(imports)}")

calls = analyze_calls(source_code)

print("\nFunction calls discovered:")

for call in calls:
    print(call)

print(f"\nTotal calls: {len(calls)}")

relationships = resolve_imported_calls(source_code)

print("\nImported call relationships:")

for relationship in relationships:
    print(relationship)

print(f"\nTotal relationships: {len(relationships)}")
from engine.analyzer import analyze_functions

file_path = input("Enter Python file path: ")

with open(file_path, "r", encoding="utf-8") as file:
    source_code = file.read()

functions = analyze_functions(source_code)

print("\nFunctions discovered:")

for function in functions:
    print(function)

print(f"\nTotal functions: {len(functions)}")
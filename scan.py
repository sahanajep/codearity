from engine.scanner import scan_repository

folder_path = input("Enter repository folder: ")

results = scan_repository(folder_path)

for file_info in results:
    print(f"\nFile: {file_info['file']}")
    print(f"Functions: {len(file_info['functions'])}")
    print(f"Classes: {len(file_info['classes'])}")
    print(f"Imports: {len(file_info['imports'])}")
    print(f"Calls: {len(file_info['calls'])}")

print(f"\nTotal files analyzed: {len(results)}")
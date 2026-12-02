from engine.analyzer import analyze_imports, analyze_calls


def resolve_imported_calls(source_code):
    imports = analyze_imports(source_code)
    calls = analyze_calls(source_code)

    import_map = {}

    for item in imports:
        if item["name"] is not None:
            local_name = item["alias"] or item["name"]

            import_map[local_name] = item["module"]

    relationships = []

    for call in calls:
        callee = call["callee"]

        if callee in import_map:
            relationships.append({
                "caller": call["caller"],
                "callee": callee,
                "target_module": import_map[callee],
                "line": call["line"]
            })

    return relationships
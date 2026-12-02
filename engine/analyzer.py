import ast


def analyze_functions(source_code):
    tree = ast.parse(source_code)

    functions = []

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):

            parameters = []

            for arg in node.args.args:
                parameters.append(arg.arg)

            function_info = {
                "name": node.name,
                "parameters": parameters,
                "start_line": node.lineno,
                "end_line": node.end_lineno
            }

            functions.append(function_info)

    return functions

def analyze_classes(source_code):
    tree = ast.parse(source_code)

    classes = []

    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):

            methods = []

            for item in node.body:
                if isinstance(item, ast.FunctionDef):
                    methods.append(item.name)

            class_info = {
                "name": node.name,
                "methods": methods,
                "start_line": node.lineno,
                "end_line": node.end_lineno
            }

            classes.append(class_info)

    return classes

def analyze_imports(source_code):
    tree = ast.parse(source_code)

    imports = []

    for node in ast.walk(tree):

        if isinstance(node, ast.Import):

            for item in node.names:
                imports.append({
                    "module": item.name,
                    "name": None,
                    "alias": item.asname,
                    "line": node.lineno
                })

        elif isinstance(node, ast.ImportFrom):

            for item in node.names:
                imports.append({
                    "module": node.module,
                    "name": item.name,
                    "alias": item.asname,
                    "line": node.lineno
                })

    return imports

def analyze_calls(source_code):
    tree = ast.parse(source_code)

    calls = []

    for node in tree.body:
        if isinstance(node, ast.FunctionDef):

            for statement in ast.walk(node):
                if isinstance(statement, ast.Call):

                    if isinstance(statement.func, ast.Name):
                        callee = statement.func.id

                    elif isinstance(statement.func, ast.Attribute):
                        callee = ast.unparse(statement.func)

                    else:
                        continue

                    call_info = {
                        "caller": node.name,
                        "callee": callee,
                        "line": statement.lineno
                    }

                    calls.append(call_info)

    return calls
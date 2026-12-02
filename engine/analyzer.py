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
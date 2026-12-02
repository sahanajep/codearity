from engine.analyzer import (
    analyze_functions,
    analyze_classes,
    analyze_imports,
    analyze_calls
)


def test_function_name():
    source_code = "def greet(): pass"

    result = analyze_functions(source_code)

    assert len(result) == 1
    assert result[0]["name"] == "greet"


def test_function_parameters():
    source_code = "def add(a, b): return a + b"

    result = analyze_functions(source_code)

    assert result[0]["parameters"] == ["a", "b"]


def test_no_functions():
    source_code = "x = 10"

    result = analyze_functions(source_code)

    assert result == []


def test_class_discovery():
    source_code = """
class User:
    def login(self):
        pass
"""

    result = analyze_classes(source_code)

    assert len(result) == 1
    assert result[0]["name"] == "User"
    assert result[0]["methods"] == ["login"]


def test_import_discovery():
    source_code = "import numpy as np"

    result = analyze_imports(source_code)

    assert result[0]["module"] == "numpy"
    assert result[0]["alias"] == "np"


def test_function_calls():
    source_code = """
def register_user():
    database.save_user()
"""

    result = analyze_calls(source_code)

    assert len(result) == 1
    assert result[0]["caller"] == "register_user"
    assert result[0]["callee"] == "database.save_user"
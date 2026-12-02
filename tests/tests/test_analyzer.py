from engine.analyzer import analyze_functions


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
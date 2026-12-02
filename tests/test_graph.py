from engine.scanner import scan_repository
from engine.graph import build_repository_graph


def test_repository_graph():
    results = scan_repository("examples/mini_app")

    graph = build_repository_graph(results)

    assert graph.number_of_nodes() == 4
    assert graph.number_of_edges() == 2

    assert graph.has_edge(
        "service.py::register_user",
        "database.py::save_user"
    )
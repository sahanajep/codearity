from engine.scanner import scan_repository
from engine.graph import build_repository_graph


results = scan_repository("examples/mini_app")

graph = build_repository_graph(results)

print("Nodes:")

for node, data in graph.nodes(data=True):
    print(node, data)

print("\nEdges:")

for source, target in graph.edges:
    print(f"{source} -> {target}")

print(f"\nTotal nodes: {graph.number_of_nodes()}")
print(f"Total edges: {graph.number_of_edges()}")
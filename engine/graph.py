import networkx as nx


def build_call_graph(calls):
    graph = nx.DiGraph()

    for call in calls:
        graph.add_node(call["caller"])
        graph.add_node(call["callee"])

        graph.add_edge(
            call["caller"],
            call["callee"]
        )

    return graph

def build_repository_graph(results):
    graph = nx.DiGraph()

    for file_info in results:
        file_name = file_info["file"]

        for function in file_info["functions"]:
            node_id = f"{file_name}::{function['name']}"

            graph.add_node(
                node_id,
                name=function["name"],
                file=file_name,
                start_line=function["start_line"],
                end_line=function["end_line"]
            )

    for file_info in results:
        file_name = file_info["file"]

        for relationship in file_info["relationships"]:
            caller = relationship["caller"]
            callee = relationship["callee"]
            module = relationship["target_module"]

            source = f"{file_name}::{caller}"
            target = f"{module}.py::{callee}"

            if source in graph and target in graph:
                graph.add_edge(
                    source,
                    target,
                    line=relationship["line"],
                    relationship="inferred"
                )

    return graph
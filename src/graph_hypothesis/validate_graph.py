from typing import Any, Union

import networkx as nx


def validate_graph_parameters(
    graph: nx.Graph, fixed_type: Any, target_type: Any
) -> Union[bool, float]:
    """
    Validates general NetworkX graph properties and the compatibility of
    'fixed_type' and 'target_type' parameters.

    This function checks:
    1.  The graph is an undirected NetworkX Graph (nx.Graph).
    2.  The graph is unweighted (no 'weight' attribute on edges, or all are 1).
    3.  Every node has a 'type' attribute.
    4.  The total number of distinct node types does not exceed 100.
    5.  The graph is not empty (has at least one node).
    6.  `fixed_type` and `target_type` are distinct.
    7.  Both `fixed_type` and `target_type` exist as node types in the graph.

    Args:
        graph (nx.Graph): The NetworkX graph object to validate.
        fixed_type (Any): The type of nodes designated as the fixed type.
        target_type (Any): The type of nodes designated as the target type.

    Returns:
        Union[bool, float]:
            - **True** if all validation checks pass.
            - **np.nan** if `fixed_type` or `target_type` nodes are found
              to be entirely absent in the graph, indicating the metric is undefined
              and typically handled with a warning.

    Raises:
        AssertionError:
            - If `graph` is not an `nx.Graph` or is an `nx.DiGraph`.
            - If `graph` contains weighted edges with values other than 1.
            - If any node is missing the 'type' attribute.
            - If the number of distinct node types exceeds 100.
            - If the input `graph` is empty (has no nodes).
            - If `fixed_type` is the same as `target_type`.
            - If `fixed_type` is not found as an existing node type in the graph.
            - If `target_type` is not found as an existing node type in the graph.
    """
    MAX_DISTINCT_NODE_TYPES = 100

    # 1. Assert that the graph is an undirected NetworkX Graph instance
    assert isinstance(
        graph, nx.Graph
    ), "Input graph must be an undirected NetworkX Graph (nx.Graph) instance."
    assert not isinstance(
        graph, nx.DiGraph
    ), "Input graph must be an undirected NetworkX Graph (nx.Graph) instance, not a DiGraph."

    # 5. Assert graph is not empty
    assert (
        graph.number_of_nodes() > 0
    ), "Input graph cannot be empty (must have at least one node)."

    # 2. Check for weighted edges
    for u, v, data in graph.edges(data=True):
        if "weight" in data:
            assert (
                data["weight"] == 1
            ), "Graph contains weighted edges. Expected unweighted graph (no 'weight' attributes or all weights are 1)."

    # 3. Check for node types and count distinct types
    distinct_types = set()
    for node in graph.nodes():
        assert (
            "type" in graph.nodes[node]
        ), f"Node {node} is missing the required 'type' attribute."
        distinct_types.add(graph.nodes[node]["type"])

    # 4. Enforce the cap on distinct node types
    assert (
        len(distinct_types) <= MAX_DISTINCT_NODE_TYPES
    ), f"Number of distinct node types ({len(distinct_types)}) exceeds the maximum allowed limit of {MAX_DISTINCT_NODE_TYPES}."

    # Get all distinct node types present in the graph (already computed)
    all_distinct_types = distinct_types

    # 6. Assertions for fixed_type and target_type
    assert (
        fixed_type != target_type
    ), f"fixed_type ('{fixed_type}') and target_type ('{target_type}') cannot be the same."

    # 7. Assert fixed_type and target_type are present in the graph's node types
    assert (
        fixed_type in all_distinct_types
    ), f"fixed_type ('{fixed_type}') is not found as a node type in the graph."
    assert (
        target_type in all_distinct_types
    ), f"target_type ('{target_type}') is not found as a node type in the graph."

    return True

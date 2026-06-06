import networkx as nx
import pytest

from graph_hypothesis.validate_graph import validate_graph_parameters


def test_valid_graph_returns_true():
    G = nx.Graph()
    G.add_node(0, type="A")
    G.add_node(1, type="B")
    G.add_edges_from([(0, 1)])
    assert validate_graph_parameters(G, fixed_type="A", target_type="B") is True


def test_valid_graph_with_explicit_weight_one():
    G = nx.Graph()
    G.add_node(0, type="X")
    G.add_node(1, type="Y")
    G.add_edge(0, 1, weight=1)
    assert validate_graph_parameters(G, fixed_type="X", target_type="Y") is True


def test_directed_graph_raises():
    G = nx.DiGraph()
    G.add_node(0, type="X")
    G.add_node(1, type="Y")
    G.add_edges_from([(0, 1)])
    with pytest.raises(AssertionError):
        validate_graph_parameters(G, fixed_type="X", target_type="Y")


def test_weighted_graph_raises():
    G = nx.Graph()
    G.add_node(0, type="A")
    G.add_node(1, type="B")
    G.add_edge(0, 1, weight=0.5)
    with pytest.raises(AssertionError):
        validate_graph_parameters(G, fixed_type="A", target_type="B")


def test_missing_type_attribute_raises():
    G = nx.Graph()
    G.add_node(0)  # missing 'type'
    G.add_node(1, type="B")
    G.add_edges_from([(0, 1)])
    with pytest.raises(AssertionError):
        validate_graph_parameters(G, fixed_type=None, target_type="B")


def test_empty_graph_raises():
    G = nx.Graph()
    with pytest.raises(AssertionError):
        validate_graph_parameters(G, fixed_type="A", target_type="B")


def test_fixed_equals_target_raises():
    G = nx.Graph()
    G.add_node(0, type="A")
    G.add_node(1, type="B")
    G.add_edge(0, 1)
    with pytest.raises(AssertionError):
        validate_graph_parameters(G, fixed_type="A", target_type="A")


def test_fixed_type_not_in_graph_raises():
    G = nx.Graph()
    G.add_node(0, type="X")
    G.add_node(1, type="Y")
    G.add_edge(0, 1)
    with pytest.raises(AssertionError):
        validate_graph_parameters(G, fixed_type="A", target_type="Y")


def test_target_type_not_in_graph_raises():
    G = nx.Graph()
    G.add_node(0, type="A")
    G.add_node(1, type="Y")
    G.add_edge(0, 1)
    with pytest.raises(AssertionError):
        validate_graph_parameters(G, fixed_type="A", target_type="Z")


def test_too_many_distinct_types_raises():
    G = nx.Graph()
    for i in range(101):  # 101 distinct types, cap is 100
        G.add_node(i, type=f"Type{i}")
    G.add_edge(0, 1)
    with pytest.raises(AssertionError):
        validate_graph_parameters(G, fixed_type="Type0", target_type="Type1")

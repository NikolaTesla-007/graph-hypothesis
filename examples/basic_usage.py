"""Minimal, runnable example for graph-hypothesis.

Run from the project root with:

    python examples/basic_usage.py

The ``if __name__ == "__main__"`` guard is required because the permutation
test uses multiprocessing (especially important on Windows).
"""

import networkx as nx
import numpy as np

from graph_hypothesis import graph_hypothesis


def build_example_graph() -> nx.Graph:
    G = nx.Graph()
    G.add_node("Alice", type="Human")
    G.add_node("Bob", type="Human")
    G.add_node("Doggo", type="Pet")
    G.add_node("Kitty", type="Pet")
    G.add_node("Tree", type="Plant")

    G.add_edges_from(
        [
            ("Alice", "Doggo"),  # Human-Pet
            ("Bob", "Kitty"),  # Human-Pet
            ("Doggo", "Kitty"),  # Pet-Pet
            ("Alice", "Bob"),  # Human-Human
            ("Alice", "Tree"),  # Human-Plant
        ]
    )
    return G


def main() -> None:
    G = build_example_graph()

    results = graph_hypothesis(
        original_graph=G,
        fixed_type="Human",
        target_type="Pet",
        metric_name="interactions",
        num_permutations=1000,
        test_type="two-sided",
        random_seed=42,
        num_processes=None,  # use all available cores
    )

    print("\n--- Permutation Test Results Summary ---")
    print(f"Observed Statistic: {results['observed_statistic']:.4f}")
    print(f"P-value ({results['test_type']}): {results['p_value']:.4f}")
    print(f"Number of Permutations: {results['num_permutations']}")
    print(f"Number of Processes Used: {results['num_processes_used']}")

    perm_stats = np.array(results["permutation_statistics"])
    if perm_stats.size:
        print(
            "Permuted Stats (Min/Max/Mean): "
            f"{perm_stats.min():.4f} / {perm_stats.max():.4f} / {perm_stats.mean():.4f}"
        )


if __name__ == "__main__":
    main()

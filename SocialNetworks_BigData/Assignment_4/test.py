import networkx as nx
import matplotlib.pyplot as plt

# Scenario 1: Both artists have other collaborations
G1 = nx.Graph()
G1.add_edges_from([
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("C", "D")
])

# Scenario 2: Artist B has only one collaboration
G2 = nx.Graph()
G2.add_edges_from([
    ("A", "B"),
    ("A", "C"),
    ("A", "D"),
    ("C", "D")
])

# Edge selected for removal
u, v = "A", "B"

# Fixed node positions for visual comparison
pos = {
    "A": (0, 1),
    "B": (1, 1),
    "C": (0, 0),
    "D": (1, 0)
}

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

for i, G in enumerate([G1, G2]):

    # Check whether the edge can be removed
    can_remove = G.degree(u) > 1 and G.degree(v) > 1

    # Original graph
    edge_colors = [
        "red" if set(edge) == {u, v} else "gray"
        for edge in G.edges()
    ]

    nx.draw(
        G, pos,
        ax=axes[i, 0],
        with_labels=True,
        node_color="steelblue",
        node_size=900,
        font_color="white",
        edge_color=edge_colors,
        width=2
    )

    axes[i, 0].set_title(
        f"Scenario {i+1}: Original graph"
    )

    # Simulate removal, even if it is not allowed
    G_removed = G.copy()
    G_removed.remove_edge(u, v)

    isolated = list(nx.isolates(G_removed))

    node_colors = [
        "red" if node in isolated else "steelblue"
        for node in G_removed.nodes()
    ]

    nx.draw(
        G_removed, pos,
        ax=axes[i, 1],
        with_labels=True,
        node_color=node_colors,
        node_size=900,
        font_color="white",
        edge_color="gray",
        width=2
    )

    status = "Allowed" if can_remove else "Rejected"

    axes[i, 1].set_title(
        f"After removal — {status}",
        color="green" if can_remove else "red"
    )

    print(f"Scenario {i+1}")
    print(f"Degree of A: {G.degree(u)}")
    print(f"Degree of B: {G.degree(v)}")
    print(f"Removal allowed: {can_remove}")
    print(f"Isolated nodes after removal: {isolated}")
    print("-" * 40)

plt.tight_layout()

plt.savefig(
    "edge_removal_simulation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
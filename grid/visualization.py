"""
visualization.py

Draws the power grid network.
"""

import matplotlib.pyplot as plt
import networkx as nx


class GridVisualizer:

    def __init__(self, power_grid):

        self.graph = power_grid.get_graph()

        self.positions = power_grid.positions()

    def draw(self):

        plt.figure(figsize=(12, 7))

        generators = []
        substations = []
        consumers = []

        for node, data in self.graph.nodes(data=True):

            if data["type"] == "generator":
                generators.append(node)

            elif data["type"] == "substation":
                substations.append(node)

            else:
                consumers.append(node)

        nx.draw_networkx_nodes(
            self.graph,
            self.positions,
            nodelist=generators,
            node_size=900,
            node_color="green",
            label="Generator"
        )

        nx.draw_networkx_nodes(
            self.graph,
            self.positions,
            nodelist=substations,
            node_size=800,
            node_color="skyblue",
            label="Substation"
        )

        nx.draw_networkx_nodes(
            self.graph,
            self.positions,
            nodelist=consumers,
            node_size=800,
            node_color="orange",
            label="Consumer"
        )

        nx.draw_networkx_edges(
            self.graph,
            self.positions,
            arrows=True,
            arrowsize=20,
            width=2
        )

        nx.draw_networkx_labels(
            self.graph,
            self.positions,
            font_size=10,
            font_weight="bold"
        )

        capacities = nx.get_edge_attributes(
            self.graph,
            "capacity"
        )

        nx.draw_networkx_edge_labels(
            self.graph,
            self.positions,
            edge_labels=capacities,
            font_size=8
        )

        plt.title(
            "Adaptive Power Grid Optimization Engine",
            fontsize=16,
            fontweight="bold"
            )
        plt.grid(True, alpha=0.25)
        plt.legend()

        plt.axis("off")

        plt.tight_layout()

        plt.show()
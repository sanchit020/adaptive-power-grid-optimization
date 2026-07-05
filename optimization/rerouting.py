"""
rerouting.py

Finds an alternate transmission route after
a transmission line failure.
"""

import networkx as nx


class ReroutingEngine:

    def __init__(self, engine):

        self.engine = engine

    def reroute(self, source, target):

        print("\n========== AUTOMATIC REROUTING ==========\n")

        graph = self.engine.graph

        if graph.has_edge(source, target):

            graph.remove_edge(source, target)

        try:

            path = nx.shortest_path(
                graph,
                source=source,
                target=target
            )

            print("Alternative Route Found\n")

            print(" -> ".join(path))

        except nx.NetworkXNoPath:

            print("No Alternative Route Available")

            return

        self.engine.compute()

        stats = self.engine.statistics()

        print("\nUpdated Statistics\n")

        print(
            f"Delivered Power : {stats['power_delivered']} MW"
        )

        print(
            f"Demand Satisfied : "
            f"{stats['efficiency']:.2f}%"
        )

        print("\n=========================================\n")
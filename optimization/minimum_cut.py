"""
minimum_cut.py

Critical transmission line analysis using
Minimum Cut.
"""

import networkx as nx


class MinimumCutAnalyzer:

    def __init__(self, engine):

        self.engine = engine

    def analyze(self):

        graph = self.engine.graph

        cut_value, partition = nx.minimum_cut(

            graph,

            self.engine.SUPER_SOURCE,

            self.engine.SUPER_SINK,

            capacity="capacity"

        )

        reachable, non_reachable = partition

        cut_edges = []

        for u in reachable:

            for v in graph.successors(u):

                if v in non_reachable:

                    cut_edges.append({

                        "source": u,

                        "target": v,

                        "capacity": graph[u][v]["capacity"]

                    })

        return cut_value, cut_edges

    def print_report(self):

        cut_value, edges = self.analyze()

        print("\n========== MINIMUM CUT ==========\n")

        print(f"Minimum Cut Capacity : {cut_value} MW\n")

        print("Critical Transmission Lines\n")

        for edge in edges:

            print(

                f"{edge['source']}"

                f" -> "

                f"{edge['target']}"

                f" ({edge['capacity']} MW)"

            )

        print("\n=================================\n")
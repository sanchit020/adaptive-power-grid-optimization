"""
graph_builder.py

Builds the power grid graph.
"""

import networkx as nx


class PowerGrid:

    def __init__(self, nodes_df, edges_df):

        self.graph = nx.DiGraph(
            name="Adaptive Power Grid"
        )

        self.nodes_df = nodes_df
        self.edges_df = edges_df

        self._build_graph()

    def _build_graph(self):

        for _, row in self.nodes_df.iterrows():

            self.graph.add_node(
                row["id"],
                name=row["name"],
                type=row["type"],
                pos=(row["x"], row["y"])
            )

        for _, row in self.edges_df.iterrows():

            self.graph.add_edge(
                row["source"],
                row["target"],
                capacity=row["capacity"]
            )

    def get_graph(self):
        return self.graph

    def positions(self):
        return nx.get_node_attributes(
            self.graph,
            "pos"
        )

    def generators(self):
        return [
            n
            for n, d in self.graph.nodes(data=True)
            if d["type"] == "generator"
        ]

    def substations(self):
        return [
            n
            for n, d in self.graph.nodes(data=True)
            if d["type"] == "substation"
        ]

    def consumers(self):
        return [
            n
            for n, d in self.graph.nodes(data=True)
            if d["type"] == "consumer"
        ]

    def edge_capacity(self, u, v):
        return self.graph[u][v]["capacity"]

    def summary(self):

        print("\n========== GRID SUMMARY ==========\n")

        print(f"Nodes : {self.graph.number_of_nodes()}")
        print(f"Edges : {self.graph.number_of_edges()}")

        print("\nGenerators")
        print(self.generators())

        print("\nSubstations")
        print(self.substations())

        print("\nConsumers")
        print(self.consumers())

        print("\n==================================\n")

    def node_counts(self):

        generators = 0
        substations = 0
        consumers = 0

        for _, data in self.graph.nodes(data=True):

            if data["type"] == "generator":
                generators += 1

            elif data["type"] == "substation":
                substations += 1

            elif data["type"] == "consumer":
                consumers += 1

        return {

            "generators": generators,

            "substations": substations,

            "consumers": consumers

        }


    def total_capacity(self):

        total = 0

        for _, _, data in self.graph.edges(data=True):

            total += data["capacity"]

        return total


    def transmission_lines(self):

        return self.graph.number_of_edges()
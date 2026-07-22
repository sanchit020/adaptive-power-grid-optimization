import networkx as nx

class PowerGrid:
    def __init__(self,nodes_df,edges_df):
        self.graph=nx.DiGraph(
            name="Adaptive Power Grid"
        )

        self.nodes_df=nodes_df.copy()
        self.edges_df=edges_df.copy()

        self._build_graph()

    def _build_graph(self):
        for _,row in self.nodes_df.iterrows():
            self.graph.add_node(
                row["id"],
                name=row["name"],
                type=row["type"],
                capacity=float(row["capacity"]),
                pos=(
                    float(row["x"]),
                    float(row["y"])
                )
            )

        for _,row in self.edges_df.iterrows():
            source=row["source"]
            target=row["target"]

            if source not in self.graph:
                raise ValueError(
                    f"Unknown source node: {source}"
                )

            if target not in self.graph:
                raise ValueError(
                    f"Unknown target node: {target}"
                )

            self.graph.add_edge(
                source,
                target,
                capacity=float(
                    row["capacity"]
                )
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
            node
            for node,data in self.graph.nodes(
                data=True
            )
            if data["type"]=="generator"
        ]

    def substations(self):
        return [
            node
            for node,data in self.graph.nodes(
                data=True
            )
            if data["type"]=="substation"
        ]

    def consumers(self):
        return [
            node
            for node,data in self.graph.nodes(
                data=True
            )
            if data["type"]=="consumer"
        ]

    def edge_capacity(self,u,v):
        return self.graph[u][v]["capacity"]

    def generator_capacity(self,node):
        if node not in self.graph:
            return 0

        data=self.graph.nodes[node]

        if data["type"]!="generator":
            return 0

        return data["capacity"]

    def total_generation_capacity(self):
        return sum(
            self.graph.nodes[node]["capacity"]
            for node in self.generators()
        )

    def node_counts(self):
        return {
            "generators":len(
                self.generators()
            ),
            "substations":len(
                self.substations()
            ),
            "consumers":len(
                self.consumers()
            )
        }

    def total_capacity(self):
        return sum(
            data["capacity"]
            for _,_,data in self.graph.edges(
                data=True
            )
        )

    def transmission_lines(self):
        return self.graph.number_of_edges()

    def summary(self):
        print("\n========== GRID SUMMARY ==========\n")
        print(
            f"Nodes : {self.graph.number_of_nodes()}"
        )
        print(
            f"Edges : {self.graph.number_of_edges()}"
        )
        print(
            f"Generation Capacity : {self.total_generation_capacity()} MW"
        )
        print("\nGenerators")
        print(self.generators())
        print("\nSubstations")
        print(self.substations())
        print("\nConsumers")
        print(self.consumers())
        print("\n==================================\n")
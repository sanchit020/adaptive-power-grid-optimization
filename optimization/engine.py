"""
engine.py

Core optimization engine for the Adaptive Power Grid.
Handles:
- Maximum Flow
- Network Statistics
- Bottleneck Analysis
- Failure Simulation Support
"""

import networkx as nx


class PowerFlowEngine:

    SUPER_SOURCE = "SUPER_SOURCE"
    SUPER_SINK = "SUPER_SINK"

    def __init__(self, power_grid, demand_df):

        self.original_graph = power_grid.get_graph()

        # Working copy used during simulations
        self.graph = self.original_graph.copy()

        self.demand = demand_df

        self.flow_value = 0
        self.flow_dict = {}

        self.failed_edges = []

        self._build_super_nodes()


    def _build_super_nodes(self):

        self.graph.add_node(self.SUPER_SOURCE)
        self.graph.add_node(self.SUPER_SINK)

        for node, data in self.original_graph.nodes(data=True):

            if data["type"] == "generator":

                self.graph.add_edge(
                    self.SUPER_SOURCE,
                    node,
                    capacity=999999
                )

        for _, row in self.demand.iterrows():

            self.graph.add_edge(
                row["node"],
                self.SUPER_SINK,
                capacity=int(row["demand"])
            )


    def compute(self):

        self.flow_value, self.flow_dict = nx.maximum_flow(
            self.graph,
            self.SUPER_SOURCE,
            self.SUPER_SINK,
            capacity="capacity"
        )

        return self.flow_value


    def statistics(self):

        total_demand = int(self.demand["demand"].sum())

        delivered = self.flow_value

        unsatisfied = total_demand - delivered

        efficiency = (delivered / total_demand) * 100

        return {

            "total_demand": total_demand,

            "power_delivered": delivered,

            "unsatisfied": unsatisfied,

            "efficiency": efficiency

        }


    def bottlenecks(self):

        report = []

        for u, v, data in self.graph.edges(data=True):

            if u == self.SUPER_SOURCE:
                continue

            if v == self.SUPER_SINK:
                continue

            capacity = data["capacity"]

            flow = self.flow_dict.get(u, {}).get(v, 0)

            utilization = (flow / capacity) * 100 if capacity else 0

            remaining = capacity - flow

            if utilization >= 95:
                risk = "CRITICAL"

            elif utilization >= 80:
                risk = "HIGH"

            elif utilization >= 60:
                risk = "MEDIUM"

            else:
                risk = "LOW"

            report.append({

                "source": u,

                "target": v,

                "capacity": capacity,

                "flow": flow,

                "remaining": remaining,

                "utilization": utilization,

                "risk": risk

            })

        report.sort(
            key=lambda x: x["utilization"],
            reverse=True
        )

        return report


    def disable_line(self, source, target):

        if self.graph.has_edge(source, target):

            capacity = self.graph[source][target]["capacity"]

            self.failed_edges.append(
                (source, target, capacity)
            )

            self.graph.remove_edge(source, target)


    def restore_line(self, source, target, capacity):

        self.graph.add_edge(
            source,
            target,
            capacity=capacity
        )


    def restore_all(self):

        for u, v, c in self.failed_edges:

            self.graph.add_edge(
                u,
                v,
                capacity=c
            )

        self.failed_edges.clear()


    def network_health(self):

        stats = self.statistics()

        critical = len([
            x for x in self.bottlenecks()
            if x["risk"] == "CRITICAL"
        ])

        return {

            "health_score": round(
                stats["efficiency"] - critical * 2,
                2
            ),

            "critical_lines": critical

        }


    def print_summary(self):

        stats = self.statistics()

        health = self.network_health()

        print("\n========== POWER GRID ==========\n")

        print(f"Maximum Flow       : {stats['power_delivered']} MW")

        print(f"Total Demand       : {stats['total_demand']} MW")

        print(f"Demand Satisfied   : {stats['efficiency']:.2f}%")

        print(f"Unsatisfied Demand : {stats['unsatisfied']} MW")

        print(f"Health Score       : {health['health_score']}")

        print(f"Critical Lines     : {health['critical_lines']}")

        print("\nTop 5 Bottlenecks\n")

        for line in self.bottlenecks()[:5]:

            print(
                f"{line['source']} -> {line['target']} | "
                f"{line['flow']}/{line['capacity']} MW | "
                f"{line['utilization']:.1f}% | "
                f"{line['risk']}"
            )

        print("\n===============================\n")
    def node_statistics(self):

        generators = 0
        substations = 0
        consumers = 0

        for _, data in self.original_graph.nodes(data=True):

            if data["type"] == "generator":
                generators += 1

            elif data["type"] == "substation":
                substations += 1

            elif data["type"] == "consumer":
                consumers += 1

        return {

            "generators": generators,

            "substations": substations,

            "consumers": consumers,

            "nodes": self.original_graph.number_of_nodes(),

            "edges": self.original_graph.number_of_edges()

        }
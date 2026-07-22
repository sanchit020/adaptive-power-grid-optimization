
import networkx as nx


class PowerFlowEngine:

    SUPER_SOURCE = "SUPER_SOURCE"
    SUPER_SINK = "SUPER_SINK"

    def __init__(self, power_grid, demand_df):

        self.original_graph = power_grid.get_graph()

        # Working copy for simulation and adaptation
        self.graph = self.original_graph.copy()

        self.demand = demand_df

        self.flow_value = 0
        self.flow_dict = {}

        self.failed_edges = []

        self.generator_status = {}

        self._build_super_nodes()

    def _build_super_nodes(self):

        self.graph.add_node(self.SUPER_SOURCE)
        self.graph.add_node(self.SUPER_SINK)

        for node, data in self.original_graph.nodes(data=True):

            if data["type"] == "generator":

                generator_capacity = int(
                    data.get("capacity", 0)
                )

                self.generator_status[node] = {
                    "capacity": generator_capacity,
                    "available": generator_capacity,
                    "online": True
                }

                self.graph.add_edge(
                    self.SUPER_SOURCE,
                    node,
                    capacity=generator_capacity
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

        total_demand = int(
            self.demand["demand"].sum()
        )

        delivered = self.flow_value

        unsatisfied = max(
            0,
            total_demand - delivered
        )

        efficiency = (
            (delivered / total_demand) * 100
            if total_demand > 0
            else 100
        )

        return {
            "total_demand": total_demand,
            "power_delivered": delivered,
            "unsatisfied": unsatisfied,
            "efficiency": efficiency
        }

    def supply_deficit(self):

        stats = self.statistics()

        return max(
            0,
            stats["total_demand"]
            - stats["power_delivered"]
        )

    def bottlenecks(self):

        report = []

        for u, v, data in self.graph.edges(data=True):

            if u == self.SUPER_SOURCE:
                continue

            if v == self.SUPER_SINK:
                continue

            capacity = data["capacity"]

            flow = self.flow_dict.get(
                u,
                {}
            ).get(v, 0)

            utilization = (
                (flow / capacity) * 100
                if capacity > 0
                else 0
            )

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

    def congested_lines(
        self,
        threshold=90
    ):

        return [

            line

            for line in self.bottlenecks()

            if line["utilization"] >= threshold

        ]

    def has_overload(
        self,
        threshold=95
    ):

        return len(
            self.congested_lines(
                threshold
            )
        ) > 0
    
    def disable_line(
        self,
        source,
        target
    ):

        if self.graph.has_edge(
            source,
            target
        ):

            capacity = self.graph[
                source
            ][target]["capacity"]

            self.failed_edges.append(
                (
                    source,
                    target,
                    capacity
                )
            )

            self.graph.remove_edge(
                source,
                target
            )

    def restore_line(
        self,
        source,
        target,
        capacity
    ):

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

            line

            for line in self.bottlenecks()

            if line["risk"] == "CRITICAL"

        ])

        return {

            "health_score": round(
                stats["efficiency"]
                - critical * 2,
                2
            ),

            "critical_lines": critical
        }

    def generator_statistics(self):

        return self.generator_status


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

            "nodes":
                self.original_graph.number_of_nodes(),

            "edges":
                self.original_graph.number_of_edges()
        }


    def print_summary(self):

        stats = self.statistics()

        health = self.network_health()

        print("\n========== POWER GRID ==========\n")

        print(
            f"Delivered Power : "
            f"{stats['power_delivered']} MW"
        )

        print(
            f"Total Demand : "
            f"{stats['total_demand']} MW"
        )

        print(
            f"Demand Satisfaction : "
            f"{stats['efficiency']:.2f}%"
        )

        print(
            f"Unsatisfied Demand : "
            f"{stats['unsatisfied']} MW"
        )

        print(
            f"Health Score : "
            f"{health['health_score']}"
        )

        print(
            f"Critical Lines : "
            f"{health['critical_lines']}"
        )

        print("\nTop Bottlenecks\n")

        for line in self.bottlenecks()[:5]:

            print(
                f"{line['source']} -> "
                f"{line['target']} | "
                f"{line['flow']}/"
                f"{line['capacity']} MW | "
                f"{line['utilization']:.1f}% | "
                f"{line['risk']}"
            )

        print(
            "\n===============================\n"
        )
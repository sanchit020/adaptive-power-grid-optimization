"""
grid_analyzer.py

Overall grid analysis module.
"""

import statistics


class GridAnalyzer:

    def __init__(self, engine):

        self.engine = engine


    def average_utilization(self):

        bottlenecks = self.engine.bottlenecks()

        values = [
            line["utilization"]
            for line in bottlenecks
        ]

        return statistics.mean(values)


    def critical_lines(self):

        return len(

            [

                line

                for line in self.engine.bottlenecks()

                if line["risk"] == "CRITICAL"

            ]

        )


    def most_loaded_line(self):

        bottlenecks = self.engine.bottlenecks()

        return bottlenecks[0]


    def network_health(self):

        stats = self.engine.statistics()

        utilization = self.average_utilization()

        redundancy = max(
            0,
            100 - self.critical_lines() * 5
        )

        score = (

            stats["efficiency"] * 0.50

            +

            (100 - utilization) * 0.30

            +

            redundancy * 0.20

        )

        return round(score, 2)


    def status(self):

        score = self.network_health()

        if score >= 90:
            return "EXCELLENT"

        if score >= 75:
            return "GOOD"

        if score >= 60:
            return "STABLE"

        if score >= 40:
            return "WARNING"

        return "CRITICAL"


    def report(self):

        stats = self.engine.statistics()

        line = self.most_loaded_line()

        print("\n========== GRID ANALYSIS ==========\n")

        print(f"Grid Status          : {self.status()}")

        print(
            f"Network Health       : "
            f"{self.network_health()}/100"
        )

        print(
            f"Demand Satisfaction  : "
            f"{stats['efficiency']:.2f}%"
        )

        print()

        nodes = self.engine.node_statistics()

        print(f"Generators           : {nodes['generators']}")

        print(f"Substations          : {nodes['substations']}")

        print(f"Consumers            : {nodes['consumers']}")

        print(f"Transmission Lines   : {nodes['edges']}")

        print(
            f"Critical Lines       : "
            f"{self.critical_lines()}"
        )

        print(
            f"Average Utilization  : "
            f"{self.average_utilization():.2f}%"
        )

        print()

        print("Most Congested Line")

        print(

            f"{line['source']}"

            f" -> "

            f"{line['target']}"

        )

        print(

            f"{line['flow']}"

            f"/"

            f"{line['capacity']} MW"

        )

        print("\n===================================\n")
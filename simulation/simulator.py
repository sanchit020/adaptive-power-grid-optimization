"""
simulator.py

Unified Simulation Engine
"""

from optimization.engine import PowerFlowEngine


class GridSimulator:

    def __init__(self, power_grid, demand_df):

        self.power_grid = power_grid
        self.demand = demand_df


    def _create_engine(self):

        engine = PowerFlowEngine(
            self.power_grid,
            self.demand
        )

        engine.compute()

        return engine


    def simulate_failure(self, source, target):

        before_engine = self._create_engine()
        before_stats = before_engine.statistics()

        after_engine = self._create_engine()

        if after_engine.graph.has_edge(source, target):
            after_engine.disable_line(source, target)

        after_engine.compute()

        after_stats = after_engine.statistics()

        return {

            "scenario": "Failure",

            "line": f"{source} -> {target}",

            "failed_edge": (source, target),

            "before": before_stats,

            "after": after_stats,

            "power_lost":
                before_stats["power_delivered"]
                - after_stats["power_delivered"]

        }


    def simulate_upgrade(
        self,
        source,
        target,
        new_capacity
    ):

        before_engine = self._create_engine()
        before_stats = before_engine.statistics()

        after_engine = self._create_engine()

        if after_engine.graph.has_edge(source, target):

            after_engine.graph[source][target]["capacity"] = new_capacity

        after_engine.compute()

        after_stats = after_engine.statistics()

        return {

            "scenario": "Upgrade",

            "line": f"{source} -> {target}",

            "before": before_stats,

            "after": after_stats,

            "improvement":
                after_stats["power_delivered"]
                - before_stats["power_delivered"]

        }


    def print_result(self, result):

        print("\n========== SIMULATION ==========\n")

        print(f"Scenario : {result['scenario']}")
        print(f"Target   : {result['line']}")

        print()

        print(
            f"Before Flow : "
            f"{result['before']['power_delivered']} MW"
        )

        print(
            f"After Flow  : "
            f"{result['after']['power_delivered']} MW"
        )

        if result["scenario"] == "Failure":

            print(
                f"Power Lost : "
                f"{result['power_lost']} MW"
            )

        else:

            print(
                f"Improvement : "
                f"{result['improvement']} MW"
            )

        print("\n===============================\n")
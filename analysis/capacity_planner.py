"""
capacity_planner.py

Performs simple what-if analysis by increasing the
capacity of a transmission line and comparing results.
"""

from copy import deepcopy
from optimization.engine import PowerFlowEngine


class CapacityPlanner:

    def __init__(self, power_grid, demand_df):

        self.power_grid = power_grid
        self.demand_df = demand_df

    def simulate_upgrade(self, source, target, new_capacity):

        
        engine = PowerFlowEngine(
            self.power_grid,
            self.demand_df
        )

        if not engine.graph.has_edge(source, target):

            print(f"{source} -> {target} does not exist.")
            return

        old_capacity = engine.graph[source][target]["capacity"]

        engine.graph[source][target]["capacity"] = new_capacity

        engine.compute()

        stats = engine.statistics()

        print("\n========== CAPACITY PLANNER ==========\n")

        print(f"Transmission Line : {source} -> {target}")
        print(f"Old Capacity      : {old_capacity} MW")
        print(f"New Capacity      : {new_capacity} MW")

        print()

        print(f"Maximum Flow      : {stats['power_delivered']} MW")
        print(f"Demand Satisfied  : {stats['efficiency']:.2f}%")

        improvement = new_capacity - old_capacity

        print(f"Capacity Increase : {improvement} MW")

        print("\n======================================\n")

        return stats
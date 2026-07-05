"""
failure.py

Simulates transmission line failures and compares
power delivery before and after the outage.
"""

from copy import deepcopy


class FailureSimulator:

    def __init__(self, engine):

        self.engine = engine

    def simulate(self, source, target):

        print("\n========== FAILURE SIMULATION ==========\n")

        self.engine.compute()

        before = self.engine.statistics()

        print(f"Line Failure : {source} -> {target}")

        # Store capacity before removing
        if not self.engine.graph.has_edge(source, target):
            print("Line does not exist.")
            return

        capacity = self.engine.graph[source][target]["capacity"]

        self.engine.disable_line(source, target)

        self.engine.compute()

        after = self.engine.statistics()

        print("\nBefore Failure")
        print(f"Delivered Power : {before['power_delivered']} MW")
        print(f"Efficiency      : {before['efficiency']:.2f}%")

        print("\nAfter Failure")
        print(f"Delivered Power : {after['power_delivered']} MW")
        print(f"Efficiency      : {after['efficiency']:.2f}%")

        print(
            f"\nPower Lost : "
            f"{before['power_delivered'] - after['power_delivered']} MW"
        )

        print("\n========================================\n")

        return capacity
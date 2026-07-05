"""
priority_manager.py

Handles consumer priority analysis.
"""

import pandas as pd


class PriorityManager:

    PRIORITY_ORDER = {
        "Critical": 4,
        "High": 3,
        "Medium": 2,
        "Low": 1
    }

    def __init__(self, demand_df):

        self.demand = demand_df.copy()

        self.demand["score"] = self.demand["priority"].map(
            self.PRIORITY_ORDER
        )


    def get_sorted_loads(self):

        return self.demand.sort_values(

            by=["score", "demand"],

            ascending=False

        )


    def total_demand(self):

        return int(

            self.demand["demand"].sum()

        )


    def priority_summary(self):

        summary = (

            self.demand

            .groupby("priority")["demand"]

            .sum()

        )

        return summary.to_dict()


    def print_report(self):

        print("\n========== LOAD PRIORITIES ==========\n")

        for _, row in self.get_sorted_loads().iterrows():

            print(

                f"{row['node']:3s}"

                f" | "

                f"{row['priority']:8s}"

                f" | "

                f"{row['demand']:3d} MW"

            )

        print("\nDemand by Priority\n")

        summary = self.priority_summary()

        for p in [

            "Critical",

            "High",

            "Medium",

            "Low"

        ]:

            if p in summary:

                print(

                    f"{p:8s}"

                    f": "

                    f"{summary[p]} MW"

                )

        print("\n=====================================\n")
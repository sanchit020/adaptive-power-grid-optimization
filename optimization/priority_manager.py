import pandas as pd

class PriorityManager:
    PRIORITY_ORDER={
        "Critical":4,
        "High":3,
        "Medium":2,
        "Low":1
    }

    def __init__(self,demand_df):
        self.demand=demand_df.copy()
        self.demand["score"]=self.demand["priority"].map(self.PRIORITY_ORDER).fillna(1)

    def get_sorted_loads(self):
        return self.demand.sort_values(
            by=["score","demand"],
            ascending=[False,False]
        )

    def total_demand(self):
        return int(self.demand["demand"].sum())

    def priority_summary(self):
        return self.demand.groupby("priority")["demand"].sum().to_dict()

    def shed_load(self,available_power):
        supplied=[]
        used_power=0
        sorted_loads=self.get_sorted_loads()
        for _,row in sorted_loads.iterrows():
            demand=int(row["demand"])
            if used_power+demand<=available_power:
                supplied.append(row["node"])
                used_power+=demand
        return supplied

    def allocation(self,available_power):
        supplied=self.shed_load(available_power)
        supplied_set=set(supplied)
        shed=[
            node
            for node in self.demand["node"]
            if node not in supplied_set
        ]
        supplied_power=int(
            self.demand[
                self.demand["node"].isin(supplied_set)
            ]["demand"].sum()
        )
        return {
            "available_power":available_power,
            "supplied_nodes":supplied,
            "shed_nodes":shed,
            "supplied_power":supplied_power,
            "unused_power":max(0,available_power-supplied_power)
        }

    def print_report(self):
        print("\n========== LOAD PRIORITIES ==========\n")
        for _,row in self.get_sorted_loads().iterrows():
            print(
                f"{row['node']:3s} | "
                f"{row['priority']:8s} | "
                f"{int(row['demand']):3d} MW"
            )
        print("\nDemand by Priority\n")
        summary=self.priority_summary()
        for priority in ["Critical","High","Medium","Low"]:
            if priority in summary:
                print(f"{priority:8s}: {summary[priority]} MW")
        print("\n=====================================\n")
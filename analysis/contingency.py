from copy import deepcopy

from optimization.engine import PowerFlowEngine


class ContingencyAnalyzer:

    def __init__(self, grid, demand):

        self.grid = grid
        self.demand = demand

    def analyze(self):

        results = []

        base_engine = PowerFlowEngine(
            self.grid,
            self.demand
        )

        base_engine.compute()

        base_flow = base_engine.flow_value

        G = self.grid.get_graph()

        for u, v in G.edges():

            engine = PowerFlowEngine(
                deepcopy(self.grid),
                self.demand
            )

            engine.compute()

            if engine.graph.has_edge(u, v):

                engine.disable_line(u, v)

            engine.compute()

            new_flow = engine.flow_value

            loss = base_flow - new_flow

            if base_flow > 0:

                impact = (loss / base_flow) * 100

            else:

                impact = 0

            results.append({

                "line": f"{u} → {v}",

                "before": base_flow,

                "after": new_flow,

                "loss": loss,

                "impact": impact

            })

        results.sort(

            key=lambda x: x["loss"],

            reverse=True

        )

        return results
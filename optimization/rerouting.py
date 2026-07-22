from copy import deepcopy
from optimization.engine import PowerFlowEngine

class ReroutingEngine:
    def __init__(self,grid,demand):
        self.grid=grid
        self.demand=demand

    def optimize_after_failure(self,source,target):
        before_engine=PowerFlowEngine(
            deepcopy(self.grid),
            self.demand
        )
        before_engine.compute()

        if not before_engine.graph.has_edge(source,target):
            return {
                "success":False,
                "reason":"LINE_NOT_FOUND",
                "failed_line":f"{source} -> {target}"
            }

        before=before_engine.statistics()
        before_flows=self._capture_flows(before_engine)

        after_engine=PowerFlowEngine(
            deepcopy(self.grid),
            self.demand
        )
        after_engine.disable_line(source,target)
        after_engine.compute()

        after=after_engine.statistics()
        after_flows=self._capture_flows(after_engine)

        changes=self._compare_flows(
            before_flows,
            after_flows,
            (source,target)
        )

        increased=[
            change
            for change in changes
            if change["change"]>0
        ]

        power_lost=max(
            0,
            before["power_delivered"]-
            after["power_delivered"]
        )

        recovery=(
            after["power_delivered"]/
            before["power_delivered"]*100
            if before["power_delivered"]>0
            else 100
        )

        return {
            "success":True,
            "failed_line":f"{source} -> {target}",
            "before":before,
            "after":after,
            "power_lost":power_lost,
            "recovery_percent":round(recovery,2),
            "rerouted":len(increased)>0,
            "flow_changes":changes,
            "rerouted_lines":increased,
            "congested_lines":after_engine.congested_lines(90),
            "engine":after_engine
        }

    def reoptimize(self,engine):
        before=self._capture_flows(engine)
        engine.compute()
        after=self._capture_flows(engine)

        return {
            "statistics":engine.statistics(),
            "flow_changes":self._compare_flows(
                before,
                after
            ),
            "congested_lines":engine.congested_lines(90),
            "engine":engine
        }

    def _capture_flows(self,engine):
        flows={}

        for u,v in engine.original_graph.edges():
            flows[(u,v)]=engine.flow_dict.get(
                u,{}
            ).get(v,0)

        return flows

    def _compare_flows(
        self,
        before,
        after,
        excluded_edge=None
    ):
        changes=[]

        for edge in set(before)|set(after):
            if edge==excluded_edge:
                continue

            old=before.get(edge,0)
            new=after.get(edge,0)

            if old!=new:
                changes.append({
                    "source":edge[0],
                    "target":edge[1],
                    "before":old,
                    "after":new,
                    "change":new-old
                })

        return sorted(
            changes,
            key=lambda x:abs(x["change"]),
            reverse=True
        )
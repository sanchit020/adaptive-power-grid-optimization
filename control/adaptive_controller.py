from optimization.engine import PowerFlowEngine
from demand.demand_profiles import DemandProfile
from optimization.priority_manager import PriorityManager

class AdaptiveController:
    def __init__(self,grid,base_demand):
        self.grid=grid
        self.base_demand=base_demand.copy()
        self.hour=0
        self.history=[]
        self.current_engine=None
        self.current_demand=None
        self.active_failures={}

    def step(self):
        original_demand=DemandProfile().apply(
            self.base_demand,
            self.hour
        )

        initial_engine=self._create_engine(
            original_demand
        )

        initial_stats=initial_engine.statistics()

        initial_flows=self._capture_flows(
            initial_engine
        )

        final_demand=original_demand.copy()
        final_engine=initial_engine
        shed_loads=[]

        if initial_stats["unsatisfied"]>0:
            final_demand,final_engine,shed_loads=(
                self._adaptive_load_shedding(
                    original_demand
                )
            )

        final_stats=final_engine.statistics()

        final_flows=self._capture_flows(
            final_engine
        )

        flow_changes=self._compare_flows(
            initial_flows,
            final_flows
        )

        congested=final_engine.congested_lines(
            90
        )

        critical=[
            line
            for line in congested
            if line["risk"]=="CRITICAL"
        ]

        health=final_engine.network_health()

        original_total=int(
            original_demand["demand"].sum()
        )

        final_total=int(
            final_demand["demand"].sum()
        )

        snapshot={
            "hour":self.hour,
            "time":f"{self.hour%24:02d}:00",
            "original_demand":original_total,
            "adapted_demand":final_total,
            "delivered":final_stats["power_delivered"],
            "unsatisfied":final_stats["unsatisfied"],
            "efficiency":round(
                final_stats["efficiency"],
                2
            ),
            "health":health["health_score"],
            "congested_lines":len(congested),
            "critical_lines":len(critical),
            "failed_lines":len(
                self.active_failures
            ),
            "shed_loads":shed_loads,
            "shed_power":original_total-final_total,
            "flow_changes":flow_changes
        }

        self.current_engine=final_engine
        self.current_demand=final_demand

        self.history.append(
            snapshot
        )

        self._update_failures()

        self.hour+=1

        return snapshot

    def _adaptive_load_shedding(self,demand):
        working=demand.copy()

        manager=PriorityManager(
            working
        )

        ordered=manager.get_sorted_loads().sort_values(
            by=["score","demand"],
            ascending=[True,False]
        )

        shed={}

        engine=self._create_engine(
            working
        )

        while engine.statistics()["unsatisfied"]>0:
            deficit=engine.statistics()[
                "unsatisfied"
            ]

            changed=False

            for _,row in ordered.iterrows():
                node=row["node"]

                index=working[
                    working["node"]==node
                ].index

                if len(index)==0:
                    continue

                idx=index[0]

                current=int(
                    working.loc[
                        idx,
                        "demand"
                    ]
                )

                if current<=0:
                    continue

                reduction=min(
                    current,
                    max(
                        1,
                        int(deficit)
                    )
                )

                working.loc[
                    idx,
                    "demand"
                ]=current-reduction

                shed[node]=(
                    shed.get(
                        node,
                        0
                    )+reduction
                )

                engine=self._create_engine(
                    working
                )

                changed=True

                if engine.statistics()[
                    "unsatisfied"
                ]==0:
                    break

            if not changed:
                break

        shed_loads=[
            {
                "node":node,
                "shed":amount
            }
            for node,amount in shed.items()
        ]

        return (
            working,
            engine,
            shed_loads
        )

    def _create_engine(self,demand):
        engine=PowerFlowEngine(
            self.grid,
            demand
        )

        self._apply_failures(
            engine
        )

        engine.compute()

        return engine

    def fail_line(
        self,
        source,
        target,
        repair_hours=3
    ):
        graph=self.grid.get_graph()

        if not graph.has_edge(
            source,
            target
        ):
            return False

        self.active_failures[
            (source,target)
        ]=max(
            1,
            int(repair_hours)
        )

        return True

    def restore_line(
        self,
        source,
        target
    ):
        key=(
            source,
            target
        )

        if key not in self.active_failures:
            return False

        del self.active_failures[key]

        return True

    def _apply_failures(self,engine):
        for source,target in self.active_failures:
            engine.disable_line(
                source,
                target
            )

    def _update_failures(self):
        restored=[]

        for line in list(
            self.active_failures
        ):
            self.active_failures[line]-=1

            if self.active_failures[line]<=0:
                restored.append(
                    line
                )

        for line in restored:
            del self.active_failures[line]

    def _capture_flows(self,engine):
        flows={}

        for u,v in engine.original_graph.edges():
            flows[
                (u,v)
            ]=engine.flow_dict.get(
                u,
                {}
            ).get(
                v,
                0
            )

        return flows

    def _compare_flows(
        self,
        before,
        after
    ):
        changes=[]

        for edge in set(before)|set(after):
            old=before.get(
                edge,
                0
            )

            new=after.get(
                edge,
                0
            )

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
            key=lambda x:abs(
                x["change"]
            ),
            reverse=True
        )

    def run(self,hours=24):
        results=[]

        for _ in range(hours):
            results.append(
                self.step()
            )

        return results

    def latest(self):
        if not self.history:
            return None

        return self.history[-1]

    def get_engine(self):
        return self.current_engine

    def get_history(self):
        return self.history

    def reset(self):
        self.hour=0
        self.history=[]
        self.current_engine=None
        self.current_demand=None
        self.active_failures={}
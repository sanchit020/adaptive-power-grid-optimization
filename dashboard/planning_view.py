"""
planning_view.py

Capacity Planning Dashboard
"""

import streamlit as st

from simulation.simulator import GridSimulator


class PlanningView:

    def __init__(self, power_grid, demand_df):

        self.grid = power_grid
        self.demand = demand_df

        self.simulator = GridSimulator(
            power_grid,
            demand_df
        )


    def render(self):

        st.subheader("Transmission Capacity Planner")

        graph = self.grid.get_graph()

        edges = []

        for u, v, data in graph.edges(data=True):

            edges.append(

                (

                    f"{u} → {v}",

                    u,

                    v,

                    data["capacity"]

                )

            )

        labels = [e[0] for e in edges]

        selected = st.selectbox(

            "Transmission Line",

            labels,

            key="planner_edge"

        )

        selected_edge = next(

            e

            for e in edges

            if e[0] == selected

        )

        source = selected_edge[1]

        target = selected_edge[2]

        current_capacity = selected_edge[3]

        new_capacity=st.slider(
            "New Capacity (MW)",
            min_value=float(current_capacity),
            max_value=float(current_capacity*3),
            value=float(current_capacity),
            step=10.0
        )

        if st.button(

            "Run Capacity Planning"

        ):

            result = self.simulator.simulate_upgrade(

                source,

                target,

                new_capacity

            )

            before = result["before"]

            after = result["after"]

            c1, c2, c3 = st.columns(3)

            with c1:

                st.metric(

                    "Before",

                    f"{before['power_delivered']} MW"

                )

            with c2:

                st.metric(

                    "After",

                    f"{after['power_delivered']} MW"

                )

            with c3:

                delta = (

                    after["power_delivered"]

                    -

                    before["power_delivered"]

                )

                st.metric(

                    "Improvement",

                    f"{delta} MW"

                )

            if delta == 0:

                st.warning(

                    "Increasing this line does not improve network capacity.\n\n"

                    "Another bottleneck is limiting the system."

                )

            else:

                st.success(

                    f"Delivered power increased by {delta} MW."

                )

            st.divider()

            st.write("### Upgrade Summary")

            st.table({

                "Property": [

                    "Transmission Line",

                    "Old Capacity",

                    "New Capacity",

                    "Maximum Flow",

                    "Demand Satisfaction"

                ],

                "Value": [

                    f"{source} → {target}",

                    f"{current_capacity} MW",

                    f"{new_capacity} MW",

                    f"{after['power_delivered']} MW",

                    f"{after['efficiency']:.2f}%"

                ]

            })
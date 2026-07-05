"""
simulation_view.py

Interactive failure simulation panel.
"""

import streamlit as st
from simulation.simulator import GridSimulator


class SimulationView:

    def __init__(self, power_grid, demand):

        self.power_grid = power_grid
        self.demand = demand

        self.simulator = GridSimulator(
            power_grid,
            demand
        )

    def render(self):

        st.subheader("Transmission Line Failure")

        edges = []

        graph = self.power_grid.get_graph()

        for u, v in graph.edges():

            edges.append(f"{u} -> {v}")

        selected = st.selectbox(

            "Select Transmission Line",

            edges

        )

        source, target = selected.split(" -> ")

        if st.button("Simulate Failure"):

            result = self.simulator.simulate_failure(
                source,
                target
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

                st.metric(
                    "Power Lost",
                    f"{result['power_lost']} MW"
                )

            if result["power_lost"] == 0:

                st.success(
                    f"{selected} failed but the grid maintained supply using redundant transmission paths."
                )

            else:

                st.error(
                    f"{selected} failure reduced delivered power by {result['power_lost']} MW."
                )

            st.json(result)
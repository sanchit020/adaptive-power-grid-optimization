import streamlit as st
import pandas as pd

from analysis.contingency import ContingencyAnalyzer


class ContingencyView:

    def __init__(self, grid, demand):

        self.grid = grid
        self.demand = demand

    def render(self):

        st.subheader("N-1 Contingency Analysis")

        analyzer = ContingencyAnalyzer(
            self.grid,
            self.demand
        )

        results = analyzer.analyze()

        df = pd.DataFrame(results)

        df["impact"] = df["impact"].round(2)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Most Critical Failures")

        chart = df.sort_values(
            "loss",
            ascending=False
        ).head(10)

        st.bar_chart(
            chart.set_index("line")["loss"]
        )
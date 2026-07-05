import streamlit as st
import pandas as pd


class UtilizationView:

    def __init__(self, engine):
        self.engine = engine

    def render(self):

        st.subheader("Transmission Line Utilization")

        bottlenecks = self.engine.bottlenecks()

        df = pd.DataFrame(bottlenecks)

        if df.empty:
            st.info("No transmission lines found.")
            return

        df = df[
            [
                "source",
                "target",
                "flow",
                "capacity",
                "utilization",
                "risk"
            ]
        ]

        df["utilization"] = df["utilization"].round(2)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
"""
metrics.py

Dashboard KPI components.
"""

import streamlit as st


class DashboardMetrics:

    def __init__(self, engine):

        self.engine = engine

        self.stats = engine.statistics()

        self.health = engine.network_health()


    def render(self):

        c1, c2, c3, c4 = st.columns(4)

        with c1:

            st.metric(

                "Maximum Flow",

                f"{self.stats['power_delivered']} MW"

            )

        with c2:

            st.metric(

                "Demand Satisfaction",

                f"{self.stats['efficiency']:.2f}%"

            )

        with c3:

            st.metric(

                "Health Score",

                f"{self.health['health_score']:.2f}"

            )

        with c4:

            st.metric(

                "Critical Lines",

                self.health["critical_lines"]

            )


    def alerts(self):

        alerts = []

        for line in self.engine.bottlenecks():

            if line["risk"] == "CRITICAL":

                alerts.append(

                    f"{line['source']} → {line['target']}"

                )

        return alerts


    def render_alerts(self):

        alerts = self.alerts()

        st.subheader("⚠ Active Alerts")

        if not alerts:

            st.success("No critical transmission lines.")

            return

        for alert in alerts[:6]:

            st.error(alert)
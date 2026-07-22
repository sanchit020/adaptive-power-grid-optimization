import sys
from pathlib import Path
import pandas as pd
import streamlit as st

ROOT=Path(__file__).resolve().parent.parent

if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from grid.loader import GridDataLoader
from grid.graph_builder import PowerGrid
from optimization.engine import PowerFlowEngine
from control.adaptive_controller import AdaptiveController
from dashboard.metrics import DashboardMetrics
from dashboard.utilization_view import UtilizationView
from dashboard.contingency_view import ContingencyView
from dashboard.graph_view import GraphView
from dashboard.simulation_view import SimulationView
from dashboard.planning_view import PlanningView

st.set_page_config(
    page_title="Adaptive Power Grid",
    page_icon="⚡",
    layout="wide"
)

loader=GridDataLoader()
data=loader.load_all()

grid=PowerGrid(
    data["nodes"],
    data["edges"]
)

engine=PowerFlowEngine(
    grid,
    data["demand"]
)

engine.compute()

stats=engine.statistics()
nodes=engine.node_statistics()

st.title("⚡ Adaptive Power Grid Optimization Engine")

st.caption(
    "Dynamic Power Distribution • Adaptive Network Optimization • Failure-Aware Reconfiguration"
)

st.divider()

metrics=DashboardMetrics(engine)
metrics.render()

st.divider()

metrics.render_alerts()

st.divider()

overview,network,simulation,planning,contingency,adaptive=st.tabs(
    [
        "Overview",
        "Network",
        "Simulation",
        "Planning",
        "Contingency",
        "Adaptive Optimization"
    ]
)

with overview:
    st.subheader("Grid Summary")

    left,right=st.columns(2)

    with left:
        st.markdown("### Network")
        st.write(f"**Generators:** {nodes['generators']}")
        st.write(f"**Substations:** {nodes['substations']}")
        st.write(f"**Consumers:** {nodes['consumers']}")
        st.write(f"**Transmission Lines:** {nodes['edges']}")

    with right:
        st.markdown("### Performance")
        st.write(f"**Maximum Flow:** {stats['power_delivered']} MW")
        st.write(f"**Total Demand:** {stats['total_demand']} MW")
        st.write(f"**Unsatisfied Demand:** {stats['unsatisfied']} MW")

    st.divider()

    utilization=UtilizationView(engine)
    utilization.render()

with network:
    st.subheader("Interactive Power Grid")

    graph=GraphView(engine)

    st.plotly_chart(
        graph.create_figure(),
        use_container_width=True
    )

with simulation:
    simulator=SimulationView(
        grid,
        data["demand"]
    )

    simulator.render()

with planning:
    planner=PlanningView(
        grid,
        data["demand"]
    )

    planner.render()

with contingency:
    cont=ContingencyView(
        grid,
        data["demand"]
    )

    cont.render()

with adaptive:
    st.subheader("Adaptive Grid Optimization")

    st.caption(
        "Dynamic demand, automatic network re-optimization, failure adaptation and priority-based load protection"
    )

    if "adaptive_controller" not in st.session_state:
        st.session_state.adaptive_controller=AdaptiveController(
            grid,
            data["demand"]
        )

    controller=st.session_state.adaptive_controller

    c1,c2,c3=st.columns(3)

    with c1:
        if st.button(
            "Advance One Hour",
            use_container_width=True
        ):
            controller.step()

    with c2:
        if st.button(
            "Run 24 Hours",
            use_container_width=True
        ):
            controller.run(24)

    with c3:
        if st.button(
            "Reset Simulation",
            use_container_width=True
        ):
            controller.reset()

    st.divider()

    st.subheader("Transmission Line Failure")

    graph_data=grid.get_graph()

    edges=[
        f"{u} -> {v}"
        for u,v in graph_data.edges()
    ]

    selected_edge=st.selectbox(
        "Select Transmission Line",
        edges,
        key="adaptive_failure_line"
    )

    repair_hours=st.slider(
        "Repair Time",
        min_value=1,
        max_value=12,
        value=3,
        step=1
    )

    if st.button(
        "Trigger Failure",
        use_container_width=True
    ):
        source,target=selected_edge.split(" -> ")

        success=controller.fail_line(
            source,
            target,
            repair_hours
        )

        if success:
            st.warning(
                f"{selected_edge} failed for {repair_hours} simulation hours."
            )
        else:
            st.error(
                "Unable to trigger failure."
            )

    latest=controller.latest()

    st.divider()

    if latest:
        st.subheader("Current Adaptive State")

        m1,m2,m3,m4=st.columns(4)

        with m1:
            st.metric(
                "Simulation Time",
                latest["time"]
            )

        with m2:
            st.metric(
                "Dynamic Demand",
                f"{latest['original_demand']} MW"
            )

        with m3:
            st.metric(
                "Power Delivered",
                f"{latest['delivered']} MW"
            )

        with m4:
            st.metric(
                "Efficiency",
                f"{latest['efficiency']:.2f}%"
            )

        m5,m6,m7,m8=st.columns(4)

        with m5:
            st.metric(
                "Adapted Demand",
                f"{latest['adapted_demand']} MW"
            )

        with m6:
            st.metric(
                "Load Curtailed",
                f"{latest['shed_power']} MW"
            )

        with m7:
            st.metric(
                "Failed Lines",
                latest["failed_lines"]
            )

        with m8:
            st.metric(
                "Health Score",
                latest["health"]
            )

        st.divider()

        if latest["failed_lines"]>0:
            st.warning(
                "The grid is operating with active transmission failures. Power flow has been re-optimized using the remaining network."
            )

        if latest["shed_loads"]:
            shed_text=", ".join(
                f"{item['node']} ({item['shed']} MW)"
                for item in latest["shed_loads"]
            )

            st.error(
                "Load curtailment active: "+shed_text
            )
        elif latest["unsatisfied"]==0:
            st.success(
                "Current demand is fully satisfied after optimization."
            )
        else:
            st.warning(
                f"{latest['unsatisfied']} MW remains unsatisfied."
            )

        st.divider()

        current_engine=controller.get_engine()

        if current_engine:
            st.subheader("Current Optimized Network")

            adaptive_graph=GraphView(
                current_engine
            )

            st.plotly_chart(
                adaptive_graph.create_figure(),
                use_container_width=True,
                key=f"adaptive_graph_{controller.hour}"
            )

            st.subheader("Current Transmission Utilization")

            adaptive_utilization=UtilizationView(
                current_engine
            )

            adaptive_utilization.render()

        if latest["flow_changes"]:
            st.divider()

            st.subheader("Network Adaptation")

            increased=[
                change
                for change in latest["flow_changes"]
                if change["change"]>0
            ]

            decreased=[
                change
                for change in latest["flow_changes"]
                if change["change"]<0
            ]

            st.write(
                f"**{len(latest['flow_changes'])} transmission flows changed after re-optimization.**"
            )

            if increased:
                st.markdown("#### Increased Power Flow")

                increased_df=pd.DataFrame(
                    increased
                )

                st.dataframe(
                    increased_df,
                    use_container_width=True,
                    hide_index=True
                )

            if decreased:
                st.markdown("#### Reduced Power Flow")

                decreased_df=pd.DataFrame(
                    decreased
                )

                st.dataframe(
                    decreased_df,
                    use_container_width=True,
                    hide_index=True
                )

        if latest["shed_loads"]:
            st.divider()

            st.subheader("Priority Protection")

            st.write(
                "Lower-priority loads were progressively curtailed and the network was re-optimized to maintain the maximum feasible power distribution."
            )

            shed_text=", ".join(
                f"{item['node']} ({item['shed']} MW)"
                for item in latest["shed_loads"]
            )

            st.write(
                "**Curtailed Loads:** "+shed_text
            )

    else:
        st.info(
            "Advance the simulation to begin dynamic grid optimization."
        )

    if controller.get_history():
        st.divider()

        st.subheader("Optimization History")

        history_df=pd.DataFrame(
            controller.get_history()
        )

        display_columns=[
            "hour",
            "time",
            "original_demand",
            "adapted_demand",
            "delivered",
            "efficiency",
            "health",
            "failed_lines",
            "critical_lines",
            "shed_power"
        ]

        available_columns=[
            column
            for column in display_columns
            if column in history_df.columns
        ]

        st.dataframe(
            history_df[available_columns],
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Demand and Power Delivery")

        chart_df=history_df[
            [
                "hour",
                "original_demand",
                "delivered"
            ]
        ].set_index("hour")

        st.line_chart(
            chart_df
        )

        st.subheader("Grid Health")

        health_df=history_df[
            [
                "hour",
                "health"
            ]
        ].set_index("hour")

        st.line_chart(
            health_df
        )
"""
Adaptive Power Grid Optimization Engine
Dashboard
"""

import sys
from pathlib import Path
from dashboard.planning_view import PlanningView
import streamlit as st
from dashboard.metrics import DashboardMetrics
from dashboard.utilization_view import UtilizationView

from dashboard.contingency_view import ContingencyView

ROOT = Path(__file__).resolve().parent.parent

if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))


from grid.loader import GridDataLoader
from grid.graph_builder import PowerGrid
from optimization.engine import PowerFlowEngine

from dashboard.graph_view import GraphView
from dashboard.simulation_view import SimulationView


st.set_page_config(
    page_title="Adaptive Power Grid",
    page_icon="⚡",
    layout="wide"
)



loader = GridDataLoader()

data = loader.load_all()

grid = PowerGrid(
    data["nodes"],
    data["edges"]
)

engine = PowerFlowEngine(
    grid,
    data["demand"]
)

engine.compute()

stats = engine.statistics()
health = engine.network_health()
nodes = engine.node_statistics()


st.title("⚡ Adaptive Power Grid Optimization Engine")

st.caption(
    "Power Flow Optimization • Failure Simulation • Grid Resilience"
)

st.divider()


metrics = DashboardMetrics(engine)

metrics.render()

st.divider()

metrics.render_alerts()

st.divider()


st.divider()


overview, network, simulation, planning, contingency = st.tabs(
    [
        "Overview",
        "Network",
        "Simulation",
        "Planning",
        "Contingency"
    ]
)


with overview:

    st.subheader("Grid Summary")

    left, right = st.columns(2)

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

        utilization = UtilizationView(engine)
        utilization.render()


with network:

    st.subheader("Interactive Power Grid")

    graph = GraphView(engine)

    st.plotly_chart(
        graph.create_figure(),
        use_container_width=True
    )


with simulation:

    simulator = SimulationView(
        grid,
        data["demand"]
    )

    simulator.render()


with planning:

    planner = PlanningView(

        grid,

        data["demand"]

    )

    planner.render()

with contingency:

    cont = ContingencyView(
        grid,
        data["demand"]
    )

    cont.render()
#  Adaptive Power Grid Optimization Engine

> A graph-based power grid optimization platform for dynamic demand modeling, maximum-flow power distribution, congestion analysis, failure-aware reconfiguration, contingency assessment, and priority-based load curtailment.

---

##  Overview

The **Adaptive Power Grid Optimization Engine** is a software-based power network analysis and optimization platform designed to model how electrical power can be distributed efficiently across a transmission network.

The power grid is represented as a **directed weighted graph** consisting of:

- Generators
- Substations
- Consumers
- Transmission lines
- Generation and transmission capacity constraints
- Dynamic consumer demand

The system uses **graph algorithms and network-flow optimization** to determine the maximum feasible power distribution while respecting physical capacity constraints.

Unlike a static power-flow calculator, the project also introduces an **adaptive control layer** where demand changes over time and the network is repeatedly re-optimized.

The system can respond to:

- Changing hourly demand
- Transmission congestion
- Line failures
- Network topology changes
- Insufficient delivery capacity
- Consumer priority requirements

When conditions change, the engine recalculates the network flow and redistributes power through available transmission paths.

---

##  Project Objective

The primary objective of this project is to demonstrate how **graph optimization can be used to create an adaptive power distribution system**.

The project focuses on the following optimization problem:

> **How can available generation and transmission capacity be used to maximize delivered power while adapting to changing demand, congestion, and network failures?**

The system follows a continuous optimization workflow:

```text
Dynamic Demand
      ↓
Current Grid State
      ↓
Maximum-Flow Optimization
      ↓
Congestion / Failure Detection
      ↓
Network Re-Optimization
      ↓
Power Flow Redistribution
      ↓
Insufficient Capacity?
   ┌───────┴───────┐
   NO              YES
   ↓                ↓
Continue       Priority-Based
Operation       Curtailment
                     ↓
                Re-Optimize
                     ↓
              Final Grid State
                     ↓
               Next Time Step
```

---

##  Key Features

###  Maximum-Flow Power Distribution

The transmission network is modeled as a graph where transmission-line capacities act as edge constraints.

The optimization engine determines the **maximum amount of electrical power that can be delivered from generators to consumers** without exceeding network capacities.

---

###  Dynamic Demand Simulation

Consumer demand changes according to hourly demand profiles.

This allows the system to simulate:

- Low overnight demand
- Morning demand growth
- Daytime variation
- Evening peak demand
- Reduced late-night demand

At every simulation step, the grid is optimized again using the new demand state.

---

###  Adaptive Network Re-Optimization

Whenever grid conditions change, the optimization engine recalculates power distribution across the entire network.

Instead of relying on a single predefined alternate route, the system evaluates the available graph and determines a new feasible power-flow configuration.

---

###  Transmission Failure Simulation

Individual transmission lines can be disabled to simulate grid failures.

The system then:

1. Removes the failed connection from active optimization.
2. Recalculates maximum feasible power flow.
3. Redistributes power through remaining transmission paths.
4. Measures delivery loss and recovery.
5. Maintains the failure for a configurable repair period.
6. Restores the line after repair and re-optimizes the network.

---

###  Power Flow Redistribution

After a demand change or network constraint, transmission flows may change across multiple lines.

The dashboard records:

- Previous flow
- New optimized flow
- Increase or decrease in MW

This makes the effect of network reconfiguration directly observable.

---

###  Congestion and Bottleneck Detection

Transmission-line utilization is continuously evaluated.

Lines are classified according to utilization and operational risk, helping identify:

- Highly utilized lines
- Critical transmission paths
- Network bottlenecks
- Potential expansion candidates

---

###  Priority-Aware Load Curtailment

When the complete requested demand cannot be physically delivered through the available network, the adaptive controller can reduce demand to obtain a feasible operating state.

Consumer loads are assigned priority levels such as:

```text
Critical
High
Medium
Low
```

Lower-priority demand is preferred for curtailment before more important loads where possible.

After curtailment, the network is **re-optimized again** to determine the final feasible power distribution.

---

###  N-1 Contingency Analysis

The system performs contingency analysis by evaluating individual transmission-line failures.

For each failure scenario, it calculates:

- Power delivered before failure
- Power delivered after failure
- Power loss
- Percentage impact

This helps identify the transmission lines whose failure has the greatest effect on grid performance.

---

###  Capacity Planning

The project also supports transmission-capacity analysis.

Users can evaluate how changing the capacity of selected lines affects:

- Maximum deliverable power
- Congestion
- Bottlenecks
- Overall network performance

---

##  Dashboard Overview

The project includes an interactive **Streamlit dashboard** for visualization, simulation, and analysis.

The dashboard contains:

```text
Overview
Network
Simulation
Planning
Contingency
Adaptive Optimization
```

### Grid Summary

The baseline network contains:

- **2 Generators**
- **5 Substations**
- **5 Consumers**
- **17 Transmission Lines**

Under the configured baseline:

- Maximum Flow: **260 MW**
- Total Demand: **260 MW**
- Unsatisfied Demand: **0 MW**

![Grid Summary](assets/grid_summary.png)

---

##  Graph-Based Power Network

The electrical network is represented using a directed graph.

```text
Generators
    ↓
Substations
    ↓
Transmission Network
    ↓
Consumers
```

Each transmission edge contains a maximum MW capacity.

The optimizer determines how power should flow through this network while respecting those limits.

### Baseline Optimized Network

![Baseline Power Grid](assets/network_baseline.png)

The visualization displays:

- Generator nodes
- Substation nodes
- Consumer nodes
- Transmission connections
- Current flow / maximum capacity
- Utilization-based line conditions

This provides a visual representation of the optimized power-distribution state.

---

##  Dynamic Demand and Power Delivery

Demand changes throughout the simulated day.

The adaptive controller recalculates the grid state for each time step rather than treating every scenario as an isolated static calculation.

![Dynamic Demand and Delivery](assets/dynamic_demand_delivery.png)

During lower-demand periods, the grid can satisfy demand without significant adaptation.

As demand increases, transmission constraints may become active and require redistribution or curtailment.

---

##  Adaptive Optimization

The **Adaptive Optimization** module connects dynamic demand, network optimization, failure handling, and load management into a single simulation workflow.

At every simulation hour:

```text
1. Generate current demand
2. Apply active transmission failures
3. Optimize network flow
4. Measure delivered and unsatisfied demand
5. Detect congestion
6. Apply adaptive action if necessary
7. Re-optimize
8. Record the new grid state
9. Advance to the next simulation hour
```

### Normal Adaptive State

In a feasible operating state, dynamic demand can be fully supplied without curtailment.

![Normal Adaptive State](assets/adaptive_normal_state.png)

Example:

```text
Dynamic Demand     238 MW
Power Delivered    238 MW
Efficiency          100%
Load Curtailed        0 MW
```

---

##  Adaptive Load Curtailment

During more constrained operating conditions, the complete requested demand may not be deliverable because of transmission topology and capacity limits.

The controller responds by adapting demand and re-running the optimizer.

![Adaptive Curtailment](assets/adaptive_curtailment.png)

Example adaptive state:

```text
Original Demand    242 MW
Adapted Demand     218 MW
Power Delivered    218 MW
Load Curtailed      24 MW
Final Efficiency    100%
```

The important distinction is that the final efficiency refers to the **adapted feasible demand**.

The optimization objective is not simply to display a shortage, but to find an operating state that the available network can physically support.

---

##  Network Reconfiguration

When demand or network availability changes, the optimizer can produce a different power-flow configuration.

![Reconfigured Network](assets/network_reconfigured.png)

The reconfigured graph demonstrates how generator output and transmission flows change according to the current optimization state.

This behavior is based on **network-wide re-optimization**, rather than a manually hardcoded rerouting path.

---

##  Flow Redistribution Analysis

The adaptive controller records changes between power-flow states.

![Flow Redistribution](assets/flow_redistribution.png)

For each affected transmission line, the system can show:

```text
Source
Target
Before Flow
After Flow
Change in MW
```

This makes the optimization response measurable and helps demonstrate how power distribution changes as the grid adapts.

---

##  N-1 Contingency Analysis

The contingency module evaluates how the network behaves when individual transmission lines fail.

![N-1 Contingency Analysis](assets/contingency_analysis.png)

The analysis ranks failures according to their impact on delivered power.

For example, a highly critical generator connection may cause substantial delivery loss, while failures on redundant transmission paths may have little or no effect because alternative routes remain available.

This provides a simple measure of **network resilience and transmission criticality**.

Additional low-impact and resilient-line results are available in:

`assets/contingency_resilient_lines.png`

---

##  System Architecture

```text
                    ┌─────────────────────┐
                    │      CSV DATA       │
                    │ Nodes / Edges /     │
                    │ Demand / Priority   │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   GridDataLoader    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     PowerGrid       │
                    │  NetworkX Graph     │
                    └──────────┬──────────┘
                               │
                 ┌─────────────┴─────────────┐
                 ▼                           ▼
        ┌──────────────────┐        ┌──────────────────┐
        │ PowerFlowEngine  │        │ Dynamic Demand   │
        │ Maximum Flow     │        │ Profiles         │
        └────────┬─────────┘        └────────┬─────────┘
                 │                           │
                 └─────────────┬─────────────┘
                               ▼
                    ┌─────────────────────┐
                    │ AdaptiveController  │
                    │                     │
                    │ Re-Optimization     │
                    │ Failure Handling    │
                    │ Load Curtailment    │
                    │ State History       │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼─────────────────┐
              ▼                ▼                 ▼
       ┌─────────────┐ ┌──────────────┐ ┌────────────────┐
       │ Contingency │ │   Capacity   │ │   Streamlit    │
       │  Analysis   │ │   Planning   │ │   Dashboard    │
       └─────────────┘ └──────────────┘ └────────────────┘
```

---

##  Optimization Logic

The core grid is represented as:

```text
G = (V, E)
```

where:

- `V` represents generators, substations, and consumers.
- `E` represents transmission connections.

Each transmission edge has capacity:

```text
c(u,v)
```

The optimization engine calculates feasible flow:

```text
f(u,v) ≤ c(u,v)
```

while maintaining flow conservation through intermediate nodes.

The objective is to maximize total delivered power:

```text
Maximize Total Power Delivered
```

subject to:

```text
Transmission Capacity Constraints
Generator Capacity Constraints
Network Connectivity
Consumer Demand Limits
Active Failure Constraints
```

The project uses graph-based **maximum-flow optimization** through NetworkX.

---

##  Failure-Aware Reconfiguration

A transmission failure changes the active topology.

Conceptually:

```text
Normal Grid
    ↓
Line Failure Detected
    ↓
Failed Edge Disabled
    ↓
Maximum Flow Recalculated
    ↓
Alternative Network Paths Used
    ↓
Power Delivery Re-Evaluated
    ↓
Repair Period Completed
    ↓
Line Restored
    ↓
Network Re-Optimized
```

This allows the system to demonstrate how redundancy in the network can help maintain power delivery after failures.

---

##  Project Structure

```text
adaptive-power-grid-optimization/
│
├── analysis/
│
├── assets/
│   ├── adaptive_curtailment.png
│   ├── adaptive_normal_state.png
│   ├── contingency_analysis.png
│   ├── contingency_resilient_lines.png
│   ├── dynamic_demand_delivery.png
│   ├── flow_redistribution.png
│   ├── grid_summary.png
│   ├── network_baseline.png
│   └── network_reconfigured.png
│
├── control/
│   └── adaptive_controller.py
│
├── dashboard/
│   ├── app.py
│   ├── contingency_view.py
│   ├── graph_view.py
│   ├── metrics.py
│   ├── planning_view.py
│   ├── simulation_view.py
│   └── utilization_view.py
│
├── data/
│   ├── nodes.csv
│   ├── edges.csv
│   └── demand.csv
│
├── demand/
│   └── demand_profiles.py
│
├── grid/
│   ├── graph_builder.py
│   └── loader.py
│
├── optimization/
│   ├── engine.py
│   ├── minimum_cut.py
│   ├── priority_manager.py
│   ├── recommendation.py
│   └── rerouting.py
│
├── run.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core application and optimization logic |
| **NetworkX** | Graph modeling and maximum-flow algorithms |
| **Pandas** | Dataset loading and manipulation |
| **Streamlit** | Interactive dashboard |
| **Plotly** | Interactive network visualization |
| **CSV** | Grid topology and demand configuration |

---

##  Dataset Model

### Nodes

The node dataset defines grid components such as:

```text
Generator
Substation
Consumer
```

Generator nodes include finite generation capacity.

---

### Transmission Edges

Each transmission connection contains:

```text
Source
Target
Capacity
```

Capacity represents the maximum power that can flow through the line.

---

### Demand

Consumer demand data defines:

```text
Consumer Node
Base Demand
Priority
```

Demand profiles modify these values dynamically during simulation.

---

##  Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sanchit020/adaptive-power-grid-optimization.git
```

Enter the project directory:

```bash
cd adaptive-power-grid-optimization
```

---

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If required manually:

```bash
pip install pandas networkx streamlit plotly
```

---

##  Running the Project

### Backend Integration Test

Run:

```bash
python run.py
```

This tests:

```text
Dataset Loading
      ↓
Grid Construction
      ↓
Baseline Optimization
      ↓
Failure Re-Optimization
      ↓
24-Hour Dynamic Simulation
      ↓
Persistent Failure / Recovery
      ↓
Adaptive Grid State
```

A successful run ends with:

```text
Integration test completed successfully.
```

---

### Streamlit Dashboard

Run:

```bash
python -m streamlit run dashboard/app.py
```

or:

```bash
streamlit run dashboard/app.py
```

The dashboard will normally open at:

`localhost:8501`

---

##  Example Test Scenario

A useful demonstration workflow is:

```text
1. Start the dashboard

2. Open Adaptive Optimization

3. Advance the simulation to a higher-demand period

4. Select transmission line:
   S2 → S4

5. Set repair duration:
   3 simulation hours

6. Trigger the failure

7. Advance the simulation

8. Observe:
   - Failed-line status
   - Changed network flows
   - Power redistribution
   - Transmission utilization
   - Delivered power
   - Load curtailment if required

9. Continue advancing

10. Observe automatic restoration and re-optimization
```

---

##  Baseline Example

The configured baseline demonstrates:

```text
Generation Capacity     300 MW
Base Demand             260 MW
Power Delivered         260 MW
Demand Satisfaction     100%
Unsatisfied Demand        0 MW
```

The network intentionally contains constrained transmission paths so that congestion, contingency behavior, and adaptive optimization remain meaningful.

---

##  What Makes the Project Adaptive?

The project is not simply:

```text
Read CSV
→ Calculate once
→ Display graph
```

Instead, the adaptive simulation operates as:

```text
Time t
  ↓
Demand Changes
  ↓
Grid State Evaluated
  ↓
Optimization Runs
  ↓
Network State Changes
  ↓
Possible Failure / Congestion / Curtailment
  ↓
New Optimized State
  ↓
Stored in History
  ↓
Time t+1
```

Each time step therefore represents a new network operating condition derived from changing demand and active network constraints.

---

##  Concepts Demonstrated

This project combines concepts from:

### Computer Science

- Graph theory
- Directed weighted graphs
- Maximum-flow algorithms
- Minimum-cut analysis
- Algorithmic optimization
- State-based simulation
- Data processing
- Interactive visualization

### Power Network Analysis

- Generation capacity
- Transmission capacity
- Power distribution
- Line utilization
- Bottleneck detection
- N-1 contingency analysis
- Failure-aware reconfiguration
- Capacity planning
- Load prioritization

---

##  Scope and Limitations

This project is an **optimization and decision-support simulation**, not a full electrical transient or electromagnetic power-system simulator.

It does not attempt to model:

- AC power-flow equations
- Voltage phase angles
- Reactive power
- Frequency dynamics
- Protection relays
- Generator synchronization
- SCADA hardware
- Physical grid switching equipment

Instead, it focuses on:

> **Graph-based transmission capacity, dynamic demand, maximum-flow optimization, contingency analysis, and adaptive network reconfiguration.**

This keeps the project focused on algorithmic optimization while still representing meaningful power-grid behavior.

---

##  Possible Future Enhancements

Future versions could extend the platform with:

- AC/DC power-flow modeling
- Renewable generation variability
- Battery energy storage
- Generator outage simulation
- Cost-aware economic dispatch
- More advanced priority optimization
- Real-time sensor/SCADA integration
- Larger benchmark grid datasets
- Optimization using linear programming
- Predictive demand forecasting
- Automated transmission expansion recommendations

---

##  Conclusion

The **Adaptive Power Grid Optimization Engine** demonstrates how graph algorithms can be applied to power-network optimization and resilience analysis.

The project integrates:

```text
Graph-Based Grid Modeling
          +
Maximum-Flow Optimization
          +
Dynamic Demand
          +
Congestion Analysis
          +
Failure Simulation
          +
Network Re-Optimization
          +
Flow Redistribution
          +
Priority-Aware Curtailment
          +
N-1 Contingency Analysis
```

The result is an interactive platform capable of demonstrating how a constrained power network can **adapt its distribution strategy as demand and network availability change**.

---

##  Author

**Sanchit Saini**

GitHub: `sanchit020`

---

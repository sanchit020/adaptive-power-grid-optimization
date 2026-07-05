#  Adaptive Power Grid Optimization Engine

An intelligent power grid optimization platform that models electrical transmission networks using graph algorithms to optimize power flow, identify bottlenecks, simulate failures, perform contingency analysis, and assist capacity planning through an interactive dashboard.

---

## Overview

This project models a power transmission network as a directed graph where:

- Generators produce electrical power.
- Substations distribute electricity.
- Consumers and industrial loads consume power.

The optimization engine computes the maximum deliverable power while respecting transmission line capacities and provides decision support for grid operators through visualization, failure simulation, rerouting, and planning tools.

---

## Features

- Maximum Flow Optimization
- Interactive Grid Dashboard
- Network Visualization
- Transmission Line Utilization Analysis
- Automatic Bottleneck Detection
- Critical Line Identification
- Minimum Cut Analysis
- Load Priority Management
- Failure Simulation
- Automatic Power Rerouting
- Capacity Planning
- N-1 Contingency Analysis
- Grid Health Assessment
- Operator Recommendations

---

# Dashboard

## Home

![Home](assets/dashboard-home.png.png)

---

## Grid Summary

Provides an overview of network size, demand satisfaction, maximum power flow, and overall grid performance.

![Grid Summary](assets/grid-summary..png)

---

## Network Visualization

Interactive visualization of the power grid showing generators, substations, consumers, and transmission lines.

Critical lines are highlighted in red while healthy lines remain green.

![Network](assets/network-visualization.png)

---

## Transmission Line Utilization

Displays utilization of every transmission line together with congestion level and operational risk.

![Utilization](assets/line-utilization.png)

---

## Active Alerts

Automatically highlights overloaded transmission lines requiring immediate operator attention.

![Alerts](assets/active-alerts.png)

---

## Failure Simulation

Simulates failure of any transmission line and calculates:

- Power delivered before failure
- Power delivered after failure
- Power loss
- Network efficiency

![Failure Simulation](assets/failure-simulation.png)

---

## Capacity Planning

Allows operators to increase transmission capacity and evaluate improvements before actual infrastructure investment.

![Capacity Planning](assets/capacity-planner.png)

---

## N-1 Contingency Analysis

Evaluates the impact of every single transmission line failure and ranks components according to network criticality.

![Contingency Analysis](assets/contingency-analysis.png)

---

## Critical Failure Analysis

Visual comparison of transmission line failures ranked by power loss.

![Critical Failure Chart](assets/critical-failure-chart.png)

---

# Algorithms Used

- Maximum Flow (Edmonds-Karp)
- Minimum Cut
- Breadth First Search
- Graph Traversal
- Network Flow Optimization
- Automatic Alternate Route Discovery
- Capacity Expansion Simulation
- N-1 Contingency Analysis

---

# Project Structure

```
adaptive-power-grid-optimization
│
├── analysis/
├── assets/
├── dashboard/
├── data/
├── grid/
├── optimization/
├── simulation/
│
├── run.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Technology Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Dashboard | Streamlit |
| Graph Engine | NetworkX |
| Data Processing | Pandas |
| Visualization | Plotly |
| Algorithms | Maximum Flow, Minimum Cut, BFS |

---

# Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/adaptive-power-grid-optimization.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run dashboard/app.py
```

or

```bash
python run.py
```

---

# Future Improvements

- Real-time SCADA integration
- Renewable energy forecasting
- AI-based load prediction
- Multi-objective optimization
- Distributed power generation support
- Live IoT sensor integration

---


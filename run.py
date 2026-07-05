from grid.loader import GridDataLoader
from grid.graph_builder import PowerGrid
from grid.visualization import GridVisualizer

from optimization.engine import PowerFlowEngine
from simulation.failure import FailureSimulator
from analysis.capacity_planner import CapacityPlanner

from optimization.priority_manager import PriorityManager

from optimization.rerouting import ReroutingEngine
from simulation.simulator import GridSimulator

from optimization.minimum_cut import MinimumCutAnalyzer
from optimization.recommendation import RecommendationEngine
from analysis.grid_analyzer import GridAnalyzer

from analysis.contingency import ContingencyAnalyzer


def main():

    loader = GridDataLoader()
    data = loader.load_all()

    grid = PowerGrid(
        data["nodes"],
        data["edges"]
    )

    grid.summary()

    visualizer = GridVisualizer(grid)
    visualizer.draw()

    engine = PowerFlowEngine(
        grid,
        data["demand"]
    )

    engine.compute()

    engine.print_summary()
    priority = PriorityManager(
        data["demand"]
    )

    priority.print_report()
    minimum_cut = MinimumCutAnalyzer(engine)

    minimum_cut.print_report()

    recommendation = RecommendationEngine(engine)

    recommendation.print_report()
    analysis = GridAnalyzer(engine)

    analysis.report()

    simulator = GridSimulator(
        grid,
        data["demand"]
    )

    failure = simulator.simulate_failure(
        "S2",
        "S4"
    )

    simulator.print_result(failure)

    upgrade = simulator.simulate_upgrade(
        "S2",
        "S4",
        100
    )

    simulator.print_result(upgrade)
    reroute = ReroutingEngine(engine)

    reroute.reroute(
        "S2",
        "S4"
    )
    planner = CapacityPlanner(
    grid,
    data["demand"]
    )

    planner.simulate_upgrade(
        "S2",
        "S4",
        100
    )

    cont = ContingencyAnalyzer(grid,data["demand"])
    results = cont.analyze()

    print("\n========== N-1 CONTINGENCY ==========\n")

    for r in results[:10]:

        print(

            f"{r['line']:15}"

            f" Loss = {r['loss']} MW"

            f" ({r['impact']:.1f}%)"

        )

    print("\n===============================\n")


if __name__ == "__main__":
    main()
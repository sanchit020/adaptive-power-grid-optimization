from grid.loader import GridDataLoader
from grid.graph_builder import PowerGrid
from optimization.engine import PowerFlowEngine
from optimization.rerouting import ReroutingEngine
from control.adaptive_controller import AdaptiveController

def print_state(title,stats):
    print(f"\n========== {title} ==========\n")
    for key,value in stats.items():
        if key not in ["flow_changes","shed_loads"]:
            print(f"{key}: {value}")
    if stats.get("shed_loads"):
        print(
            "shed_loads:",
            ", ".join(stats["shed_loads"])
        )
    print("\n================================\n")

def print_flow_changes(changes):
    if not changes:
        print("No transmission flow changes.")
        return

    print("\nFlow Redistribution\n")

    for change in changes:
        sign="+" if change["change"]>0 else ""
        print(
            f"{change['source']} -> {change['target']} | "
            f"{change['before']:.1f} -> {change['after']:.1f} MW | "
            f"{sign}{change['change']:.1f} MW"
        )

def main():
    print("\nADAPTIVE POWER GRID OPTIMIZATION ENGINE\n")

    loader=GridDataLoader()
    data=loader.load_all()

    print("Datasets loaded successfully.")

    grid=PowerGrid(
        data["nodes"],
        data["edges"]
    )

    print("Grid constructed successfully.")

    grid.summary()

    engine=PowerFlowEngine(
        grid,
        data["demand"]
    )

    engine.compute()

    print("\nBASELINE OPTIMIZATION")
    engine.print_summary()

    print(
        "Total Generation Capacity:",
        grid.total_generation_capacity(),
        "MW"
    )

    print("\n========== FAILURE REOPTIMIZATION ==========\n")

    rerouter=ReroutingEngine(
        grid,
        data["demand"]
    )

    failure=rerouter.optimize_after_failure(
        "S2",
        "S4"
    )

    if failure["success"]:
        print("Failed Line:",failure["failed_line"])
        print(
            "Before Delivery:",
            failure["before"]["power_delivered"],
            "MW"
        )
        print(
            "After Delivery:",
            failure["after"]["power_delivered"],
            "MW"
        )
        print(
            "Power Lost:",
            failure["power_lost"],
            "MW"
        )
        print(
            "Recovery:",
            failure["recovery_percent"],
            "%"
        )

        print_flow_changes(
            failure["flow_changes"]
        )
    else:
        print(
            "Failure test failed:",
            failure["reason"]
        )

    print("\n========== ADAPTIVE 24-HOUR TEST ==========\n")

    controller=AdaptiveController(
        grid,
        data["demand"]
    )

    for _ in range(24):
        state=controller.step()

        print(
            f"{state['time']} | "
            f"Demand={state['original_demand']} MW | "
            f"Adapted={state['adapted_demand']} MW | "
            f"Delivered={state['delivered']} MW | "
            f"Efficiency={state['efficiency']:.1f}% | "
            f"Shed={state['shed_power']} MW"
        )

    print("\n========== PERSISTENT FAILURE TEST ==========\n")

    controller.reset()

    for _ in range(8):
        if controller.hour==2:
            success=controller.fail_line(
                "S2",
                "S4",
                repair_hours=3
            )

            if success:
                print(
                    "\nEVENT: S2 -> S4 FAILED "
                    "for 3 hours\n"
                )

        state=controller.step()

        print(
            f"{state['time']} | "
            f"Demand={state['original_demand']} MW | "
            f"Delivered={state['delivered']} MW | "
            f"Failed Lines={state['failed_lines']} | "
            f"Shed={state['shed_power']} MW"
        )

    print("\n========== FINAL RESULT ==========\n")

    latest=controller.latest()

    print_state(
        "LATEST GRID STATE",
        latest
    )

    print(
        "Integration test completed successfully."
    )

if __name__=="__main__":
    main()
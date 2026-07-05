"""
loader.py

Loads and validates all project datasets.
"""

from pathlib import Path
import pandas as pd


class GridDataLoader:
    """Loads CSV files required for the power grid."""

    def __init__(self, data_folder="data"):
        self.data_folder = Path(data_folder)

    def load_nodes(self):
        file = self.data_folder / "nodes.csv"

        if not file.exists():
            raise FileNotFoundError(f"{file} not found.")

        nodes = pd.read_csv(file)

        required_columns = {
            "id",
            "name",
            "type",
            "x",
            "y"
        }

        self._validate(nodes, required_columns, "nodes.csv")

        return nodes

    def load_edges(self):
        file = self.data_folder / "edges.csv"

        if not file.exists():
            raise FileNotFoundError(f"{file} not found.")
        edges = pd.read_csv(file)

        required_columns = {
            "source",
            "target",
            "capacity"
        }

        self._validate(edges, required_columns, "edges.csv")

        return edges

    def load_demand(self):
        file = self.data_folder / "demand.csv"

        if not file.exists():
            raise FileNotFoundError(f"{file} not found.")

        demand = pd.read_csv(file)

        required_columns = {
            "node",
            "demand",
            "priority"
        }

        self._validate(demand, required_columns, "demand.csv")

        return demand

    @staticmethod
    def _validate(df, required_columns, filename):
        missing = required_columns - set(df.columns)

        if missing:
            raise ValueError(
                f"{filename} is missing columns: {missing}"
            )

    def load_all(self):
        return {
            "nodes": self.load_nodes(),
            "edges": self.load_edges(),
            "demand": self.load_demand()
        }
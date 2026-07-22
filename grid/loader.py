from pathlib import Path
import pandas as pd

class GridDataLoader:
    def __init__(self,data_folder="data"):
        self.data_folder=Path(data_folder)

    def load_nodes(self):
        file=self.data_folder/"nodes.csv"

        if not file.exists():
            raise FileNotFoundError(f"{file} not found.")

        nodes=pd.read_csv(file)

        self._validate(
            nodes,
            {"id","name","type","capacity","x","y"},
            "nodes.csv"
        )

        nodes["id"]=nodes["id"].astype(str).str.strip()
        nodes["name"]=nodes["name"].astype(str).str.strip()
        nodes["type"]=nodes["type"].astype(str).str.strip().str.lower()

        nodes["capacity"]=pd.to_numeric(
            nodes["capacity"],
            errors="raise"
        )

        nodes["x"]=pd.to_numeric(
            nodes["x"],
            errors="raise"
        )

        nodes["y"]=pd.to_numeric(
            nodes["y"],
            errors="raise"
        )

        valid_types={
            "generator",
            "substation",
            "consumer"
        }

        invalid=set(nodes["type"])-valid_types

        if invalid:
            raise ValueError(
                f"nodes.csv contains invalid node types: {invalid}"
            )

        if nodes["id"].duplicated().any():
            duplicates=nodes[
                nodes["id"].duplicated()
            ]["id"].tolist()

            raise ValueError(
                f"nodes.csv contains duplicate IDs: {duplicates}"
            )

        if (nodes["capacity"]<0).any():
            raise ValueError(
                "nodes.csv contains negative capacities."
            )

        generators=nodes[
            nodes["type"]=="generator"
        ]

        if generators.empty:
            raise ValueError(
                "nodes.csv must contain at least one generator."
            )

        if (generators["capacity"]<=0).any():
            raise ValueError(
                "All generators must have positive capacity."
            )

        return nodes

    def load_edges(self):
        file=self.data_folder/"edges.csv"

        if not file.exists():
            raise FileNotFoundError(f"{file} not found.")

        edges=pd.read_csv(file)

        self._validate(
            edges,
            {"source","target","capacity"},
            "edges.csv"
        )

        edges["source"]=edges["source"].astype(str).str.strip()
        edges["target"]=edges["target"].astype(str).str.strip()

        edges["capacity"]=pd.to_numeric(
            edges["capacity"],
            errors="raise"
        )

        if (edges["capacity"]<=0).any():
            raise ValueError(
                "All transmission capacities must be positive."
            )

        if (
            edges[["source","target"]]
            .duplicated()
            .any()
        ):
            raise ValueError(
                "edges.csv contains duplicate transmission lines."
            )

        return edges

    def load_demand(self):
        file=self.data_folder/"demand.csv"

        if not file.exists():
            raise FileNotFoundError(f"{file} not found.")

        demand=pd.read_csv(file)

        self._validate(
            demand,
            {"node","demand","priority"},
            "demand.csv"
        )

        demand["node"]=demand["node"].astype(str).str.strip()

        demand["priority"]=(
            demand["priority"]
            .astype(str)
            .str.strip()
            .str.title()
        )

        demand["demand"]=pd.to_numeric(
            demand["demand"],
            errors="raise"
        )

        if (demand["demand"]<0).any():
            raise ValueError(
                "Demand values cannot be negative."
            )

        valid_priorities={
            "Critical",
            "High",
            "Medium",
            "Low"
        }

        invalid=set(
            demand["priority"]
        )-valid_priorities

        if invalid:
            raise ValueError(
                f"demand.csv contains invalid priorities: {invalid}"
            )

        if demand["node"].duplicated().any():
            raise ValueError(
                "demand.csv contains duplicate consumer nodes."
            )

        return demand

    def _validate_relationships(
        self,
        nodes,
        edges,
        demand
    ):
        node_ids=set(nodes["id"])

        edge_nodes=set(
            edges["source"]
        )|set(
            edges["target"]
        )

        missing=edge_nodes-node_ids

        if missing:
            raise ValueError(
                f"edges.csv references unknown nodes: {missing}"
            )

        consumer_nodes=set(
            nodes[
                nodes["type"]=="consumer"
            ]["id"]
        )

        invalid_demand=set(
            demand["node"]
        )-consumer_nodes

        if invalid_demand:
            raise ValueError(
                f"demand.csv references non-consumer or unknown nodes: {invalid_demand}"
            )

    @staticmethod
    def _validate(
        df,
        required_columns,
        filename
    ):
        missing=required_columns-set(df.columns)

        if missing:
            raise ValueError(
                f"{filename} is missing columns: {missing}"
            )

        if df.empty:
            raise ValueError(
                f"{filename} is empty."
            )

    def load_all(self):
        nodes=self.load_nodes()
        edges=self.load_edges()
        demand=self.load_demand()

        self._validate_relationships(
            nodes,
            edges,
            demand
        )

        return {
            "nodes":nodes,
            "edges":edges,
            "demand":demand
        }
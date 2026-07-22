class DemandProfile:
    def __init__(self):
        self.hourly_profiles={
            "residential":[
                0.55,0.50,0.48,0.47,0.50,0.60,
                0.75,0.90,0.85,0.75,0.70,0.72,
                0.75,0.73,0.70,0.75,0.85,1.00,
                1.25,1.35,1.30,1.15,0.90,0.70
            ],
            "industrial":[
                0.45,0.42,0.40,0.40,0.42,0.50,
                0.65,0.85,1.05,1.20,1.25,1.25,
                1.20,1.20,1.25,1.20,1.10,0.90,
                0.70,0.60,0.55,0.50,0.48,0.45
            ],
            "commercial":[
                0.35,0.32,0.30,0.30,0.32,0.40,
                0.55,0.75,0.95,1.15,1.25,1.30,
                1.30,1.25,1.20,1.15,1.10,0.95,
                0.75,0.60,0.50,0.45,0.40,0.35
            ],
            "critical":[
                0.90,0.88,0.88,0.88,0.90,0.92,
                0.95,1.00,1.05,1.05,1.05,1.05,
                1.05,1.05,1.05,1.05,1.05,1.00,
                1.00,0.98,0.95,0.95,0.92,0.90
            ]
        }

    def apply(self,demand_df,hour):
        updated=demand_df.copy()
        hour=hour%24
        for idx,row in updated.iterrows():
            load_type=self._get_load_type(row)
            multiplier=self.hourly_profiles[load_type][hour]
            base_demand=float(row["demand"])
            updated.loc[idx,"demand"]=max(
                0,
                int(round(base_demand*multiplier))
            )
        return updated

    def _get_load_type(self,row):
        if "load_type" in row.index:
            value=str(row["load_type"]).strip().lower()
            if value in self.hourly_profiles:
                return value
        node=str(row["node"]).upper()
        priority=str(row["priority"]).strip().lower()
        if priority=="critical":
            return "critical"
        if node.startswith("I"):
            return "industrial"
        if node.startswith("C"):
            return "residential"
        return "commercial"

    def get_multiplier(self,load_type,hour):
        load_type=str(load_type).strip().lower()
        hour=hour%24
        return self.hourly_profiles.get(
            load_type,
            self.hourly_profiles["commercial"]
        )[hour]
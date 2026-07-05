import networkx as nx
import plotly.graph_objects as go
import math


class GraphView:

    def __init__(self, engine):
        self.engine = engine

    def create_figure(self):

        G = self.engine.original_graph

        pos = {

            # Generators
            "G1": (-4, 3),
            "G2": (4, 3),

            # Substations
            "S1": (-2, 1),
            "S2": (0, 1),
            "S3": (2, 1),
            "S4": (-1, -1),
            "S5": (1, -1),

            # Consumers
            "C1": (-3, -3),
            "C2": (-1, -3),
            "C3": (1, -3),
            "I1": (3, -3),
            "I2": (5, -3)

        }

        bottlenecks = {}

        for edge in self.engine.bottlenecks():

            bottlenecks[(edge["source"], edge["target"])] = edge

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=[None],
            y=[None],
            mode="markers",
            marker=dict(size=15, color="green"),
            name="Generator"
        ))

        fig.add_trace(go.Scatter(
            x=[None],
            y=[None],
            mode="markers",
            marker=dict(size=15, color="royalblue"),
            name="Substation"
        ))

        fig.add_trace(go.Scatter(
            x=[None],
            y=[None],
            mode="markers",
            marker=dict(size=15, color="darkorange"),
            name="Consumer"
        ))

        fig.add_trace(go.Scatter(
            x=[None],
            y=[None],
            mode="lines",
            line=dict(color="red", width=4),
            name="Critical Line"
        ))

        fig.add_trace(go.Scatter(
            x=[None],
            y=[None],
            mode="lines",
            line=dict(color="green", width=4),
            name="Healthy Line"
        ))


        # -------------------------
        # Draw Transmission Lines
        # -------------------------

        for u, v in G.edges():

            x0, y0 = pos[u]
            x1, y1 = pos[v]
            mx = (x0 + x1) / 2
            my = (y0 + y1) / 2
            

            dx = x1 - x0
            dy = y1 - y0

            length = math.sqrt(dx * dx + dy * dy)

            if length != 0:

                ux = dx / length
                uy = dy / length

                arrow_x = x1 - ux * 0.18
                arrow_y = y1 - uy * 0.18

            else:

                arrow_x = x1
                arrow_y = y1



            info = bottlenecks.get((u, v))

            if info:

                util = info["utilization"]
                risk = info["risk"]
                flow = info["flow"]
                capacity = info["capacity"]

            else:

                util = 0
                risk = "LOW"
                flow = 0
                capacity = G[u][v]["capacity"]

            if risk == "CRITICAL":
                color = "red"
            elif risk == "HIGH":
                color = "orange"
            elif risk == "MEDIUM":
                color = "gold"
            else:
                color = "green"

            width = max(2, capacity / 30)

            fig.add_trace(

                go.Scatter(

                    x=[x0, x1],
                    y=[y0, y1],

                    mode="lines",

                    line=dict(
                        color=color,
                        width=width
                    ),

                    hoverinfo="text",

                    text=(
                        f"{u} ➜ {v}<br>"
                        f"Capacity : {capacity} MW<br>"
                        f"Flow : {flow} MW<br>"
                        f"Utilization : {util:.1f}%<br>"
                        f"Risk : {risk}"
                    ),

                    showlegend=False

                )

            )
            fig.add_trace(

                go.Scatter(

                    x=[arrow_x],

                    y=[arrow_y],

                    mode="markers",

                    marker=dict(

                        symbol="triangle-right",

                        size=12,

                        color=color,

                        line=dict(width=1)

                    ),

                    hoverinfo="skip",

                    showlegend=False

                )

            )
            fig.add_trace(

                go.Scatter(

                    x=[mx],

                    y=[my],

                    mode="text",

                    text=[f"{flow}/{capacity} MW"],

                    textfont=dict(

                        color="white",

                        size=10

                    ),

                    hoverinfo="skip",

                    showlegend=False

                )

            )



        # -------------------------
        # Node Colors
        # -------------------------

        colors = []

        labels = []

        xs = []

        ys = []

        sizes = []

        for node, data in G.nodes(data=True):

            x, y = pos[node]

            xs.append(x)
            ys.append(y)

            labels.append(node)

            if data["type"] == "generator":

                colors.append("green")
                sizes.append(35)

            elif data["type"] == "substation":

                colors.append("royalblue")
                sizes.append(25)

            else:

                colors.append("darkorange")
                sizes.append(20)

        fig.add_trace(

            go.Scatter(

                x=xs,
                y=ys,

                mode="markers+text",

                text=labels,

                textposition="top center",

                marker=dict(

                    size=sizes,
                    color=colors,
                    line=dict(
                        width=2,
                        color="black"
                    )

                ),

                hoverinfo="text",

                hovertext=labels,

                showlegend=False

            )

        )

        fig.update_layout(

            height=700,

            plot_bgcolor="#111111",

            paper_bgcolor="#111111",

            font=dict(
                color="white"
            ),

            margin=dict(
                l=20,
                r=20,
                t=20,
                b=20
            ),

            xaxis=dict(
                visible=False
            ),

            yaxis=dict(
                visible=False
            ),
            legend=dict(

                orientation="h",

                y=1.05,

                x=0

            )


        )

        return fig
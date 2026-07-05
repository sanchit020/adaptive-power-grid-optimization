"""
recommendation.py

Decision support system for
grid operators.
"""


class RecommendationEngine:

    def __init__(self, engine):

        self.engine = engine

    def generate(self):

        report = []

        for line in self.engine.bottlenecks():

            recommendation = None

            util = line["utilization"]

            if util >= 95:

                recommendation = (

                    "Upgrade transmission capacity."

                )

            elif util >= 80:

                recommendation = (

                    "Monitor closely."

                )

            elif util >= 60:

                recommendation = (

                    "Consider alternate routing."

                )

            else:

                recommendation = (

                    "No action required."

                )

            report.append({

                **line,

                "recommendation": recommendation

            })

        return report

    def print_report(self):

        print("\n====== OPERATOR RECOMMENDATIONS ======\n")

        for line in self.generate():

            print(

                f"{line['source']}"

                f" -> "

                f"{line['target']}"

            )

            print(

                f"Utilization : "

                f"{line['utilization']:.1f}%"

            )

            print(

                f"Recommendation : "

                f"{line['recommendation']}"

            )

            print()

        print("======================================\n")
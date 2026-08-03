from __future__ import annotations

import time

from typing import Callable, Any

from rich.table import Table
from rich.panel import Panel

from src.algorithms.astar import astar
from src.algorithms.dijkstra import dijkstra
from src.core.graph import Graph
from src.ui.colors import console



Algorithm = Callable[
    [
        Graph,
        str,
        str
    ],
    tuple[
        float,
        list[str],
        list[Any],
        int
    ]
]




class AlgorithmBenchmark:
    """
    Benchmarks shortest path algorithms.

    Metrics:

        - Average execution time
        - Total cost
        - Visited nodes
        - Path length
        - Route segments
        - Relative performance
    """



    def __init__(
        self,
        graph: Graph,
        iterations: int = 10
    ) -> None:

        self.graph = graph

        self.iterations = iterations



    def run(
        self,
        start: str,
        destination: str
    ) -> list[dict]:
        """
        Runs benchmark on all algorithms.
        """


        algorithms: list[
            tuple[str, Algorithm]
        ] = [

            (
                "Dijkstra",
                dijkstra
            ),

            (
                "A*",
                astar
            )

        ]



        results: list[dict] = []



        for name, algorithm in algorithms:


            results.append(

                self._execute(

                    name,

                    algorithm,

                    start,

                    destination

                )

            )



        self._calculate_relative_performance(

            results

        )


        return results





    def _execute(
        self,
        name: str,
        algorithm: Algorithm,
        start: str,
        destination: str
    ) -> dict:
        """
        Executes one algorithm multiple times
        and calculates average runtime.
        """


        execution_times: list[float] = []

        final_result = None



        for _ in range(

            self.iterations

        ):


            start_time = time.perf_counter()



            result = algorithm(

                self.graph,

                start,

                destination

            )



            execution_times.append(

                time.perf_counter()

                -

                start_time

            )



            final_result = result



        cost, path, routes, visited = final_result



        return {

            "algorithm": name,

            "execution_time":
                sum(execution_times)
                /
                self.iterations,

            "cost": cost,

            "path": path,

            "routes": routes,

            "visited_nodes": visited,

            "path_length": len(path),

            "segments": len(routes),

            "relative_time": 1.0

        }





    def _calculate_relative_performance(
        self,
        results: list[dict]
    ) -> None:
        """
        Calculates runtime ratio compared
        with fastest algorithm.

        Example:

            A*       0.001s
            Dijkstra 0.005s

            A*       Fastest
            Dijkstra 5x slower
        """


        if not results:

            return



        fastest_time = min(

            result["execution_time"]

            for result in results

        )



        for result in results:


            result["relative_time"] = (

                result["execution_time"]

                /

                fastest_time

            )





    @staticmethod
    def print_report(
        results: list[dict]
    ) -> None:
        """
        Displays benchmark results.
        """


        if not results:

            console.print(

                "[warning]No benchmark results.[/warning]"

            )

            return



        console.print()



        console.print(

            Panel.fit(

                "[bold cyan]⚡ Algorithm Performance Report[/bold cyan]"

            )

        )



        table = Table(

            expand=False

        )



        columns = [

            "Algorithm",

            "Avg Time",

            "Visited",

            "Cost",

            "Nodes",

            "Segments",

            "Performance"

        ]



        for column in columns:

            table.add_column(

                column

            )





        fastest_time = min(

            result["execution_time"]

            for result in results

        )



        for result in results:


            if (

                result["execution_time"]

                ==

                fastest_time

            ):

                performance = "Fastest"

            else:

                performance = (

                    f"{result['relative_time']:.2f}x slower"

                )



            table.add_row(

                result["algorithm"],

                f"{result['execution_time']:.6f}s",

                f"{result['visited_nodes']:,}",

                f"{result['cost']:,.2f}",

                str(

                    result["path_length"]

                ),

                str(

                    result["segments"]

                ),

                performance

            )



        console.print(

            table

        )




        fastest = min(

            results,

            key=lambda x: x["execution_time"]

        )



        slowest = max(

            results,

            key=lambda x: x["execution_time"]

        )



        if fastest["algorithm"] != slowest["algorithm"]:

            improvement = (

                slowest["execution_time"]

                /

                fastest["execution_time"]

            )

        else:

            improvement = 1.0





        console.print(

            Panel(

                f"""

[success]
Fastest Algorithm:
{fastest['algorithm']}

Average Time:
{fastest['execution_time']:.6f}s

Performance Gain:
{improvement:.2f}x faster
[/success]

                """,

                title="🏆 Winner"

            )

        )
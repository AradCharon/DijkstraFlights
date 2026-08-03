from __future__ import annotations

from rich.panel import Panel
from rich.table import Table

from src.models.airport import Airport
from src.models.route import Route
from src.ui.colors import console



class RoutePrinter:
    """
    Displays route search results.

    Responsibilities:

        - Route summary
        - Airport information
        - Flight path details
        - Algorithm statistics
    """



    def print_route(
        self,
        path: list[str],
        routes: list[Route],
        airports: dict[str, Airport],
        cost: float,
        algorithm: str | None = None,
        visited_nodes: int | None = None,
        execution_time: float | None = None
    ) -> None:
        """
        Prints complete route report.
        """


        if not path:

            self._print_no_route()

            return



        self._print_header()



        self._print_summary(
            path,
            airports
        )



        self._print_route_steps(
            routes
        )



        self._print_statistics(
            cost,
            algorithm,
            visited_nodes,
            execution_time,
            len(routes)
        )



    def _print_no_route(
        self
    ) -> None:

        console.print(

            Panel(

                "[red]No route found.[/red]",

                title="Result"

            )

        )



    def _print_header(
        self
    ) -> None:

        console.print()

        console.print(

            Panel.fit(

                "[bold cyan]✈ Optimal Flight Route[/bold cyan]"

            )

        )



    def _print_summary(
        self,
        path: list[str],
        airports: dict[str, Airport]
    ) -> None:
        """
        Displays departure and arrival airports.
        """


        start = airports.get(
            path[0]
        )

        destination = airports.get(
            path[-1]
        )


        if not start or not destination:

            return



        table = Table(

            title="Journey Summary",

            expand=False

        )



        table.add_column(
            "Type"
        )


        table.add_column(
            "Airport"
        )


        table.add_column(
            "City"
        )


        table.add_column(
            "Country"
        )



        table.add_row(

            "🛫 Departure",

            start.display_name(),

            start.city,

            start.country

        )



        table.add_row(

            "🛬 Arrival",

            destination.display_name(),

            destination.city,

            destination.country

        )



        console.print(
            table
        )



    def _print_route_steps(
        self,
        routes: list[Route]
    ) -> None:
        """
        Displays flight segments.
        """


        table = Table(

            title="Flight Path",

            expand=False

        )



        table.add_column(
            "Step",
            justify="center"
        )


        table.add_column(
            "From"
        )


        table.add_column(
            "To"
        )


        table.add_column(
            "Airline"
        )


        table.add_column(
            "Distance"
        )



        for index, route in enumerate(

            routes,

            start=1

        ):

            airline = (

                route.airline_name

                if route.airline_name

                else "Unknown Airline"

            )


            table.add_row(

                str(index),

                route.source,

                route.destination,

                airline,

                f"{route.distance:,.0f} km"

            )



        console.print(
            table
        )



    def _print_statistics(
        self,
        cost: float,
        algorithm: str | None,
        visited_nodes: int | None,
        execution_time: float | None,
        segments: int
    ) -> None:
        """
        Displays algorithm performance.
        """


        table = Table(

            title="Performance",

            expand=False

        )



        table.add_column(
            "Metric"
        )


        table.add_column(
            "Value"
        )



        table.add_row(

            "💰 Total Distance",

            f"{cost:,.2f} km"

        )



        table.add_row(

            "🛫 Flight Segments",

            str(segments)

        )



        if algorithm:

            table.add_row(

                "⚙ Algorithm",

                algorithm.upper()

            )



        if visited_nodes is not None:

            table.add_row(

                "🔍 Visited Nodes",

                f"{visited_nodes:,}"

            )



        if execution_time is not None:

            table.add_row(

                "⏱ Execution Time",

                f"{execution_time:.6f}s"

            )



        console.print(
            table
        )
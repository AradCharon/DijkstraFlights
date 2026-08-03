from __future__ import annotations

from rich.prompt import Prompt
from rich.table import Table

from src.core.graph import Graph
from src.models.airport import Airport
from src.ui.colors import console


class AirportSelector:
    """
    Interactive airport selector.

    Features
    --------
    • Top airports (based on real traffic)
    • Search by IATA
    • Search by airport name
    • Search by city
    • Search by country
    """

    def select(
        self,
        graph: Graph,
        title: str = "Select Airport",
    ) -> str | None:

        console.print()
        console.print(f"[primary]{title}[/primary]")

        selected = self._popular_selection(graph)

        if selected:
            return selected

        query = Prompt.ask(
            "\n[info]Search city, airport or IATA[/info]"
        )

        results = self.search(
            graph.airports,
            query,
        )

        if not results:
            console.print(
                "[warning]No airport found.[/warning]"
            )
            return None

        return self._choose_result(results)

    def search(
        self,
        airports: dict[str, Airport],
        query: str,
    ) -> list[Airport]:

        query = query.strip().lower()

        matches = [
            airport
            for airport in airports.values()
            if query
            in (
                f"{airport.iata} "
                f"{airport.name} "
                f"{airport.city} "
                f"{airport.country}"
            ).lower()
        ]

        matches.sort(
            key=lambda airport: airport.name
        )

        return matches[:10]

    def _popular_selection(
        self,
        graph: Graph,
    ) -> str | None:

        airports = graph.airports

        ranked = sorted(
            airports.values(),
            key=lambda airport: len(
                graph.neighbors(airport.iata)
            ),
            reverse=True,
        )[:8]

        if not ranked:
            return None

        table = Table(
            title="🔥 Top Airports (Real Traffic)"
        )

        table.add_column(
            "No.",
            justify="center",
        )

        table.add_column("Airport")

        table.add_column("City")

        table.add_column(
            "Routes",
            justify="right",
        )

        for index, airport in enumerate(
            ranked,
            start=1,
        ):

            table.add_row(
                str(index),
                airport.display_name(),
                airport.city,
                str(len(graph.neighbors(airport.iata))),
            )

        console.print(table)

        choice = Prompt.ask(
            "Choose number or search",
            default="search",
        )

        if choice.isdigit():

            index = int(choice) - 1

            if 0 <= index < len(ranked):
                return ranked[index].iata

        return None

    def _choose_result(
        self,
        airports: list[Airport],
    ) -> str | None:

        table = Table(
            title="Search Results"
        )

        table.add_column("No.")

        table.add_column("IATA")

        table.add_column("Airport")

        table.add_column("City")

        for index, airport in enumerate(
            airports,
            start=1,
        ):

            table.add_row(
                str(index),
                airport.iata,
                airport.name,
                airport.city,
            )

        console.print(table)

        choice = Prompt.ask(
            "Select airport number"
        )

        if not choice.isdigit():
            return None

        index = int(choice) - 1

        if 0 <= index < len(airports):
            return airports[index].iata

        return None
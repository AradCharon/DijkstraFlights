from __future__ import annotations

from src.core.geo import airport_distance
from src.core.graph import Graph
from src.models.airport import Airport


class GraphBuilder:
    """
    Builds the flight graph from loaded datasets.

    Responsibilities
    ----------------
    - Add airport nodes
    - Create flight edges
    - Compute geographic distances
    - Ignore invalid routes
    """

    def build(
        self,
        airports: dict[str, Airport],
        flights: list[dict],
        directed: bool = False,
    ) -> Graph:
        """
        Creates a complete Graph from airport and flight data.
        """

        graph = Graph()

        self._add_airports(
            graph,
            airports,
        )

        self._add_routes(
            graph,
            airports,
            flights,
            directed,
        )

        return graph

    def _add_airports(
        self,
        graph: Graph,
        airports: dict[str, Airport],
    ) -> None:
        """
        Adds airport nodes.
        """

        for airport in airports.values():
            graph.add_airport(airport)

    def _add_routes(
        self,
        graph: Graph,
        airports: dict[str, Airport],
        flights: list[dict],
        directed: bool,
    ) -> None:
        """
        Adds all valid flight routes.
        """

        for flight in flights:

            source_code = (
                flight.get("from", "")
                .strip()
                .upper()
            )

            destination_code = (
                flight.get("to", "")
                .strip()
                .upper()
            )

            if (
                source_code not in airports
                or destination_code not in airports
            ):
                continue

            distance = airport_distance(
                airports[source_code],
                airports[destination_code],
            )

            airline_code = (
                flight.get("airline", "UNKNOWN")
                .strip()
                .upper()
            )

            airline_name = (
                flight.get(
                    "airline_name",
                    "Unknown Airline",
                )
                .strip()
            )

            graph.add_route(
                source=source_code,
                destination=destination_code,
                distance=distance,
                airline_code=airline_code,
                airline_name=airline_name,
            )

            if not directed:
                graph.add_route(
                    source=destination_code,
                    destination=source_code,
                    distance=distance,
                    airline_code=airline_code,
                    airline_name=airline_name,
                )
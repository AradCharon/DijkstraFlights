from __future__ import annotations

from src.models.airport import Airport
from src.models.route import Route


class Graph:
    """
    Directed weighted graph representing the flight network.

    Nodes:
        Airport

    Edges:
        Route
    """

    __slots__ = (
        "airports",
        "routes",
        "_route_keys",
    )

    def __init__(self) -> None:

        self.airports: dict[str, Airport] = {}

        self.routes: dict[str, list[Route]] = {}

        self._route_keys: set[tuple[str, str, str]] = set()

    def add_airport(
        self,
        airport: Airport,
    ) -> None:
        """
        Adds an airport to the graph.
        """

        if not isinstance(airport, Airport):
            raise TypeError("airport must be an Airport object.")

        code = airport.iata

        self.airports[code] = airport
        self.routes.setdefault(code, [])

    def add_route(
        self,
        source: str,
        destination: str,
        distance: float,
        airline_code: str = "UNKNOWN",
        airline_name: str = "Unknown Airline",
    ) -> None:
        """
        Adds a directed route.
        """

        source = source.strip().upper()
        destination = destination.strip().upper()

        if source not in self.airports:
            return

        if destination not in self.airports:
            return

        route_key = (
            source,
            destination,
            airline_code,
        )

        if route_key in self._route_keys:
            return

        self.routes[source].append(
            Route(
                source=source,
                destination=destination,
                distance=distance,
                airline_code=airline_code,
                airline_name=airline_name,
            )
        )

        self._route_keys.add(route_key)

    def neighbors(
        self,
        airport_code: str,
    ) -> list[Route]:
        """
        Returns outgoing routes.
        """

        return self.routes.get(
            airport_code.upper(),
            [],
        )

    def airport(
        self,
        code: str,
    ) -> Airport:
        """
        Returns Airport object.
        """

        return self.airports[code.upper()]

    def has_airport(
        self,
        code: str,
    ) -> bool:
        """
        Returns True if airport exists.
        """

        return code.upper() in self.airports

    def all_airports(self) -> list[Airport]:
        """
        Returns all airports.
        """

        return list(self.airports.values())

    def all_routes(self) -> list[Route]:
        """
        Returns every route.
        """

        return [
            route
            for route_list in self.routes.values()
            for route in route_list
        ]

    @property
    def airport_count(self) -> int:
        """
        Number of airports.
        """

        return len(self.airports)

    @property
    def route_count(self) -> int:
        """
        Number of routes.
        """

        return sum(
            len(route_list)
            for route_list in self.routes.values()
        )

    def __contains__(
        self,
        airport_code: str,
    ) -> bool:

        return self.has_airport(airport_code)

    def __repr__(self) -> str:

        return (
            f"Graph("
            f"airports={self.airport_count}, "
            f"routes={self.route_count})"
        )
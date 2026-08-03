from __future__ import annotations


class Route:
    """
    Represents a directed flight between two airports.

    A Route is a weighted edge in the flight graph.

    Attributes
    ----------
    source : str
        Source airport IATA code.

    destination : str
        Destination airport IATA code.

    distance : float
        Great-circle distance in kilometers.

    airline_code : str
        Airline IATA/ICAO code.

    airline_name : str
        Full airline name.
    """

    __slots__ = (
        "source",
        "destination",
        "distance",
        "airline_code",
        "airline_name",
    )

    def __init__(
        self,
        source: str,
        destination: str,
        distance: float,
        airline_code: str = "UNKNOWN",
        airline_name: str = "Unknown Airline",
    ) -> None:

        self.source = source.strip().upper()
        self.destination = destination.strip().upper()

        self.distance = float(distance)

        self.airline_code = airline_code.strip().upper()
        self.airline_name = airline_name.strip()

    @property
    def cost(self) -> float:
        """
        Optimization cost used by shortest-path algorithms.
        """
        return self.distance

    def __repr__(self) -> str:
        return (
            f"Route("
            f"{self.source} -> {self.destination}, "
            f"{self.distance:.2f} km, "
            f"{self.airline_code})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Route):
            return NotImplemented

        return (
            self.source == other.source
            and self.destination == other.destination
            and self.airline_code == other.airline_code
        )

    def __hash__(self) -> int:
        return hash(
            (
                self.source,
                self.destination,
                self.airline_code,
            )
        )
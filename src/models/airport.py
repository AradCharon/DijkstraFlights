from __future__ import annotations


class Airport:
    """
    Represents an airport node in the flight network graph.

    Each Airport is a vertex (node) used by:
        - Graph structure
        - Dijkstra algorithm
        - A* algorithm
        - Map visualization
    """



    def __init__(
        self,
        iata: str,
        name: str,
        city: str,
        country: str,
        latitude: float,
        longitude: float,
        icao: str = ""
    ) -> None:


        self.iata = iata.upper().strip()

        self.icao = icao.upper().strip()

        self.name = name.strip()

        self.city = city.strip()

        self.country = country.strip()

        self.latitude = float(latitude)

        self.longitude = float(longitude)



        self._validate_coordinates()



    def _validate_coordinates(
        self
    ) -> None:
        """
        Validates geographic coordinates.
        """


        if not (
            -90 <= self.latitude <= 90
        ):

            raise ValueError(
                "Latitude must be between -90 and 90."
            )



        if not (
            -180 <= self.longitude <= 180
        ):

            raise ValueError(
                "Longitude must be between -180 and 180."
            )



    def coordinates(
        self
    ) -> tuple[float, float]:
        """
        Returns geographic coordinates.

        Used by:
            - Haversine distance
            - A* heuristic
            - Map visualization
        """


        return (

            self.latitude,

            self.longitude

        )



    def display_name(
        self
    ) -> str:
        """
        Returns human-readable airport name.
        """


        return (

            f"{self.iata} - "

            f"{self.name}"

        )



    def __repr__(
        self
    ) -> str:

        return (

            "Airport("

            f"{self.iata}, "

            f"{self.city}, "

            f"{self.country}"

            ")"

        )



    def __eq__(
        self,
        other: object
    ) -> bool:

        if not isinstance(
            other,
            Airport
        ):

            return False


        return (
            self.iata == other.iata
        )



    def __hash__(
        self
    ) -> int:

        return hash(
            self.iata
        )
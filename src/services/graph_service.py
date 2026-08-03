from __future__ import annotations

from src.core.graph import Graph
from src.core.data_loader import DataLoader
from src.exceptions.data_error import DataError
from src.models.airport import Airport


class GraphService:
    """
    Service responsible for managing flight graph creation.

    Responsibilities:

        - Load airport data.
        - Build graph structure.
        - Provide graph access.

    This layer separates:
        Data loading
        Graph management
        Application logic
    """



    def __init__(
        self,
        data_directory: str = "data"
    ) -> None:

        self.loader = DataLoader(
            data_directory
        )

        self.graph = Graph()



    def build_graph(
        self
    ) -> Graph:
        """
        Builds flight network graph.

        Returns:
            Initialized Graph object.

        Raises:
            DataError:
                If required datasets are unavailable.
        """


        if not self.loader.exists():

            raise DataError(

                "Required dataset files were not found."

            )



        airports = self.loader.load_airports()



        if not airports:

            raise DataError(

                "No valid airports found in dataset."

            )



        for airport in airports.values():

            self.graph.add_airport(
                airport
            )



        routes = self.loader.load_routes()

        airlines = self.loader.load_airlines()



        for route in routes:


            source = route.get(
                "from"
            )


            destination = route.get(
                "to"
            )


            if (

                not source

                or

                not destination

            ):

                continue



            if (

                not self.graph.has_airport(source)

                or

                not self.graph.has_airport(destination)

            ):

                continue



            airline_code = route.get(

                "airline",

                "UNKNOWN"

            )


            airline_name = airlines.get(

                airline_code,

                route.get(

                    "airline_name",

                    "Unknown Airline"

                )

            )



            self.graph.add_route(

                source,

                destination,

                self._calculate_distance(

                    self.graph.airport(source),

                    self.graph.airport(destination)

                ),

                airline_code,

                airline_name

            )



        return self.graph



    def get_graph(
        self
    ) -> Graph:
        """
        Returns current graph instance.
        """


        return self.graph



    @staticmethod
    def _calculate_distance(
        source: Airport,
        destination: Airport
    ) -> float:
        """
        Calculates geographic distance between airports.
        """

        from src.core.geo import airport_distance


        return airport_distance(

            source,

            destination

        )
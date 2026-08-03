from __future__ import annotations

from src.algorithms.astar import astar
from src.algorithms.dijkstra import dijkstra

from src.core.graph import Graph

from src.exceptions.route_error import RouteError


class RouteService:
    """
    Service responsible for route optimization.

    Provides:

        - Dijkstra shortest path
        - A* shortest path
        - Route validation
    """



    def __init__(
        self,
        graph: Graph
    ) -> None:

        self.graph = graph



    def find_route(
        self,
        start: str,
        destination: str,
        algorithm: str = "astar"
    ) -> dict:
        """
        Finds optimal flight route.

        Args:

            start:
                Starting airport IATA code.

            destination:
                Destination airport IATA code.

            algorithm:
                "astar" or "dijkstra"


        Returns:

            Route result dictionary.


        Raises:

            RouteError:
                If airports are invalid or route unavailable.
        """



        start = start.upper().strip()

        destination = destination.upper().strip()



        self._validate_airports(

            start,

            destination

        )



        algorithm = algorithm.lower()



        if algorithm == "astar":

            result = astar(

                self.graph,

                start,

                destination

            )


        elif algorithm == "dijkstra":

            result = dijkstra(

                self.graph,

                start,

                destination

            )


        else:

            raise RouteError(

                f"Unsupported algorithm: {algorithm}"

            )



        cost, path, routes, visited = result



        if not path:

            raise RouteError(

                f"No route found from {start} to {destination}."

            )



        return {

            "algorithm": algorithm,

            "cost": cost,

            "path": path,

            "routes": routes,

            "visited_nodes": visited

        }



    def _validate_airports(
        self,
        start: str,
        destination: str
    ) -> None:
        """
        Validates airport codes.
        """



        if not self.graph.has_airport(start):

            raise RouteError(

                f"Unknown departure airport: {start}"

            )



        if not self.graph.has_airport(destination):

            raise RouteError(

                f"Unknown destination airport: {destination}"

            )
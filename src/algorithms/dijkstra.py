from __future__ import annotations

import heapq

from src.core.graph import Graph
from src.models.route import Route



def dijkstra(
    graph: Graph,
    start: str,
    destination: str
) -> tuple[
    float,
    list[str],
    list[Route],
    int
]:
    """
    Finds the shortest path using Dijkstra algorithm.

    The weight of each edge is Route.cost.

    Args:
        graph:
            Flight network graph.

        start:
            Starting airport IATA code.

        destination:
            Destination airport IATA code.


    Returns:
        (
            total_cost,
            airport_path,
            used_routes,
            visited_nodes
        )

    """



    start = start.upper()

    destination = destination.upper()



    if not graph.has_airport(start):

        return (
            float("inf"),
            [],
            [],
            0
        )



    if not graph.has_airport(destination):

        return (
            float("inf"),
            [],
            [],
            0
        )



    distances: dict[str, float] = {

        airport: float("inf")

        for airport in graph.airports

    }



    previous_airport: dict[str, str | None] = {

        airport: None

        for airport in graph.airports

    }



    previous_route: dict[str, Route | None] = {

        airport: None

        for airport in graph.airports

    }



    distances[start] = 0.0



    queue: list[tuple[float, str]] = [

        (0.0, start)

    ]



    visited_nodes = 0



    while queue:


        current_cost, current = heapq.heappop(
            queue
        )



        if current_cost > distances[current]:

            continue



        visited_nodes += 1



        if current == destination:

            break



        for route in graph.neighbors(current):


            new_cost = (

                current_cost

                +

                route.cost

            )



            if new_cost < distances[route.destination]:


                distances[route.destination] = new_cost



                previous_airport[route.destination] = current


                previous_route[route.destination] = route



                heapq.heappush(

                    queue,

                    (
                        new_cost,
                        route.destination
                    )

                )





    if distances[destination] == float("inf"):

        return (

            float("inf"),

            [],

            [],

            visited_nodes

        )



    path, routes = _reconstruct_path(

        previous_airport,

        previous_route,

        start,

        destination

    )



    return (

        distances[destination],

        path,

        routes,

        visited_nodes

    )





def _reconstruct_path(
    previous_airport: dict[str, str | None],
    previous_route: dict[str, Route | None],
    start: str,
    destination: str
) -> tuple[list[str], list[Route]]:
    """
    Reconstructs shortest path from parent maps.
    """



    path: list[str] = []

    routes: list[Route] = []



    current = destination



    while current != start:


        path.append(
            current
        )



        route = previous_route[current]



        if route is None:

            return [], []



        routes.append(
            route
        )



        current = previous_airport[current]



        if current is None:

            return [], []





    path.append(
        start
    )



    path.reverse()

    routes.reverse()



    return (
        path,
        routes
    )
from __future__ import annotations

import heapq

from src.core.graph import Graph
from src.core.geo import airport_distance
from src.models.route import Route



def astar(
    graph: Graph,
    start: str,
    goal: str
) -> tuple[
    float,
    list[str],
    list[Route],
    int
]:
    """
    A* shortest path algorithm.

    Formula:

        f(n) = g(n) + h(n)

    where:

        g(n):
            Cost from start to current node.

        h(n):
            Estimated cost from current node
            to goal.

    Heuristic:
        Geographic distance between airports.

    Returns:

        total cost,
        airport path,
        used routes,
        visited nodes
    """



    start = start.upper()
    goal = goal.upper()



    if not graph.has_airport(start):

        return (
            float("inf"),
            [],
            [],
            0
        )



    if not graph.has_airport(goal):

        return (
            float("inf"),
            [],
            [],
            0
        )



    if start == goal:

        return (
            0.0,
            [start],
            [],
            1
        )



    priority_queue = []



    heapq.heappush(

        priority_queue,

        (
            0.0,
            start

        )

    )



    g_score: dict[str, float] = {

        start: 0.0

    }



    came_from: dict[
        str,
        tuple[str, Route]
    ] = {}



    visited = 0



    while priority_queue:


        current_f, current = heapq.heappop(

            priority_queue

        )



        current_g = g_score.get(

            current,

            float("inf")

        )



        # Ignore old heap entries

        if current_f > current_g + _heuristic(

            graph,

            current,

            goal

        ):

            continue



        visited += 1



        if current == goal:

            break



        for route in graph.neighbors(current):


            neighbor = route.destination



            tentative_g = (

                current_g

                +

                route.cost

            )



            old_g = g_score.get(

                neighbor,

                float("inf")

            )



            if tentative_g < old_g:


                g_score[neighbor] = tentative_g



                came_from[neighbor] = (

                    current,

                    route

                )



                h = _heuristic(

                    graph,

                    neighbor,

                    goal

                )



                f = tentative_g + h



                heapq.heappush(

                    priority_queue,

                    (

                        f,

                        neighbor

                    )

                )



    if goal not in g_score:


        return (

            float("inf"),

            [],

            [],

            visited

        )



    path, routes = _reconstruct_path(

        came_from,

        start,

        goal

    )



    return (

        g_score[goal],

        path,

        routes,

        visited

    )





def _heuristic(
    graph: Graph,
    current: str,
    goal: str
) -> float:
    """
    A* heuristic function.

    Uses straight-line geographic distance.

    This is admissible because:

        straight distance <= real flight distance

    """

    return airport_distance(

        graph.airport(current),

        graph.airport(goal)

    )





def _reconstruct_path(
    came_from: dict[str, tuple[str, Route]],
    start: str,
    goal: str
) -> tuple[list[str], list[Route]]:
    """
    Reconstructs final path.
    """

    path = []

    routes = []


    current = goal



    while current != start:


        path.append(

            current

        )


        previous, route = came_from[current]


        routes.append(

            route

        )


        current = previous



    path.append(

        start

    )


    path.reverse()

    routes.reverse()



    return (

        path,

        routes

    )
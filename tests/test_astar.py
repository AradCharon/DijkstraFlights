from src.models.airport import Airport
from src.core.graph import Graph

from src.algorithms.astar import astar
from src.algorithms.dijkstra import dijkstra



def create_airport(
    code: str,
    latitude: float = 0,
    longitude: float = 0
) -> Airport:
    """
    Creates test airport.
    """

    return Airport(

        iata=code,

        icao="TEST",

        name=f"{code} Airport",

        city="Test City",

        country="Test Country",

        latitude=latitude,

        longitude=longitude

    )



def create_test_graph() -> Graph:
    """
    Creates sample graph:

        IKA
         |
        100
         |
        DXB
         |
        200
         |
        LHR

    Direct route:
        IKA -> LHR = 500

    Expected shortest:
        IKA -> DXB -> LHR = 300
    """

    graph = Graph()



    for airport in [

        create_airport(
            "IKA",
            35,
            51
        ),

        create_airport(
            "DXB",
            25,
            55
        ),

        create_airport(
            "LHR",
            51,
            -0.4
        )

    ]:

        graph.add_airport(
            airport
        )



    graph.add_route(
        "IKA",
        "DXB",
        100,
        "TEST",
        "Test Airline"
    )


    graph.add_route(
        "DXB",
        "LHR",
        200,
        "TEST",
        "Test Airline"
    )


    graph.add_route(
        "IKA",
        "LHR",
        500,
        "TEST",
        "Test Airline"
    )



    return graph



def test_astar_shortest_path():

    graph = create_test_graph()


    cost, path, routes, visited = astar(

        graph,

        "IKA",

        "LHR"

    )


    assert cost == 300

    assert path == [

        "IKA",

        "DXB",

        "LHR"

    ]

    assert len(routes) == 2

    assert visited > 0



def test_astar_matches_dijkstra():

    graph = create_test_graph()



    dijkstra_result = dijkstra(

        graph,

        "IKA",

        "LHR"

    )



    astar_result = astar(

        graph,

        "IKA",

        "LHR"

    )



    assert astar_result[0] == dijkstra_result[0]

    assert astar_result[1] == dijkstra_result[1]



def test_astar_no_path():

    graph = Graph()



    graph.add_airport(

        create_airport(
            "IKA"
        )

    )


    graph.add_airport(

        create_airport(
            "LHR"
        )

    )



    cost, path, routes, visited = astar(

        graph,

        "IKA",

        "LHR"

    )



    assert cost == float("inf")

    assert path == []

    assert routes == []

    assert visited > 0



def test_astar_invalid_airport():

    graph = create_test_graph()



    cost, path, routes, visited = astar(

        graph,

        "XXX",

        "LHR"

    )


    assert cost == float("inf")

    assert path == []

    assert routes == []

    assert visited == 0
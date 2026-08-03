from src.models.airport import Airport
from src.core.graph import Graph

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
    Creates sample graph for Dijkstra tests.
    """

    graph = Graph()



    for airport in [

        create_airport("IKA"),

        create_airport("DXB"),

        create_airport("LHR")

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



def test_dijkstra_shortest_path():

    graph = create_test_graph()



    cost, path, routes, visited = dijkstra(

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



def test_dijkstra_no_path():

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



    cost, path, routes, visited = dijkstra(

        graph,

        "IKA",

        "LHR"

    )



    assert cost == float("inf")

    assert path == []

    assert routes == []

    assert visited > 0



def test_dijkstra_invalid_airport():

    graph = create_test_graph()



    cost, path, routes, visited = dijkstra(

        graph,

        "XXX",

        "LHR"

    )



    assert cost == float("inf")

    assert path == []

    assert routes == []

    assert visited == 0
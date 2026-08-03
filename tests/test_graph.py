from src.models.airport import Airport
from src.core.graph import Graph



def create_airport(
    code: str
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

        latitude=0,

        longitude=0

    )



def test_add_airport():

    graph = Graph()



    airport = create_airport(
        "IKA"
    )



    graph.add_airport(
        airport
    )



    assert graph.has_airport(
        "IKA"
    )



    assert graph.airport_count == 1



def test_add_multiple_airports():

    graph = Graph()



    for code in [

        "IKA",

        "DXB",

        "LHR"

    ]:

        graph.add_airport(

            create_airport(
                code
            )

        )



    assert graph.airport_count == 3



def test_add_route():

    graph = Graph()



    graph.add_airport(

        create_airport(
            "IKA"
        )

    )


    graph.add_airport(

        create_airport(
            "DXB"
        )

    )



    graph.add_route(

        "IKA",

        "DXB",

        1200,

        "EK",

        "Emirates"

    )



    routes = graph.neighbors(
        "IKA"
    )



    assert len(routes) == 1



    route = routes[0]



    assert route.destination == "DXB"

    assert route.airline_code == "EK"

    assert route.distance == 1200



def test_duplicate_route():

    graph = Graph()



    graph.add_airport(

        create_airport(
            "IKA"
        )

    )


    graph.add_airport(

        create_airport(
            "DXB"
        )

    )



    graph.add_route(

        "IKA",

        "DXB",

        1200,

        "EK",

        "Emirates"

    )



    graph.add_route(

        "IKA",

        "DXB",

        1200,

        "EK",

        "Emirates"

    )



    assert graph.route_count == 1



def test_invalid_route():

    graph = Graph()



    graph.add_airport(

        create_airport(
            "IKA"
        )

    )



    graph.add_route(

        "IKA",

        "XXX",

        100,

        "TEST",

        "Invalid Airline"

    )



    assert graph.route_count == 0



def test_graph_airport_access():

    graph = Graph()



    graph.add_airport(

        create_airport(
            "IKA"
        )

    )



    airport = graph.airport(
        "IKA"
    )



    assert airport.iata == "IKA"
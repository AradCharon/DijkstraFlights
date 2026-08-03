from src.models.airport import Airport
from src.core.geo import airport_distance



def create_airport(
    iata: str,
    latitude: float,
    longitude: float
) -> Airport:
    """
    Creates airport for geographic tests.
    """

    return Airport(

        iata=iata,

        icao="TEST",

        name=f"{iata} Airport",

        city="Test City",

        country="Test Country",

        latitude=latitude,

        longitude=longitude

    )



def test_airport_distance():

    tehran = create_airport(

        "IKA",

        35.6892,

        51.3890

    )



    dubai = create_airport(

        "DXB",

        25.2048,

        55.2708

    )



    distance = airport_distance(

        tehran,

        dubai

    )



    assert distance > 1000

    assert distance < 2000



def test_same_airport_distance():

    airport = create_airport(

        "IKA",

        35.6892,

        51.3890

    )



    distance = airport_distance(

        airport,

        airport

    )



    assert distance == 0



def test_distance_symmetry():

    airport1 = create_airport(

        "IKA",

        35.6892,

        51.3890

    )



    airport2 = create_airport(

        "DXB",

        25.2048,

        55.2708

    )



    distance1 = airport_distance(

        airport1,

        airport2

    )


    distance2 = airport_distance(

        airport2,

        airport1

    )



    assert distance1 == distance2
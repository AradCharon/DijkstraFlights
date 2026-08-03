from __future__ import annotations

import math

from src.models.airport import Airport


EARTH_RADIUS_KM = 6371.0



def haversine_distance(
    latitude1: float,
    longitude1: float,
    latitude2: float,
    longitude2: float
) -> float:
    """
    Calculates great-circle distance between two coordinates.

    Uses Haversine formula.

    Args:
        latitude1:
            First point latitude.

        longitude1:
            First point longitude.

        latitude2:
            Second point latitude.

        longitude2:
            Second point longitude.

    Returns:
        Distance in kilometers.
    """

    _validate_coordinates(
        latitude1,
        longitude1
    )

    _validate_coordinates(
        latitude2,
        longitude2
    )



    lat1 = math.radians(
        latitude1
    )

    lon1 = math.radians(
        longitude1
    )

    lat2 = math.radians(
        latitude2
    )

    lon2 = math.radians(
        longitude2
    )



    delta_lat = lat2 - lat1

    delta_lon = lon2 - lon1



    a = (

        math.sin(
            delta_lat / 2
        ) ** 2

        +

        math.cos(lat1)

        *

        math.cos(lat2)

        *

        math.sin(
            delta_lon / 2
        ) ** 2

    )



    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )


    return (
        EARTH_RADIUS_KM * c
    )





def airport_distance(
    airport1: Airport,
    airport2: Airport
) -> float:
    """
    Calculates distance between two airports.

    Used by:
        - GraphBuilder
        - A* heuristic
        - Visualization

    Returns:
        Distance in kilometers.
    """


    return haversine_distance(

        airport1.latitude,

        airport1.longitude,

        airport2.latitude,

        airport2.longitude

    )





def _validate_coordinates(
    latitude: float,
    longitude: float
) -> None:
    """
    Validates geographic coordinates.
    """


    if not (
        -90 <= latitude <= 90
    ):

        raise ValueError(
            "Latitude must be between -90 and 90."
        )


    if not (
        -180 <= longitude <= 180
    ):

        raise ValueError(
            "Longitude must be between -180 and 180."
        )
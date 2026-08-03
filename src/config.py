from __future__ import annotations


"""
Global configuration for Flight Route Optimizer.
"""


# ==============================
# Data Configuration
# ==============================

DATA_DIRECTORY = "data"


AIRPORTS_FILE = "airports.json"

FLIGHTS_FILE = "flights.json"

AIRLINES_FILE = "airlines.json"



# ==============================
# Algorithm Configuration
# ==============================

DEFAULT_ALGORITHM = "astar"


SUPPORTED_ALGORITHMS = [
    "astar",
    "dijkstra"
]



# ==============================
# Graph Configuration
# ==============================

DEFAULT_DIRECTED_GRAPH = False



# ==============================
# Route Configuration
# ==============================

STOP_PENALTY = 500



# ==============================
# Search Configuration
# ==============================

DEFAULT_SEARCH_LIMIT = 10



TOP_AIRPORTS = [
    "JFK",
    "LHR",
    "DXB",
    "CDG",
    "AMS",
    "IST",
    "SIN",
    "HND",
    "FRA",
    "IKA"
]



# ==============================
# Visualization Configuration
# ==============================

DEFAULT_MAP_FILE = "route_map.html"


DEFAULT_MAP_ZOOM = 3



# ==============================
# Geographic Configuration
# ==============================

EARTH_RADIUS_KM = 6371
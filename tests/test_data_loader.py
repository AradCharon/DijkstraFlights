from pathlib import Path

from src.core.data_loader import DataLoader



def test_loader_paths():

    loader = DataLoader(
        "data"
    )



    assert loader.airports_file.name == (
        "airports.json"
    )


    assert loader.flights_file.name == (
        "flights.json"
    )


    assert loader.airlines_file.name == (
        "airlines.json"
    )



def test_loader_directory():

    loader = DataLoader(
        "data"
    )



    assert loader.data_directory == Path(
        "data"
    )



def test_missing_optional_airlines():

    loader = DataLoader(
        "data"
    )



    airlines = loader.load_airlines()



    assert isinstance(
        airlines,
        dict
    )



def test_load_routes_returns_list():

    loader = DataLoader(
        "data"
    )



    routes = loader.load_routes()



    assert isinstance(
        routes,
        list
    )



def test_load_airports_returns_dictionary():

    loader = DataLoader(
        "data"
    )



    airports = loader.load_airports()



    assert isinstance(
        airports,
        dict
    )
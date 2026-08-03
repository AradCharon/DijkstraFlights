from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "data"


AIRPORTS_FILE = RAW_DIR / "airports.dat"
ROUTES_FILE = RAW_DIR / "routes.dat"
AIRLINES_FILE = RAW_DIR / "airlines.dat"



def save_json(
    data: Any,
    filename: Path
) -> None:
    """
    Saves data as formatted JSON.
    """

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )



def convert_airports() -> dict[str, dict]:
    """
    Converts OpenFlights airports.dat
    into JSON-compatible dictionary.
    """

    if not AIRPORTS_FILE.exists():

        raise FileNotFoundError(
            f"Missing file: {AIRPORTS_FILE}"
        )


    airports: dict[str, dict] = {}


    with open(
        AIRPORTS_FILE,
        "r",
        encoding="utf-8"
    ) as file:


        reader = csv.reader(file)


        for row in reader:

            if len(row) < 8:
                continue


            iata = row[4].strip()


            if (
                not iata
                or iata == "\\N"
            ):
                continue


            try:

                airports[iata] = {

                    "icao": row[5],

                    "name": row[1],

                    "city": row[2],

                    "country": row[3],

                    "latitude": float(row[6]),

                    "longitude": float(row[7])

                }


            except ValueError:

                continue



    return airports



def convert_airlines() -> dict[str, str]:
    """
    Converts OpenFlights airlines.dat.
    """

    airlines: dict[str, str] = {}


    if not AIRLINES_FILE.exists():

        return airlines



    with open(
        AIRLINES_FILE,
        "r",
        encoding="utf-8"
    ) as file:


        reader = csv.reader(file)


        for row in reader:

            if len(row) < 4:
                continue


            code = row[3].strip()


            if (
                code
                and code != "\\N"
            ):

                airlines[code] = row[1]



    return airlines



def convert_routes(
    airports: dict[str, dict],
    airlines: dict[str, str]
) -> list[dict]:
    """
    Converts flight routes.

    Removes duplicated routes.
    """

    if not ROUTES_FILE.exists():

        raise FileNotFoundError(
            f"Missing file: {ROUTES_FILE}"
        )


    routes: list[dict] = []

    visited: set[tuple[str, str, str]] = set()



    with open(
        ROUTES_FILE,
        "r",
        encoding="utf-8"
    ) as file:


        reader = csv.reader(file)


        for row in reader:


            if len(row) < 9:
                continue


            airline_code = row[0]

            source = row[2]

            destination = row[4]


            if (
                source not in airports
                or destination not in airports
            ):
                continue



            key = (
                source,
                destination,
                airline_code
            )


            if key in visited:
                continue


            visited.add(key)



            routes.append(

                {

                    "from": source,

                    "to": destination,

                    "airline": airline_code,

                    "airline_name":
                        airlines.get(
                            airline_code,
                            "Unknown Airline"
                        )

                }

            )


    return routes



def main() -> None:
    """
    Dataset conversion pipeline.
    """

    print(
        "\nConverting OpenFlights dataset..."
    )


    airports = convert_airports()

    airlines = convert_airlines()

    routes = convert_routes(
        airports,
        airlines
    )



    save_json(
        airports,
        OUTPUT_DIR / "airports.json"
    )


    save_json(
        routes,
        OUTPUT_DIR / "flights.json"
    )


    save_json(
        airlines,
        OUTPUT_DIR / "airlines.json"
    )



    print(
        "\nConversion completed successfully."
    )

    print(
        "-" * 40
    )

    print(
        f"Airports : {len(airports):,}"
    )

    print(
        f"Routes   : {len(routes):,}"
    )

    print(
        f"Airlines : {len(airlines):,}"
    )

    print(
        "-" * 40
    )



if __name__ == "__main__":

    try:

        main()

    except FileNotFoundError as error:

        print(
            f"\nError: {error}"
        )

    except Exception as error:

        print(
            f"\nUnexpected error: {error}"
        )
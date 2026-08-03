from __future__ import annotations

import json

from pathlib import Path

from src.models.airport import Airport


class DataLoader:
    """
    Loads flight network datasets.

    Dataset structure:

        data/
        ├── airports.json
        ├── flights.json
        └── airlines.json


    Provides:

        - Airport objects
        - Flight routes
        - Airline mapping
    """



    def __init__(
        self,
        data_directory: str = "data"
    ) -> None:

        self.data_directory = Path(
            data_directory
        )


        self.airports_file = (
            self.data_directory
            /
            "airports.json"
        )


        self.flights_file = (
            self.data_directory
            /
            "flights.json"
        )


        self.airlines_file = (
            self.data_directory
            /
            "airlines.json"
        )



    def _read_json(
        self,
        file_path: Path,
        default
    ):
        """
        Safely reads JSON files.
        """

        if not file_path.exists():

            return default


        try:

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                return json.load(file)


        except (
            json.JSONDecodeError,
            OSError
        ):

            return default



    def load_airports(
        self
    ) -> dict[str, Airport]:
        """
        Loads airport data.
        """

        data = self._read_json(
            self.airports_file,
            {}
        )


        airports: dict[str, Airport] = {}


        if not isinstance(
            data,
            dict
        ):

            return airports



        for code, info in data.items():


            try:

                airport = Airport(

                    iata=str(code)
                    .upper()
                    .strip(),


                    icao=info.get(
                        "icao",
                        ""
                    ),


                    name=info.get(
                        "name",
                        "Unknown Airport"
                    ),


                    city=info.get(
                        "city",
                        "Unknown City"
                    ),


                    country=info.get(
                        "country",
                        "Unknown Country"
                    ),


                    latitude=float(
                        info["latitude"]
                    ),


                    longitude=float(
                        info["longitude"]
                    )

                )


                airports[
                    airport.iata
                ] = airport



            except (
                KeyError,
                TypeError,
                ValueError
            ):

                continue



        return airports




    def load_airlines(
        self
    ) -> dict[str, str]:
        """
        Loads airline codes.

        Example:

            {
                "EK": "Emirates",
                "BA": "British Airways"
            }
        """

        data = self._read_json(
            self.airlines_file,
            {}
        )


        if not isinstance(
            data,
            dict
        ):

            return {}



        airlines = {}



        for code, name in data.items():

            airlines[
                str(code)
                .upper()
                .strip()
            ] = str(name).strip()



        return airlines




    def load_routes(
        self
    ) -> list[dict]:
        """
        Loads flights and enriches
        them with airline names.
        """

        flights = self._read_json(
            self.flights_file,
            []
        )


        if not isinstance(
            flights,
            list
        ):

            return []



        airlines = self.load_airlines()



        routes: list[dict] = []



        for flight in flights:


            if not isinstance(
                flight,
                dict
            ):

                continue



            airline_code = str(

                flight.get(
                    "airline",
                    "UNKNOWN"
                )

            ).upper().strip()



            route = {

                **flight,


                "airline": airline_code,


                "airline_name": airlines.get(

                    airline_code,

                    airline_code

                )

            }



            routes.append(

                route

            )



        return routes




    def exists(
        self
    ) -> bool:
        """
        Checks required datasets.
        """

        return (

            self.airports_file.exists()

            and

            self.flights_file.exists()

        )
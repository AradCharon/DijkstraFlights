from __future__ import annotations

from pathlib import Path
import os
import webbrowser

import folium

from src.models.airport import Airport
from src.models.route import Route


class RouteMap:
    """
    Interactive flight route visualization.

    Features:

        - Real world map
        - Airport markers
        - Flight segments
        - Airline information
        - Distance and cost popup
        - Automatic browser opening
    """


    def __init__(
        self,
        output_file: str = "route_map.html"
    ) -> None:

        self.output_file = Path(
            output_file
        )



    def create(
        self,
        path: list[str],
        routes: list[Route],
        airports: dict[str, Airport]
    ) -> str:


        if len(path) < 2:

            raise ValueError(
                "Route must contain at least two airports."
            )



        coordinates = []

        selected_airports = []



        for code in path:

            airport = airports.get(
                code.upper()
            )


            if airport is None:

                continue



            coordinates.append(
                [
                    airport.latitude,
                    airport.longitude
                ]
            )


            selected_airports.append(
                airport
            )



        if len(coordinates) < 2:

            raise ValueError(
                "Invalid airport coordinates."
            )



        center = [

            sum(
                point[0]
                for point in coordinates
            )
            /
            len(coordinates),


            sum(
                point[1]
                for point in coordinates
            )
            /
            len(coordinates)

        ]



        flight_map = folium.Map(

            location=center,

            zoom_start=4,

            tiles="OpenStreetMap"

        )



        self._add_airport_markers(

            flight_map,

            selected_airports

        )



        self._add_route_lines(

            flight_map,

            coordinates,

            routes

        )



        flight_map.fit_bounds(
            coordinates
        )



        flight_map.save(
            self.output_file
        )



        file_path = str(
            self.output_file.resolve()
        )



        self._open_browser(
            file_path
        )



        return file_path




    def _add_airport_markers(
        self,
        flight_map,
        airports
    ) -> None:


        for airport in airports:


            popup = f"""

            <h3>✈ {airport.iata}</h3>

            <b>{airport.name}</b>

            <br><br>

            City:
            {airport.city}

            <br>

            Country:
            {airport.country}

            """



            folium.Marker(

                location=[

                    airport.latitude,

                    airport.longitude

                ],


                popup=folium.Popup(

                    popup,

                    max_width=300

                ),


                tooltip=airport.iata,


                icon=folium.Icon(

                    color="blue",

                    icon="plane",

                    prefix="fa"

                )

            ).add_to(

                flight_map

            )





    def _add_route_lines(
        self,
        flight_map,
        coordinates,
        routes
    ) -> None:
        """
        Draws flight segments.
        """


        for index, route in enumerate(routes):


            if index + 1 >= len(coordinates):

                break



            segment = [

                coordinates[index],

                coordinates[index + 1]

            ]



            popup = f"""

            <h3>
            ✈ Flight Segment
            </h3>


            <b>
            {route.source}
            →
            {route.destination}
            </b>


            <br><br>


            Airline:

            {route.airline_name}


            <br>


            Airline Code:

            {route.airline_code}


            <br>


            Distance:

            {route.distance:,.0f} km


            <br>


            Cost:

            {route.cost:,.2f}

            """



            folium.PolyLine(

                locations=segment,

                color="blue",

                weight=5,

                opacity=0.8,


                tooltip=(

                    f"{route.source} → "
                    f"{route.destination}"

                )

            ).add_to(

                flight_map

            )



            midpoint = [

                (
                    segment[0][0]
                    +
                    segment[1][0]
                )
                /
                2,


                (
                    segment[0][1]
                    +
                    segment[1][1]
                )
                /
                2

            ]



            folium.Marker(

                location=midpoint,


                popup=folium.Popup(

                    popup,

                    max_width=300

                ),


                icon=folium.Icon(

                    color="purple",

                    icon="info",

                    prefix="fa"

                )

            ).add_to(

                flight_map

            )





    def _open_browser(
        self,
        file_path: str
    ) -> None:


        try:

            if os.name == "nt":

                os.startfile(
                    file_path
                )


            else:

                webbrowser.open(
                    Path(file_path)
                    .resolve()
                    .as_uri()
                )


        except Exception:

            webbrowser.open(

                Path(file_path)
                .resolve()
                .as_uri()

            )
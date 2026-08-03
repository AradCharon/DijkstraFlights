from __future__ import annotations

from typing import Any

from rich.prompt import Prompt

from src.analytics.benchmark import AlgorithmBenchmark
from src.core.data_loader import DataLoader
from src.core.graph_builder import GraphBuilder

from src.services.route_service import RouteService

from src.ui.airport_selector import AirportSelector
from src.ui.colors import console
from src.ui.menu import Menu
from src.ui.route_printer import RoutePrinter

from src.visualization.map import RouteMap


class Application:
    """
    Main application controller.

    Coordinates:

        - Data loading
        - Graph creation
        - Route searching
        - Algorithm benchmarking
        - Map visualization
        - User interaction
    """

    def __init__(self) -> None:

        self.loader = DataLoader()

        self.menu = Menu()

        self.airport_selector = AirportSelector()

        self.route_printer = RoutePrinter()

        self.map_generator = RouteMap()

        self.graph = None

        self.airports: dict[str, Any] = {}

        self.last_route: dict | None = None


    def run(self) -> None:
        """
        Starts application loop.
        """

        self._load_data()

        while True:

            choice = self.menu.display()

            match choice:

                case "1":
                    self.find_route()

                case "2":
                    self.search_airport()

                case "3":
                    self.benchmark()

                case "4":
                    self.generate_map()

                case "0":

                    console.print(
                        "[success]Goodbye ✈[/success]"
                    )

                    break



    def _load_data(self) -> None:
        """
        Loads airport and flight network.
        """

        console.print(
            "[info]Loading flight network...[/info]"
        )

        self.airports = self.loader.load_airports()

        routes = self.loader.load_routes()

        builder = GraphBuilder()

        self.graph = builder.build(
            self.airports,
            routes
        )

        console.print(
            f"[success]"
            f"Network loaded: "
            f"{len(self.airports):,} airports"
            f"[/success]"
        )



    def find_route(self) -> None:
        """
        Finds optimal route.
        """

        start = self.airport_selector.select(
            self.graph,
            "Departure Airport"
        )

        if not start:
            return


        destination = self.airport_selector.select(
            self.graph,
            "Destination Airport"
        )

        if not destination:
            return


        algorithm = self._choose_algorithm()


        service = RouteService(
            self.graph
        )


        result = service.find_route(
            start,
            destination,
            algorithm
        )


        if not result or not result.get("path"):

            console.print(
                "[warning]No route found.[/warning]"
            )

            return



        self.last_route = {

            "result": result,

            "start": start,

            "destination": destination

        }


        self.route_printer.print_route(

            path=result["path"],

            routes=result["routes"],

            airports=self.airports,

            cost=result["cost"],

            algorithm=algorithm,

            visited_nodes=result.get(
                "visited_nodes"
            ),

            execution_time=result.get(
                "execution_time"
            )

        )



    def _choose_algorithm(self) -> str:
        """
        Selects shortest path algorithm.
        """

        console.print(
            "\n[primary]Algorithm[/primary]"
        )

        console.print(
            "1. A* ⭐ Recommended"
        )

        console.print(
            "2. Dijkstra"
        )


        choice = Prompt.ask(

            "Select",

            choices=[
                "1",
                "2"
            ],

            default="1"

        )


        return (

            "dijkstra"

            if choice == "2"

            else "astar"

        )



    def search_airport(self) -> None:
        """
        Searches airports.
        """

        query = Prompt.ask(
            "Search airport"
        )


        results = self.airport_selector.search(
            self.airports,
            query
        )


        if not results:

            console.print(
                "[warning]No airport found.[/warning]"
            )

            return



        for airport in results:

            console.print(

                f"[primary]{airport.iata}[/primary] "
                f"- {airport.name} "
                f"({airport.city}, {airport.country})"

            )



    def benchmark(self) -> None:
        """
        Benchmarks algorithms.
        """

        start = self.airport_selector.select(
            self.graph,
            "Start Airport"
        )


        destination = self.airport_selector.select(
            self.graph,
            "Destination Airport"
        )


        if not start or not destination:
            return



        benchmark = AlgorithmBenchmark(
            self.graph
        )


        results = benchmark.run(
            start,
            destination
        )


        benchmark.print_report(
            results
        )



    def generate_map(self) -> None:
        """
        Generates map for latest route.
        """

        if not self.last_route:

            console.print(

                "[warning]"
                "Search a route first."
                "[/warning]"

            )

            return



        result = self.last_route["result"]


        try:

            file_path = self.map_generator.create(

                path=result["path"],

                routes=result["routes"],

                airports=self.airports

            )


            console.print(

                "[success]"
                f"Map created successfully:\n"
                f"{file_path}"
                "[/success]"

            )


        except ValueError as error:

            console.print(

                f"[warning]{error}[/warning]"

            )
from __future__ import annotations

from src.core.graph import Graph
from src.models.airport import Airport


class SearchService:
    """
    Service responsible for airport searching.

    Supports:

        - IATA code search
        - Name search
        - City search
        - Country search
    """



    def __init__(
        self,
        graph: Graph
    ) -> None:

        self.graph = graph



    def get_airport(
        self,
        code: str
    ) -> Airport | None:
        """
        Returns airport by IATA code.
        """

        code = code.upper().strip()


        if not self.graph.has_airport(code):

            return None


        return self.graph.airport(
            code
        )



    def search(
        self,
        query: str
    ) -> list[Airport]:
        """
        Searches airports by:

            - IATA code
            - Name
            - City
            - Country


        Returns:

            List of matching airports.
        """



        query = query.lower().strip()



        if not query:

            return []



        results: list[Airport] = []



        for airport in self.graph.airports.values():


            if (

                query == airport.iata.lower()

                or

                query in airport.name.lower()

                or

                query in airport.city.lower()

                or

                query in airport.country.lower()

            ):

                results.append(
                    airport
                )



        return results



    def autocomplete(
        self,
        prefix: str,
        limit: int = 10
    ) -> list[Airport]:
        """
        Provides autocomplete suggestions.

        Matches:

            - IATA prefix
            - Airport name prefix
            - City prefix
        """



        prefix = prefix.lower().strip()



        if not prefix:

            return []



        suggestions: list[Airport] = []



        for airport in self.graph.airports.values():


            if (

                airport.iata.lower().startswith(prefix)

                or

                airport.name.lower().startswith(prefix)

                or

                airport.city.lower().startswith(prefix)

            ):

                suggestions.append(
                    airport
                )



                if len(suggestions) >= limit:

                    break



        return suggestions
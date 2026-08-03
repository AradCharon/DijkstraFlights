from __future__ import annotations

from rich.panel import Panel
from rich.prompt import Prompt

from src.ui.colors import console



class Menu:
    """
    Handles main CLI menu.

    Responsibilities:

        - Display application menu
        - Get user selection
    """



    def display(
        self
    ) -> str:
        """
        Displays interactive menu.

        Returns:
            Selected option.
        """



        console.print()



        console.print(

            Panel(

                """
[primary]✈ Flight Route Optimizer[/primary]

[1] Find Optimal Route

[2] Search Airport

[3] Benchmark Algorithms

[4] Generate Route Map

[0] Exit
                """,

                title="Main Menu",

                expand=False

            )

        )



        return Prompt.ask(

            "[primary]Select option[/primary]",

            choices=[

                "1",

                "2",

                "3",

                "4",

                "0"

            ],

            default="1"

        )
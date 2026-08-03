from __future__ import annotations

from rich.console import Console
from rich.theme import Theme



APP_THEME = Theme(

    {

        "primary": "cyan",

        "success": "green",

        "warning": "yellow",

        "error": "red",

        "info": "blue"

    }

)



console = Console(
    theme=APP_THEME
)
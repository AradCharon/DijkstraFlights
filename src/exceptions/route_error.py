from __future__ import annotations


class RouteError(Exception):
    """
    Base exception for route-related errors.

    Raised when:
        - Route cannot be found.
        - Path calculation fails.
        - Invalid route operation occurs.
    """

    pass
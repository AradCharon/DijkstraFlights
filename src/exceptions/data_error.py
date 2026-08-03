from __future__ import annotations


class DataError(Exception):
    """
    Base exception for dataset-related errors.

    Raised when:
        - Dataset files are missing.
        - Dataset format is invalid.
        - Data loading fails.
    """

    pass
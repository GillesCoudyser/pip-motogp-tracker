from dataclasses import dataclass


class RiderNotFoundError(Exception):
    """Raised when a rider cannot be found by id or name."""


@dataclass
class Rider:
    id: int
    name: str
    team: str

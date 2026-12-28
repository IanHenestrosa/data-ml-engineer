from dataclasses import dataclass


@dataclass
class Team:
    id: int
    conference: str
    division: str
    location: str
    name: str
    full_name: str
    abbreviation: str

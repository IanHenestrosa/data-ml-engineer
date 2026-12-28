import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    nfl_api_key: str = field(
        default_factory=lambda: os.getenv("NFL_API_KEY", ""),
        repr=False,
    )

    def __post_init__(self) -> None:
        if not self.nfl_api_key:
            raise ValueError("Missing NFL_API_KEY. ")

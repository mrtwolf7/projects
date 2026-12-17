from dataclasses import dataclass, asdict, field
from datetime import datetime


@dataclass
class Screening:
    cinema_id: str
    title: str
    starts_at: datetime                      # timezone-aware, Europe/London
    booking_url: str | None = None           # None when sold out
    sold_out: bool = False
    film_url: str | None = None
    film_id: str | None = None               # cinema's own id (PCC: number in /film/<id>/)
    certificate: str | None = None           # "U", "PG", "15", "18" ...
    formats: list[str] = field(default_factory=list)   # "35mm", "70mm", "4K" ...
    notes: list[str] = field(default_factory=list)     # "Sing Along", "Intro", "Subtitled" ...

    def to_dict(self) -> dict:
        d = asdict(self)
        d["starts_at"] = self.starts_at.isoformat()
        return d

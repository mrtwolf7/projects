"""Scraper for the Prince Charles Cinema: https://princecharlescinema.com/next-7-days/

Page structure (as rendered):

    ### Schedule: Sunday 13 Dec 2026 to Sunday 20 Dec 2026
    #### Today                      <- first day = start of the schedule
    [Film title](/film/<id>/<slug>) (15)
    35mm                            <- optional tags
    [Book 8:05 pm](/prince-charles-cinema/booknow/<id>/)     or    Sold out 8:20 pm
    #### Monday 14 Dec 2026
    ...

The parser walks the page in document order from the "Schedule:" heading,
tracking the current day and the current film, so it doesn't depend on CSS
classes. Only 7 days are listed, so run it daily.
"""
import re
import sys
from datetime import date, datetime
from zoneinfo import ZoneInfo

import httpx
from bs4 import BeautifulSoup, NavigableString, Tag

from .base import Screening

CINEMA_ID = "prince-charles"
BASE = "https://princecharlescinema.com"
URL = f"{BASE}/next-7-days/"
LONDON = ZoneInfo("Europe/London")

HEADING_DATE_RE = re.compile(r"(\d{1,2})\s+([A-Z][a-z]{2})[a-z]*\s+(\d{4})")
TIME = r"(\d{1,2}):(\d{2})\s*([ap]m)"
BOOK_RE = re.compile(r"Book\s*" + TIME, re.I)
SOLD_OUT_RE = re.compile(r"Sold\s*out\s*" + TIME, re.I)
CERT_RE = re.compile(r"^\(\s*(U|PG|12A|12|15|18|R18|TBC)\s*\)$", re.I)

# Tags can be glued together ("4KSUB", "35mmUnreserved"), so match as tokens.
FORMAT_TOKENS = ["35mm", "70mm", "16mm", "4K"]
NOTE_TOKENS = {
    "Sing Along": "Sing Along",
    "Unreserved": "Unreserved seating",
    "Intro": "Intro / Q&A",
    "Q&A": "Intro / Q&A",
    "SUB": "Subtitled",
    "HOH": "Hard-of-hearing subtitles",
    "£1 MEM": "£1 member screening",
}


def fetch(url: str = URL) -> str:
    r = httpx.get(
        url,
        headers={"User-Agent": "london-cinema-guide/0.1 (personal project)"},
        timeout=20,
        follow_redirects=True,
    )
    r.raise_for_status()
    return r.text


def _to_datetime(day: date, h: str, m: str, ampm: str) -> datetime:
    hour = int(h) % 12 + (12 if ampm.lower() == "pm" else 0)
    return datetime(day.year, day.month, day.day, hour, int(m), tzinfo=LONDON)


def _parse_heading_date(text: str) -> date | None:
    m = HEADING_DATE_RE.search(text)
    if not m:
        return None
    try:
        return datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%d %b %Y").date()
    except ValueError:
        return None


def _tags(buffer: list[str]) -> tuple[list[str], list[str]]:
    text = " ".join(buffer)
    formats = [t for t in FORMAT_TOKENS if t.lower() in text.lower()]
    notes = []
    for token, label in NOTE_TOKENS.items():
        # case-sensitive for short tokens like SUB/HOH to avoid false hits
        if token in text and label not in notes:
            notes.append(label)
    return formats, notes


def parse(html: str) -> list[Screening]:
    soup = BeautifulSoup(html, "html.parser")
    schedule = soup.find(
        lambda t: t.name in ("h2", "h3", "h4") and "Schedule:" in t.get_text()
    )
    if schedule is None:
        raise ValueError("Couldn't find the 'Schedule:' heading: page structure changed?")

    start_day = _parse_heading_date(schedule.get_text(" ", strip=True))
    if start_day is None:
        raise ValueError("Couldn't read the schedule start date")

    current: date | None = None
    film: dict | None = None
    out: dict[tuple, Screening] = {}

    def finish(h, m, ampm, sold_out, booking_url):
        nonlocal film
        if film and current:
            formats, notes = _tags(film["buffer"])
            starts = _to_datetime(current, h, m, ampm)
            out[(film["title"], starts)] = Screening(
                cinema_id=CINEMA_ID,
                title=film["title"],
                starts_at=starts,
                booking_url=booking_url,
                sold_out=sold_out,
                film_url=film["url"],
                film_id=film["id"],
                certificate=film["cert"],
                formats=formats,
                notes=notes,
            )
        film = None

    for el in schedule.next_elements:
        if el is schedule:
            continue

        if isinstance(el, Tag):
            if el.name in ("h2", "h3", "h4", "h5"):
                text = el.get_text(" ", strip=True)
                if text.lower() == "today":
                    current = start_day
                elif (d := _parse_heading_date(text)):
                    current = d
                film = None
            elif el.name == "a":
                href = el.get("href", "")
                label = el.get_text(" ", strip=True)
                if "/film/" in href and label:
                    mid = re.search(r"/film/(\d+)", href)
                    film = {
                        "title": label,
                        "url": href,
                        "id": mid.group(1) if mid else None,
                        "cert": None,
                        "buffer": [],
                    }
                elif "/booknow/" in href and (m := BOOK_RE.search(label)):
                    url = href if href.startswith("http") else BASE + href
                    finish(*m.groups(), sold_out=False, booking_url=url)

        elif isinstance(el, NavigableString) and film:
            s = str(el).strip()
            if not s or s == film["title"]:
                continue
            if CERT_RE.match(s):
                film["cert"] = CERT_RE.match(s).group(1).upper()
                continue
            film["buffer"].append(s)
            if m := SOLD_OUT_RE.search(" ".join(film["buffer"])):
                # drop the "Sold out 8:20 pm" text itself from the tag buffer
                film["buffer"] = [b for b in film["buffer"] if not SOLD_OUT_RE.search(b)
                                  and b.lower() not in ("sold out",)
                                  and not re.fullmatch(TIME, b, re.I)]
                finish(*m.groups(), sold_out=True, booking_url=None)

    return sorted(out.values(), key=lambda s: s.starts_at)


def scrape() -> list[Screening]:
    return parse(fetch())


if __name__ == "__main__":
    # python -m scrapers.prince_charles --save   -> stores real HTML as a test fixture
    if "--save" in sys.argv:
        with open("tests/fixtures/pcc_next_7_days.html", "w", encoding="utf-8") as f:
            f.write(fetch())
        print("saved tests/fixtures/pcc_next_7_days.html")
    else:
        for s in scrape():
            flag = "SOLD OUT" if s.sold_out else "bookable"
            print(s.starts_at.strftime("%a %d %b %H:%M"), "|", s.title,
                  "|", ",".join(s.formats + s.notes), "|", flag)

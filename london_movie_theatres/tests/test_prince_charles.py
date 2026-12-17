"""Two tests:
  * a synthetic sample mirroring the structure of /next-7-days/ (always runs)
  * the real saved page (runs once you've done: python -m scrapers.prince_charles --save)
"""
from datetime import datetime
from pathlib import Path

import pytest

from scrapers.prince_charles import LONDON, parse

SAMPLE = """
<nav><a href="/film/31617567/rocky-horror/">Rocky Horror Sing Along</a></nav>
<h3>Schedule: Sunday 13 Dec 2026 to Sunday 20 Dec 2026</h3>
<h4>Today</h4>
<div><a href="/film/13427144/the-muppet-christmas-carol/">The Muppet Christmas Carol</a> (U)
  <span>Sing Along</span><span>Sold out</span> <span>11:30 am</span></div>
<div><a href="/film/8654706/love-actually/">Love Actually</a> (15)
  <span>35mm</span><a href="/prince-charles-cinema/booknow/31628090/">Book 8:05 pm</a></div>
<h4>Monday 14 Dec 2026</h4>
<div><a href="/film/19529988/in-the-mood-for-love/">In The Mood For Love</a> (PG)
  <span>4KSUB</span><a href="/prince-charles-cinema/booknow/31629046/">Book 11:25 am</a></div>
<div><a href="/film/114222/die-hard/">Die Hard [is a Christmas Movie]</a> (15)
  <span>Sold out 8:20 pm</span></div>
<a href="/film/1/x/"><img src="p.jpg"></a>
"""


def test_sample():
    s = parse(SAMPLE)
    assert len(s) == 4
    muppets, love, mood, diehard = s

    assert muppets.sold_out and muppets.booking_url is None
    assert muppets.starts_at == datetime(2026, 12, 13, 11, 30, tzinfo=LONDON)
    assert "Sing Along" in muppets.notes and muppets.certificate == "U"

    assert not love.sold_out and love.booking_url.endswith("/booknow/31628090/")
    assert love.starts_at.hour == 20 and love.formats == ["35mm"]

    assert mood.starts_at == datetime(2026, 12, 14, 11, 25, tzinfo=LONDON)
    assert mood.formats == ["4K"] and "Subtitled" in mood.notes

    assert diehard.sold_out and diehard.starts_at.hour == 20


REAL = Path(__file__).parent / "fixtures/pcc_next_7_days.html"


@pytest.mark.skipif(not REAL.exists(), reason="save a real fixture first")
def test_real_page():
    s = parse(REAL.read_text(encoding="utf-8"))
    assert len(s) > 10
    assert all(x.starts_at.tzinfo for x in s)

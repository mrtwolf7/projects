"""Run every scraper listed in data/cinemas.json -> data/screenings.json."""
import importlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent


def main():
    cinemas = json.loads((ROOT / "data/cinemas.json").read_text())
    screenings, status = [], {}
    for c in cinemas:
        if not c.get("scraper"):
            continue
        try:
            mod = importlib.import_module(f"scrapers.{c['scraper']}")
            found = mod.scrape()
            screenings += [s.to_dict() for s in found]
            status[c["id"]] = {"ok": True, "count": len(found)}
        except Exception as e:            # one broken cinema shouldn't kill the build
            status[c["id"]] = {"ok": False, "error": str(e)}
    out = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "screenings": sorted(screenings, key=lambda s: s["starts_at"]),
    }
    (ROOT / "data/screenings.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(status)


if __name__ == "__main__":
    main()

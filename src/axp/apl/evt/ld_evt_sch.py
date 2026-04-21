from pathlib import Path
import json


def ld_evt_sch(base: Path | None = None) -> dict:
    root = base or Path(__file__).resolve().parents[4]
    fp = root / "gov" / "evt.schema.json"

    with fp.open("r", encoding="utf-8") as f:
        return json.load(f)

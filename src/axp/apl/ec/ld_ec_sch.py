from pathlib import Path
import json


def ld_ec_sch(base: Path | None = None) -> dict:
    root = base or Path(__file__).resolve().parents[4]
    fp = root / "gov" / "ec.schema.json"

    with fp.open("r", encoding="utf-8") as f:
        return json.load(f)

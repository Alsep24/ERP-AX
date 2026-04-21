from pathlib import Path
import json

from jsonschema import ValidationError, validate

from axp.apl.mm.ld_mm import ld_mm


def ld_mm_sch(base: Path | None = None) -> dict:
    root = base or Path(__file__).resolve().parents[4]
    fp = root / "gov" / "mm.schema.json"

    with fp.open("r", encoding="utf-8") as f:
        return json.load(f)


def val_mm(base: Path | None = None) -> list[dict]:
    sch = ld_mm_sch(base)
    items = ld_mm(base)
    out: list[dict] = []

    for item in items:
        name = item.get("_fp", "na")
        body = {k: v for k, v in item.items() if k != "_fp"}

        try:
            validate(instance=body, schema=sch)
            out.append({"fp": name, "ok": True, "msg": "ok"})
        except ValidationError as e:
            out.append({"fp": name, "ok": False, "msg": e.message})

    return out

from pathlib import Path
import yaml


def ld_mm(base: Path | None = None) -> list[dict]:
    root = base or Path(__file__).resolve().parents[4]
    gov = root / "gov"

    items: list[dict] = []

    for fp in sorted(gov.glob("mm_*.yml")):
        with fp.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
            data["_fp"] = fp.name
            items.append(data)

    return items

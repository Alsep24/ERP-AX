from pathlib import Path
import yaml


def ld_dmx(base: Path | None = None) -> dict:
    root = base or Path(__file__).resolve().parents[4]
    fp = root / "gov" / "dmx.yml"

    with fp.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}

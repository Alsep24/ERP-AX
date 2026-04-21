from pathlib import Path
import yaml


def ld_pot(base: Path | None = None) -> dict:
    root = base or Path(__file__).resolve().parents[3]
    fp = root / "gov" / "pot.yml"
    with fp.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}

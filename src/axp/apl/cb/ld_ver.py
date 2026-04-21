from pathlib import Path

from axp.apl.cb.hash_fp import hash_fp


def ld_ver(base: Path | None = None) -> dict:
    root = base or Path(__file__).resolve().parents[4]
    gov = root / "gov"

    files = {
        "pot": gov / "pot.yml",
        "dmap": gov / "dmap.yml",
        "rsk": gov / "rsk.yml",
        "mm": gov / "mm.schema.json",
        "evt": gov / "evt.schema.json",
    }

    return {k: hash_fp(v) for k, v in files.items()}

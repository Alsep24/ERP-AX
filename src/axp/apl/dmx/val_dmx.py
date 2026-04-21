from pathlib import Path

from axp.apl.dmx.ld_dmx import ld_dmx


def val_dmx(base: Path | None = None) -> list[dict]:
    root = base or Path(__file__).resolve().parents[4]
    data = ld_dmx(base)
    mods = data.get("mods", {})
    out: list[dict] = []

    for mod, meta in mods.items():
        dom = meta.get("dom")
        svc = meta.get("svc")
        api = meta.get("api")

        ok = True
        msg = "ok"

        if not dom or not (root / dom).exists():
            ok = False
            msg = "dom_nf"
        elif not svc or not (root / svc).exists():
            ok = False
            msg = "svc_nf"
        elif not api or not str(api).startswith("/"):
            ok = False
            msg = "api_inv"

        out.append({
            "mod": mod,
            "ok": ok,
            "msg": msg,
        })

    return out

from axp.apl.agcp.cls_rsk import cls_rsk
from axp.apl.agcp.val_pol import val_pol
from axp.apl.cb.gen_cb import gen_cb
from axp.apl.ec.gen_ec import gen_ec
from axp.apl.ec.val_ec import val_ec
from axp.apl.obs.tap_obs import tap_obs


def run_io(chg: dict) -> dict:
    task_id = chg.get("task_id", "na")
    src_mod = chg.get("src_mod")
    dst_mod = chg.get("dst_mod", src_mod)
    via = chg.get("via")
    has_db = chg.get("has_db", False)
    has_sec = chg.get("has_sec", False)

    mods = [m for m in [src_mod, dst_mod] if m]
    mods = list(dict.fromkeys(mods))

    rsk = cls_rsk(
        mods=mods,
        has_db=has_db,
        has_evt=(via == "evt"),
        has_sec=has_sec,
    )

    pol_ok, pol_code = val_pol(chg)

    cb = gen_cb(task_id, mods)
    ec = gen_ec(task_id, pol_ok, rsk, cb, pol_code)
    ec_ok, ec_code = val_ec(ec)

    out = {
        "task_id": task_id,
        "mods": mods,
        "rsk": rsk,
        "pol_ok": pol_ok,
        "pol_code": pol_code,
        "cb": cb,
        "ec": ec,
        "ec_ok": ec_ok,
        "ec_code": ec_code,
    }

    return tap_obs(out)

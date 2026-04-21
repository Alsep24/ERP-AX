from axp.apl.obs.mk_obs import mk_obs
from axp.inf.mem.obs_mem import add_obs


def tap_obs(out: dict) -> dict:
    task_id = out.get("task_id", "na")
    mods = out.get("mods", [])
    mod = mods[0] if mods else "na"
    st = "pass" if out.get("ec_ok") is True else "fail"

    obs = mk_obs(task_id, mod, st)
    add_obs(obs)

    return {
        **out,
        "obs": obs,
    }

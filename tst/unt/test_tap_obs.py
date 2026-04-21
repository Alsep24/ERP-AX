from axp.apl.obs.tap_obs import tap_obs
from axp.inf.mem.obs_mem import clr_obs, lst_obs


def test_tap_obs_pass():
    clr_obs()
    out = tap_obs({
        "task_id": "t-701",
        "mods": ["sal"],
        "ec_ok": True,
    })
    assert out["obs"]["st"] == "pass"
    assert len(lst_obs()) == 1


def test_tap_obs_fail():
    clr_obs()
    out = tap_obs({
        "task_id": "t-702",
        "mods": ["fis"],
        "ec_ok": False,
    })
    assert out["obs"]["st"] == "fail"
    assert lst_obs()[0]["mod"] == "fis"

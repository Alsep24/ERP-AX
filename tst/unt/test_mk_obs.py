from axp.apl.obs.mk_obs import mk_obs


def test_mk_obs_ok():
    data = mk_obs("t-501", "sal", "pass")
    assert data["task_id"] == "t-501"
    assert data["mod"] == "sal"
    assert data["st"] == "pass"


def test_mk_obs_has_ts():
    data = mk_obs("t-502", "inv", "fail")
    assert "ts" in data

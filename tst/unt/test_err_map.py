from axp.apl.err.err_map import err_map


def test_err_map_ok():
    data = err_map("ok")
    assert data["typ"] == "ok"


def test_err_map_amt():
    data = err_map("amt_gt_0")
    assert data["typ"] == "val"


def test_err_map_unk():
    data = err_map("nope")
    assert data["typ"] == "unk"

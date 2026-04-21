from axp.apl.agcp.cmp_ec import cmp_ec


def test_cmp_ec_pass():
    data = cmp_ec("t-001", True, "grn", "ok")
    assert data["st"] == "pass"
    assert data["rsk"] == "grn"


def test_cmp_ec_fail():
    data = cmp_ec("t-002", False, "red", "err")
    assert data["st"] == "fail"
    assert data["rsk"] == "red"

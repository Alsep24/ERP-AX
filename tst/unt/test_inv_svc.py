from axp.apl.svc.inv_svc import crt_inv


def test_crt_inv_ok():
    out = crt_inv("m-101", "sku-1", 2, "in")
    assert out["ok"] is True
    assert out["code"] == "ok"
    assert out["io"]["ec_ok"] is True


def test_crt_inv_fail():
    out = crt_inv("m-101", "sku-1", 2, "bad")
    assert out["ok"] is False
    assert out["code"] == "typ_inv"

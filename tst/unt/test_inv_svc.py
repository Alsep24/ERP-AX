from axp.apl.svc.inv_svc import crt_inv
from axp.inf.mem.inv_mem import clr_inv, lst_inv


def test_crt_inv_ok():
    clr_inv()
    out = crt_inv("m-101", "sku-1", 2, "in")
    assert out["ok"] is True
    assert out["code"] == "ok"
    assert out["io"]["ec_ok"] is True
    assert len(lst_inv()) == 1


def test_crt_inv_fail():
    clr_inv()
    out = crt_inv("m-101", "sku-1", 2, "bad")
    assert out["ok"] is False
    assert out["code"] == "typ_inv"
    assert lst_inv() == []

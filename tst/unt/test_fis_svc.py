from axp.apl.svc.fis_svc import crt_fis
from axp.inf.mem.fis_mem import clr_fis, lst_fis


def test_crt_fis_ok():
    clr_fis()
    out = crt_fis("t-101", 100, 0.19)
    assert out["ok"] is True
    assert out["code"] == "ok"
    assert out["tax_amt"] == 19.0
    assert out["io"]["ec_ok"] is True
    assert len(lst_fis()) == 1


def test_crt_fis_fail():
    clr_fis()
    out = crt_fis("t-101", 100, 1.5)
    assert out["ok"] is False
    assert out["code"] == "rate_rng"
    assert lst_fis() == []

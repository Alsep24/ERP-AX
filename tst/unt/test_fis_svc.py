from axp.apl.svc.fis_svc import crt_fis


def test_crt_fis_ok():
    out = crt_fis("t-101", 100, 0.19)
    assert out["ok"] is True
    assert out["code"] == "ok"
    assert out["tax_amt"] == 19.0
    assert out["io"]["ec_ok"] is True


def test_crt_fis_fail():
    out = crt_fis("t-101", 100, 1.5)
    assert out["ok"] is False
    assert out["code"] == "rate_rng"

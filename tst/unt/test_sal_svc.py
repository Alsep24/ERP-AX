from axp.apl.svc.sal_svc import crt_sal


def test_crt_sal_ok():
    out = crt_sal("s-101", "COP", 1000)
    assert out["ok"] is True
    assert out["code"] == "ok"
    assert out["io"]["ec_ok"] is True


def test_crt_sal_fail():
    out = crt_sal("s-101", "COP", 0)
    assert out["ok"] is False
    assert out["code"] == "amt_gt_0"

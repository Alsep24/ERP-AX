from axp.apl.svc.sal_svc import crt_sal
from axp.inf.mem.sal_mem import clr_sal, lst_sal


def test_crt_sal_ok():
    clr_sal()
    out = crt_sal("s-101", "COP", 1000)
    assert out["ok"] is True
    assert out["code"] == "ok"
    assert out["io"]["ec_ok"] is True
    assert len(lst_sal()) == 1


def test_crt_sal_fail():
    clr_sal()
    out = crt_sal("s-101", "COP", 0)
    assert out["ok"] is False
    assert out["code"] == "amt_gt_0"
    assert lst_sal() == []

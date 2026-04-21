from axp.apl.ec.chk_ec import chk_ec


def test_chk_ec_ok():
    ec = {
        "task_id": "t-201",
        "ts": "2026-04-21T00:00:00Z",
        "st": "pass",
        "rsk": "grn",
        "msg": "ok",
        "cb_ver": {"pot": "x"},
    }
    ok, miss = chk_ec(ec)
    assert ok is True
    assert miss == []


def test_chk_ec_fail():
    ec = {
        "task_id": "t-201",
        "st": "pass",
    }
    ok, miss = chk_ec(ec)
    assert ok is False
    assert "ts" in miss

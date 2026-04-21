from axp.apl.cb.gen_cb import gen_cb
from axp.apl.ec.gen_ec import gen_ec
from axp.apl.ec.val_ec import val_ec


def test_val_ec_ok():
    cb = gen_cb("t-201", ["sal"])
    ec = gen_ec("t-201", True, "grn", cb, "ok")
    ok, code = val_ec(ec)
    assert ok is True
    assert code == "ok"


def test_val_ec_fail():
    ok, code = val_ec({"task_id": "t-201"})
    assert ok is False
    assert code.startswith("miss:")

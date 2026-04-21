from axp.apl.cb.gen_cb import gen_cb
from axp.apl.ec.gen_ec import gen_ec


def test_gen_ec():
    cb = gen_cb("t-201", ["sal"])
    ec = gen_ec("t-201", True, "grn", cb, "ok")
    assert ec["task_id"] == "t-201"
    assert ec["st"] == "pass"
    assert "pot" in ec["cb_ver"]

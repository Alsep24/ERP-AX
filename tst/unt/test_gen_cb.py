from axp.apl.agcp.gen_cb import gen_cb


def test_gen_cb():
    data = gen_cb("t-001", ["sal"])
    assert data["hdr"]["task_id"] == "t-001"
    assert data["ctx"]["mods"] == ["sal"]

from axp.apl.cb.gen_cb import gen_cb


def test_gen_cb_sync():
    data = gen_cb("t-101", ["sal"])
    assert data["hdr"]["task_id"] == "t-101"
    assert data["ctx"]["mods"] == ["sal"]
    assert set(data["ver"].keys()) == {"pot", "dmap", "rsk", "mm", "evt"}

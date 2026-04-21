from axp.inf.mem.inv_mem import add_inv, lst_inv, clr_inv


def test_inv_mem_add():
    clr_inv()
    add_inv({"mv_id": "m-401"})
    data = lst_inv()
    assert len(data) == 1
    assert data[0]["mv_id"] == "m-401"


def test_inv_mem_clr():
    clr_inv()
    assert lst_inv() == []

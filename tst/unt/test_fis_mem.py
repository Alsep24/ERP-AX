from axp.inf.mem.fis_mem import add_fis, lst_fis, clr_fis


def test_fis_mem_add():
    clr_fis()
    add_fis({"tax_id": "t-401"})
    data = lst_fis()
    assert len(data) == 1
    assert data[0]["tax_id"] == "t-401"


def test_fis_mem_clr():
    clr_fis()
    assert lst_fis() == []

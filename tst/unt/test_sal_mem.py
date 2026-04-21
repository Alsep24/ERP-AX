from axp.inf.mem.sal_mem import add_sal, lst_sal, clr_sal


def test_sal_mem_add():
    clr_sal()
    add_sal({"doc_id": "s-401"})
    data = lst_sal()
    assert len(data) == 1
    assert data[0]["doc_id"] == "s-401"


def test_sal_mem_clr():
    clr_sal()
    assert lst_sal() == []

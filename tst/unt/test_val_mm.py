from axp.apl.mm.val_mm import val_mm


def test_val_mm_all_ok():
    data = val_mm()
    assert data
    assert all(item["ok"] is True for item in data)

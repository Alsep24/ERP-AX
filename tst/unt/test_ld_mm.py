from axp.apl.mm.ld_mm import ld_mm


def test_ld_mm_not_empty():
    data = ld_mm()
    assert isinstance(data, list)
    assert data


def test_ld_mm_has_sal():
    data = ld_mm()
    mods = {item.get("mod") for item in data}
    assert "sal" in mods

from axp.apl.dmx.val_dmx import val_dmx


def test_val_dmx_all_ok():
    data = val_dmx()
    assert data
    assert all(item["ok"] is True for item in data)


def test_val_dmx_has_sal():
    data = val_dmx()
    mods = {item["mod"] for item in data}
    assert "sal" in mods


def test_val_dmx_has_inv():
    data = val_dmx()
    mods = {item["mod"] for item in data}
    assert "inv" in mods


def test_val_dmx_has_fis():
    data = val_dmx()
    mods = {item["mod"] for item in data}
    assert "fis" in mods

from axp.apl.dmx.ld_dmx import ld_dmx


def test_ld_dmx_not_empty():
    data = ld_dmx()
    assert isinstance(data, dict)
    assert data


def test_ld_dmx_has_sal():
    data = ld_dmx()
    assert "sal" in data["mods"]

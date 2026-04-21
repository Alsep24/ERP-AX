from axp.apl.ld_dmap import ld_dmap


def test_ld_dmap():
    data = ld_dmap()
    assert isinstance(data, dict)
    assert data

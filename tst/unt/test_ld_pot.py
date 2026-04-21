from axp.apl.ld_pot import ld_pot


def test_ld_pot():
    data = ld_pot()
    assert isinstance(data, dict)
    assert data

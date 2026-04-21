from axp.apl.ld_rsk import ld_rsk


def test_ld_rsk():
    data = ld_rsk()
    assert isinstance(data, dict)
    assert data

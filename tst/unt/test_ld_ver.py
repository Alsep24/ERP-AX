from axp.apl.cb.ld_ver import ld_ver


def test_ld_ver_keys():
    data = ld_ver()
    assert set(data.keys()) == {"pot", "dmap", "rsk", "mm", "evt"}


def test_ld_ver_vals():
    data = ld_ver()
    assert all(isinstance(v, str) and len(v) == 12 for v in data.values())

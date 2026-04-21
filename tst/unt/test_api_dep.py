from axp.api.dep import get_dep


def test_get_dep():
    dep = get_dep()
    assert dep.svc == "axp"
    assert dep.ver == "v1"
    assert dep.mode == "dev"
    assert dep.dbg is False

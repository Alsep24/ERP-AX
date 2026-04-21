from axp.apl.evt.ld_evt_sch import ld_evt_sch


def test_ld_evt_sch():
    data = ld_evt_sch()
    assert isinstance(data, dict)
    assert data

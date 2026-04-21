from axp.apl.ec.ld_ec_sch import ld_ec_sch


def test_ld_ec_sch():
    data = ld_ec_sch()
    assert isinstance(data, dict)
    assert data

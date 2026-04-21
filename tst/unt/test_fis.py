from axp.dom.fis import FisTax, chk_fis, calc_tax


def test_chk_fis_ok():
    tax = FisTax(tax_id="t-001", base=100, rate=0.19)
    ok, code = chk_fis(tax)
    assert ok is True
    assert code == "ok"


def test_calc_tax():
    tax = FisTax(tax_id="t-001", base=100, rate=0.19)
    assert calc_tax(tax) == 19.0


def test_chk_fis_fail_rate():
    tax = FisTax(tax_id="t-001", base=100, rate=1.5)
    ok, code = chk_fis(tax)
    assert ok is False
    assert code == "rate_rng"

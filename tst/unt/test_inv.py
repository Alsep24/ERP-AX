from axp.dom.inv import InvMv, chk_inv


def test_chk_inv_ok():
    mv = InvMv(mv_id="m-001", sku="sku-1", qty=2, typ="in")
    ok, code = chk_inv(mv)
    assert ok is True
    assert code == "ok"


def test_chk_inv_fail_typ():
    mv = InvMv(mv_id="m-001", sku="sku-1", qty=2, typ="bad")
    ok, code = chk_inv(mv)
    assert ok is False
    assert code == "typ_inv"

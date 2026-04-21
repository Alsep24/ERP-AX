from axp.apl.dto.inv_dto import mk_inv_in, mk_inv_out


def test_mk_inv_in():
    dto = mk_inv_in("m-301", "sku-1", 2, "in")
    assert dto.mv_id == "m-301"
    assert dto.typ == "in"


def test_mk_inv_out():
    dto = mk_inv_out({
        "ok": True,
        "code": "ok",
        "mv": {"mv_id": "m-301"},
        "io": {"ec_ok": True},
    })
    assert dto.ok is True
    assert dto.code == "ok"

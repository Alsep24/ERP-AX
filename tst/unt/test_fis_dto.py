from axp.apl.dto.fis_dto import mk_fis_in, mk_fis_out


def test_mk_fis_in():
    dto = mk_fis_in("t-301", 100, 0.19)
    assert dto.tax_id == "t-301"
    assert dto.rate == 0.19


def test_mk_fis_out():
    dto = mk_fis_out({
        "ok": True,
        "code": "ok",
        "tax": {"tax_id": "t-301"},
        "tax_amt": 19.0,
        "io": {"ec_ok": True},
    })
    assert dto.ok is True
    assert dto.tax_amt == 19.0

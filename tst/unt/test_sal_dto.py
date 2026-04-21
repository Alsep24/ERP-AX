from axp.apl.dto.sal_dto import mk_sal_in, mk_sal_out


def test_mk_sal_in():
    dto = mk_sal_in("s-301", "COP", 1000)
    assert dto.doc_id == "s-301"
    assert dto.cur == "COP"


def test_mk_sal_out():
    dto = mk_sal_out({
        "ok": True,
        "code": "ok",
        "doc": {"doc_id": "s-301"},
        "io": {"ec_ok": True},
    })
    assert dto.ok is True
    assert dto.code == "ok"

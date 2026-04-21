from axp.dom.sal import SalDoc, chk_sal


def test_chk_sal_ok():
    doc = SalDoc(doc_id="s-001", cur="COP", amt=1000)
    ok, code = chk_sal(doc)
    assert ok is True
    assert code == "ok"


def test_chk_sal_fail_amt():
    doc = SalDoc(doc_id="s-001", cur="COP", amt=0)
    ok, code = chk_sal(doc)
    assert ok is False
    assert code == "amt_gt_0"

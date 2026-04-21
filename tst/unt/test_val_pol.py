from axp.apl.agcp.val_pol import val_pol


def test_val_pol_same_mod():
    ok, code = val_pol({"src_mod": "sal", "dst_mod": "sal"})
    assert ok is True
    assert code == "ok"


def test_val_pol_xmod_blk():
    ok, code = val_pol({"src_mod": "sal", "dst_mod": "inv"})
    assert ok is False
    assert code == "xmod_blk"


def test_val_pol_evt_ok():
    ok, code = val_pol({"src_mod": "sal", "dst_mod": "inv", "via": "evt"})
    assert ok is True
    assert code == "ok"

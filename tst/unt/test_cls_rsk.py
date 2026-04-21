from axp.apl.agcp.cls_rsk import cls_rsk


def test_cls_rsk_grn():
    assert cls_rsk(mods=["sal"]) == "grn"


def test_cls_rsk_ylw():
    assert cls_rsk(mods=["sal", "inv"]) == "ylw"


def test_cls_rsk_red():
    assert cls_rsk(mods=["fis"]) == "red"

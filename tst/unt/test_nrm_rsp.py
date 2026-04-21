from axp.apl.err.nrm_rsp import nrm_rsp


def test_nrm_rsp_ok():
    out = nrm_rsp({"ok": True, "code": "ok"})
    assert out["err"]["code"] == "ok"
    assert out["err"]["typ"] == "ok"


def test_nrm_rsp_val():
    out = nrm_rsp({"ok": False, "code": "amt_gt_0"})
    assert out["err"]["code"] == "amt_gt_0"
    assert out["err"]["typ"] == "val"


def test_nrm_rsp_unk():
    out = nrm_rsp({"ok": False})
    assert out["err"]["code"] == "unk"
    assert out["err"]["typ"] == "unk"

from axp.apl.pol.run_io import run_io


def test_run_io_grn_same_mod():
    out = run_io({
        "task_id": "t-301",
        "src_mod": "sal",
        "dst_mod": "sal",
    })
    assert out["rsk"] == "grn"
    assert out["pol_ok"] is True
    assert out["ec_ok"] is True
    assert out["ec"]["st"] == "pass"


def test_run_io_ylw_evt():
    out = run_io({
        "task_id": "t-302",
        "src_mod": "sal",
        "dst_mod": "inv",
        "via": "evt",
    })
    assert out["rsk"] == "ylw"
    assert out["pol_ok"] is True
    assert out["ec_ok"] is True


def test_run_io_xmod_blk():
    out = run_io({
        "task_id": "t-303",
        "src_mod": "sal",
        "dst_mod": "inv",
    })
    assert out["pol_ok"] is False
    assert out["pol_code"] == "xmod_blk"
    assert out["ec"]["st"] == "fail"


def test_run_io_prod_blk():
    out = run_io({
        "task_id": "t-304",
        "src_mod": "sal",
        "dst_mod": "sal",
        "prod": True,
    })
    assert out["pol_ok"] is False
    assert out["pol_code"] == "prod_blk"
    assert out["ec"]["st"] == "fail"

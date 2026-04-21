from axp.cli import mk_parser, run_cli


def test_cli_same_mod():
    ns = mk_parser().parse_args(["--src-mod", "sal"])
    out = run_cli(ns)
    assert out["rsk"] == "grn"
    assert out["pol_ok"] is True
    assert out["ec_ok"] is True


def test_cli_evt():
    ns = mk_parser().parse_args([
        "--src-mod", "sal",
        "--dst-mod", "inv",
        "--via", "evt",
    ])
    out = run_cli(ns)
    assert out["rsk"] == "ylw"
    assert out["pol_ok"] is True


def test_cli_prod_blk():
    ns = mk_parser().parse_args([
        "--src-mod", "sal",
        "--prod",
    ])
    out = run_cli(ns)
    assert out["pol_ok"] is False
    assert out["pol_code"] == "prod_blk"

from fastapi.testclient import TestClient

from axp.api.app import app


cli = TestClient(app)


def test_itg_health():
    rsp = cli.get("/health")
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is True
    assert data["svc"] == "axp"


def test_itg_sal_e2e():
    rsp = cli.post("/sal", json={
        "doc_id": "s-itg-001",
        "cur": "COP",
        "amt": 1500,
    })
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is True
    assert data["io"]["pol_ok"] is True
    assert data["io"]["ec_ok"] is True
    assert data["io"]["rsk"] == "grn"


def test_itg_inv_e2e():
    rsp = cli.post("/inv", json={
        "mv_id": "m-itg-001",
        "sku": "sku-itg-1",
        "qty": 3,
        "typ": "in",
    })
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is True
    assert data["io"]["pol_ok"] is True
    assert data["io"]["ec_ok"] is True
    assert data["io"]["rsk"] == "grn"


def test_itg_fis_e2e():
    rsp = cli.post("/fis", json={
        "tax_id": "t-itg-001",
        "base": 200,
        "rate": 0.19,
    })
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is True
    assert data["tax_amt"] == 38.0
    assert data["io"]["pol_ok"] is True
    assert data["io"]["ec_ok"] is True


def test_itg_sal_fail():
    rsp = cli.post("/sal", json={
        "doc_id": "s-itg-002",
        "cur": "COP",
        "amt": 0,
    })
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is False
    assert data["code"] == "amt_gt_0"

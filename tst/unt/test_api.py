from fastapi.testclient import TestClient

from axp.api.app import app


cli = TestClient(app)


def test_api_health():
    rsp = cli.get("/health")
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is True


def test_api_sal_ok():
    rsp = cli.post("/sal", json={
        "doc_id": "s-201",
        "cur": "COP",
        "amt": 1000,
    })
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is True
    assert data["io"]["ec_ok"] is True
    assert data["err"]["code"] == "ok"


def test_api_inv_ok():
    rsp = cli.post("/inv", json={
        "mv_id": "m-201",
        "sku": "sku-1",
        "qty": 2,
        "typ": "in",
    })
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is True
    assert data["io"]["ec_ok"] is True
    assert data["err"]["code"] == "ok"


def test_api_fis_ok():
    rsp = cli.post("/fis", json={
        "tax_id": "t-201",
        "base": 100,
        "rate": 0.19,
    })
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is True
    assert data["tax_amt"] == 19.0
    assert data["err"]["code"] == "ok"


def test_api_sal_fail():
    rsp = cli.post("/sal", json={
        "doc_id": "s-202",
        "cur": "COP",
        "amt": 0,
    })
    assert rsp.status_code == 200
    data = rsp.json()
    assert data["ok"] is False
    assert data["code"] == "amt_gt_0"
    assert data["err"]["typ"] == "val"

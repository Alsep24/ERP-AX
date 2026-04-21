from axp.apl.evt.chk_idp import chk_idp


def test_chk_idp_ok():
    evt = {
        "event_id": "e-001",
        "idempotency_key": "idp-001",
        "aggregate_id": "a-001",
        "aggregate_version": 1,
        "producer_module": "sal",
        "schema_version": "v1",
    }
    ok, miss = chk_idp(evt)
    assert ok is True
    assert miss == []


def test_chk_idp_fail():
    evt = {
        "event_id": "e-001",
        "aggregate_id": "a-001",
    }
    ok, miss = chk_idp(evt)
    assert ok is False
    assert "idempotency_key" in miss

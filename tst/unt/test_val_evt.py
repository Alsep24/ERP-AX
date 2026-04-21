from axp.apl.evt.val_evt import val_evt


def test_val_evt_ok():
    evt = {
        "event_id": "e-001",
        "idempotency_key": "idp-001",
        "aggregate_id": "a-001",
        "aggregate_version": 1,
        "producer_module": "sal",
        "schema_version": "v1",
    }
    ok, code = val_evt(evt)
    assert ok is True
    assert code == "ok"


def test_val_evt_fail():
    evt = {
        "event_id": "e-001",
        "aggregate_id": "a-001",
    }
    ok, code = val_evt(evt)
    assert ok is False
    assert code.startswith("miss:")

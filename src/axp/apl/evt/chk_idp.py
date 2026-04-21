REQ_IDP_KEYS = [
    "event_id",
    "idempotency_key",
    "aggregate_id",
    "aggregate_version",
    "producer_module",
    "schema_version",
]


def chk_idp(evt: dict) -> tuple[bool, list[str]]:
    miss = [k for k in REQ_IDP_KEYS if k not in evt]
    return (len(miss) == 0, miss)

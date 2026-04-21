REQ_EC_KEYS = [
    "task_id",
    "ts",
    "st",
    "rsk",
    "msg",
    "cb_ver",
]


def chk_ec(ec: dict) -> tuple[bool, list[str]]:
    miss = [k for k in REQ_EC_KEYS if k not in ec]
    return (len(miss) == 0, miss)

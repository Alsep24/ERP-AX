from datetime import UTC, datetime


def gen_ec(
    task_id: str,
    ok: bool,
    rsk: str,
    cb: dict,
    msg: str = "",
) -> dict:
    return {
        "task_id": task_id,
        "ts": datetime.now(UTC).isoformat(),
        "st": "pass" if ok else "fail",
        "rsk": rsk,
        "msg": msg,
        "cb_ver": cb.get("ver", {}),
    }

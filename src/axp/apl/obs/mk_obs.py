from datetime import UTC, datetime


def mk_obs(task_id: str, mod: str, st: str) -> dict:
    return {
        "task_id": task_id,
        "mod": mod,
        "st": st,
        "ts": datetime.now(UTC).isoformat(),
    }

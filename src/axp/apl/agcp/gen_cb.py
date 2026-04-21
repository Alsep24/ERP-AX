from datetime import UTC, datetime


def gen_cb(task_id: str, mods: list[str] | None = None) -> dict:
    mods = mods or []

    return {
        "hdr": {
            "task_id": task_id,
            "gen_at": datetime.now(UTC).isoformat(),
            "ttl": "15m",
            "frs": 1.0,
        },
        "git": {
            "repo_sha": "na",
            "base_sha": "na",
        },
        "ver": {
            "pot": "v1",
            "dmap": "v1",
            "rsk": "v1",
        },
        "ctx": {
            "mods": mods,
        },
    }

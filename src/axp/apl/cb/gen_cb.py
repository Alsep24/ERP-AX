from datetime import UTC, datetime

from axp.apl.cb.ld_ver import ld_ver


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
        "ver": ld_ver(),
        "ctx": {
            "mods": mods,
        },
    }

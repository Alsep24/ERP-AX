from dataclasses import dataclass
import os


@dataclass(frozen=True)
class EnvC:
    appn: str
    appv: str
    mode: str
    dbg: bool


def _to_bool(val: str | None, default: bool = False) -> bool:
    if val is None:
        return default
    return val.strip().lower() in {"1", "true", "yes", "on"}


def get_env() -> EnvC:
    return EnvC(
        appn=os.getenv("APP_NAME", "axp"),
        appv=os.getenv("APP_VER", "v1"),
        mode=os.getenv("APP_MODE", "dev"),
        dbg=_to_bool(os.getenv("APP_DBG", "false")),
    )

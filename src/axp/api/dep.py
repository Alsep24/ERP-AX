from dataclasses import dataclass

from axp.cfg.env import get_env


@dataclass(frozen=True)
class DepC:
    svc: str
    ver: str
    mode: str
    dbg: bool


def get_dep() -> DepC:
    env = get_env()
    return DepC(
        svc=env.appn,
        ver=env.appv,
        mode=env.mode,
        dbg=env.dbg,
    )

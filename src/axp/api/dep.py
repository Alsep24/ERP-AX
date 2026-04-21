from dataclasses import dataclass


@dataclass(frozen=True)
class DepC:
    svc: str
    ver: str


def get_dep() -> DepC:
    return DepC(
        svc="axp",
        ver="v1",
    )

from typing import Any


_OBS_MEM: list[dict[str, Any]] = []


def add_obs(item: dict[str, Any]) -> None:
    _OBS_MEM.append(item)


def lst_obs() -> list[dict[str, Any]]:
    return list(_OBS_MEM)


def clr_obs() -> None:
    _OBS_MEM.clear()

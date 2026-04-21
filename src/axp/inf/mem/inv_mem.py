from typing import Any


_INV_MEM: list[dict[str, Any]] = []


def add_inv(mv: dict[str, Any]) -> None:
    _INV_MEM.append(mv)


def lst_inv() -> list[dict[str, Any]]:
    return list(_INV_MEM)


def clr_inv() -> None:
    _INV_MEM.clear()

from typing import Any


_FIS_MEM: list[dict[str, Any]] = []


def add_fis(tax: dict[str, Any]) -> None:
    _FIS_MEM.append(tax)


def lst_fis() -> list[dict[str, Any]]:
    return list(_FIS_MEM)


def clr_fis() -> None:
    _FIS_MEM.clear()

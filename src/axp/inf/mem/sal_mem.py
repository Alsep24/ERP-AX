from typing import Any


_SAL_MEM: list[dict[str, Any]] = []


def add_sal(doc: dict[str, Any]) -> None:
    _SAL_MEM.append(doc)


def lst_sal() -> list[dict[str, Any]]:
    return list(_SAL_MEM)


def clr_sal() -> None:
    _SAL_MEM.clear()

from typing import Any

from axp.inf.mem.inv_mem import add_inv, lst_inv, clr_inv


class InvRepoMem:
    def add(self, mv: dict[str, Any]) -> None:
        add_inv(mv)

    def lst(self) -> list[dict[str, Any]]:
        return lst_inv()

    def clr(self) -> None:
        clr_inv()

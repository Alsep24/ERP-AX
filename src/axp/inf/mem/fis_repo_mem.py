from typing import Any

from axp.inf.mem.fis_mem import add_fis, lst_fis, clr_fis


class FisRepoMem:
    def add(self, tax: dict[str, Any]) -> None:
        add_fis(tax)

    def lst(self) -> list[dict[str, Any]]:
        return lst_fis()

    def clr(self) -> None:
        clr_fis()

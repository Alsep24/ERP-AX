from typing import Any

from axp.inf.mem.sal_mem import add_sal, lst_sal, clr_sal


class SalRepoMem:
    def add(self, doc: dict[str, Any]) -> None:
        add_sal(doc)

    def lst(self) -> list[dict[str, Any]]:
        return lst_sal()

    def clr(self) -> None:
        clr_sal()

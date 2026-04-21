from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class SalInDto:
    doc_id: str
    cur: str
    amt: float


@dataclass(frozen=True)
class SalOutDto:
    ok: bool
    code: str
    doc: dict[str, Any]
    io: dict[str, Any] | None = None


def mk_sal_in(doc_id: str, cur: str, amt: float) -> SalInDto:
    return SalInDto(doc_id=doc_id, cur=cur, amt=amt)


def mk_sal_out(out: dict) -> SalOutDto:
    return SalOutDto(
        ok=out["ok"],
        code=out["code"],
        doc=out["doc"],
        io=out.get("io"),
    )

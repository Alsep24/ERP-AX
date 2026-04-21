from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class InvInDto:
    mv_id: str
    sku: str
    qty: int
    typ: str


@dataclass(frozen=True)
class InvOutDto:
    ok: bool
    code: str
    mv: dict[str, Any]
    io: dict[str, Any] | None = None


def mk_inv_in(mv_id: str, sku: str, qty: int, typ: str) -> InvInDto:
    return InvInDto(mv_id=mv_id, sku=sku, qty=qty, typ=typ)


def mk_inv_out(out: dict) -> InvOutDto:
    return InvOutDto(
        ok=out["ok"],
        code=out["code"],
        mv=out["mv"],
        io=out.get("io"),
    )

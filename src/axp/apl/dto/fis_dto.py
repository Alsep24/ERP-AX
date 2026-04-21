from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class FisInDto:
    tax_id: str
    base: float
    rate: float


@dataclass(frozen=True)
class FisOutDto:
    ok: bool
    code: str
    tax: dict[str, Any]
    tax_amt: float | None = None
    io: dict[str, Any] | None = None


def mk_fis_in(tax_id: str, base: float, rate: float) -> FisInDto:
    return FisInDto(tax_id=tax_id, base=base, rate=rate)


def mk_fis_out(out: dict) -> FisOutDto:
    return FisOutDto(
        ok=out["ok"],
        code=out["code"],
        tax=out["tax"],
        tax_amt=out.get("tax_amt"),
        io=out.get("io"),
    )

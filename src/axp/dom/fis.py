from dataclasses import dataclass


@dataclass(frozen=True)
class FisTax:
    tax_id: str
    base: float
    rate: float


def chk_fis(tax: FisTax) -> tuple[bool, str]:
    if not tax.tax_id:
        return False, "tax_id_req"

    if tax.base < 0:
        return False, "base_ge_0"

    if tax.rate < 0 or tax.rate > 1:
        return False, "rate_rng"

    return True, "ok"


def calc_tax(tax: FisTax) -> float:
    return round(tax.base * tax.rate, 2)

from dataclasses import dataclass


ALW_TYP = {"in", "out", "adj"}


@dataclass(frozen=True)
class InvMv:
    mv_id: str
    sku: str
    qty: int
    typ: str


def chk_inv(mv: InvMv) -> tuple[bool, str]:
    if not mv.mv_id:
        return False, "mv_id_req"

    if not mv.sku:
        return False, "sku_req"

    if mv.qty <= 0:
        return False, "qty_gt_0"

    if mv.typ not in ALW_TYP:
        return False, "typ_inv"

    return True, "ok"

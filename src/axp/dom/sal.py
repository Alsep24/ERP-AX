from dataclasses import dataclass


@dataclass(frozen=True)
class SalDoc:
    doc_id: str
    cur: str
    amt: float


def chk_sal(doc: SalDoc) -> tuple[bool, str]:
    if not doc.doc_id:
        return False, "doc_id_req"

    if not doc.cur:
        return False, "cur_req"

    if doc.amt <= 0:
        return False, "amt_gt_0"

    return True, "ok"

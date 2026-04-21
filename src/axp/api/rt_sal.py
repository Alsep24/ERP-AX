from dataclasses import asdict

from fastapi import APIRouter
from pydantic import BaseModel

from axp.apl.err.nrm_rsp import nrm_rsp
from axp.apl.dto.sal_dto import mk_sal_in, mk_sal_out
from axp.apl.svc.sal_svc import crt_sal


rt = APIRouter()


class SalIn(BaseModel):
    doc_id: str
    cur: str
    amt: float


@rt.post("/sal")
def sal(req: SalIn) -> dict:
    dto = mk_sal_in(req.doc_id, req.cur, req.amt)
    out = crt_sal(dto.doc_id, dto.cur, dto.amt)
    return nrm_rsp(asdict(mk_sal_out(out)))

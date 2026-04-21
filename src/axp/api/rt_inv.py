from dataclasses import asdict

from fastapi import APIRouter
from pydantic import BaseModel

from axp.apl.err.nrm_rsp import nrm_rsp
from axp.apl.dto.inv_dto import mk_inv_in, mk_inv_out
from axp.apl.svc.inv_svc import crt_inv


rt = APIRouter()


class InvIn(BaseModel):
    mv_id: str
    sku: str
    qty: int
    typ: str


@rt.post("/inv")
def inv(req: InvIn) -> dict:
    dto = mk_inv_in(req.mv_id, req.sku, req.qty, req.typ)
    out = crt_inv(dto.mv_id, dto.sku, dto.qty, dto.typ)
    return nrm_rsp(asdict(mk_inv_out(out)))

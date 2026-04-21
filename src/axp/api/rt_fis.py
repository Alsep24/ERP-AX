from dataclasses import asdict

from fastapi import APIRouter
from pydantic import BaseModel

from axp.apl.err.nrm_rsp import nrm_rsp
from axp.apl.dto.fis_dto import mk_fis_in, mk_fis_out
from axp.apl.svc.fis_svc import crt_fis


rt = APIRouter()


class FisIn(BaseModel):
    tax_id: str
    base: float
    rate: float


@rt.post("/fis")
def fis(req: FisIn) -> dict:
    dto = mk_fis_in(req.tax_id, req.base, req.rate)
    out = crt_fis(dto.tax_id, dto.base, dto.rate)
    return nrm_rsp(asdict(mk_fis_out(out)))

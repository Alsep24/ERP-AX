from dataclasses import asdict

from fastapi import FastAPI
from pydantic import BaseModel

from axp.apl.err.nrm_rsp import nrm_rsp
from axp.apl.dto.sal_dto import mk_sal_in, mk_sal_out
from axp.apl.dto.inv_dto import mk_inv_in, mk_inv_out
from axp.apl.dto.fis_dto import mk_fis_in, mk_fis_out
from axp.apl.svc.sal_svc import crt_sal
from axp.apl.svc.inv_svc import crt_inv
from axp.apl.svc.fis_svc import crt_fis


app = FastAPI(title="axp api min")


class SalIn(BaseModel):
    doc_id: str
    cur: str
    amt: float


class InvIn(BaseModel):
    mv_id: str
    sku: str
    qty: int
    typ: str


class FisIn(BaseModel):
    tax_id: str
    base: float
    rate: float


@app.get("/health")
def health() -> dict:
    return {"ok": True, "svc": "axp"}


@app.post("/sal")
def sal(req: SalIn) -> dict:
    dto = mk_sal_in(req.doc_id, req.cur, req.amt)
    out = crt_sal(dto.doc_id, dto.cur, dto.amt)
    return nrm_rsp(asdict(mk_sal_out(out)))


@app.post("/inv")
def inv(req: InvIn) -> dict:
    dto = mk_inv_in(req.mv_id, req.sku, req.qty, req.typ)
    out = crt_inv(dto.mv_id, dto.sku, dto.qty, dto.typ)
    return nrm_rsp(asdict(mk_inv_out(out)))


@app.post("/fis")
def fis(req: FisIn) -> dict:
    dto = mk_fis_in(req.tax_id, req.base, req.rate)
    out = crt_fis(dto.tax_id, dto.base, dto.rate)
    return nrm_rsp(asdict(mk_fis_out(out)))

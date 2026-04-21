from fastapi import FastAPI
from pydantic import BaseModel

from axp.apl.err.nrm_rsp import nrm_rsp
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
    return nrm_rsp(crt_sal(req.doc_id, req.cur, req.amt))


@app.post("/inv")
def inv(req: InvIn) -> dict:
    return nrm_rsp(crt_inv(req.mv_id, req.sku, req.qty, req.typ))


@app.post("/fis")
def fis(req: FisIn) -> dict:
    return nrm_rsp(crt_fis(req.tax_id, req.base, req.rate))

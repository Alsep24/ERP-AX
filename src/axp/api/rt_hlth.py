from fastapi import APIRouter, Depends

from axp.api.dep import DepC, get_dep


rt = APIRouter()


@rt.get("/health")
def health(dep: DepC = Depends(get_dep)) -> dict:
    return {
        "ok": True,
        "svc": dep.svc,
        "ver": dep.ver,
        "mode": dep.mode,
        "dbg": dep.dbg,
    }

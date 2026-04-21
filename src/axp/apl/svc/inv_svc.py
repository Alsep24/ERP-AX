from dataclasses import asdict

from axp.dom.inv import InvMv, chk_inv
from axp.apl.pol.run_io import run_io
from axp.apl.prs.inv_repo import InvRepo
from axp.inf.mem.inv_repo_mem import InvRepoMem


def crt_inv(mv_id: str, sku: str, qty: int, typ: str, repo: InvRepo | None = None) -> dict:
    repo = repo or InvRepoMem()
    mv = InvMv(mv_id=mv_id, sku=sku, qty=qty, typ=typ)

    ok, code = chk_inv(mv)
    if not ok:
        return {
            "ok": False,
            "code": code,
            "mv": asdict(mv),
        }

    repo.add(asdict(mv))

    io = run_io({
        "task_id": f"inv-{mv_id}",
        "src_mod": "inv",
        "dst_mod": "inv",
    })

    return {
        "ok": True,
        "code": "ok",
        "mv": asdict(mv),
        "io": io,
    }

from dataclasses import asdict

from axp.dom.fis import FisTax, chk_fis, calc_tax
from axp.apl.pol.run_io import run_io
from axp.apl.prs.fis_repo import FisRepo
from axp.inf.mem.fis_repo_mem import FisRepoMem


def crt_fis(tax_id: str, base: float, rate: float, repo: FisRepo | None = None) -> dict:
    repo = repo or FisRepoMem()
    tax = FisTax(tax_id=tax_id, base=base, rate=rate)

    ok, code = chk_fis(tax)
    if not ok:
        return {
            "ok": False,
            "code": code,
            "tax": asdict(tax),
        }

    repo.add(asdict(tax))

    io = run_io({
        "task_id": f"fis-{tax_id}",
        "src_mod": "fis",
        "dst_mod": "fis",
    })

    return {
        "ok": True,
        "code": "ok",
        "tax": asdict(tax),
        "tax_amt": calc_tax(tax),
        "io": io,
    }

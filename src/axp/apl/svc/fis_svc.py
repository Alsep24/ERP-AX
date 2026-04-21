from dataclasses import asdict

from axp.dom.fis import FisTax, chk_fis, calc_tax
from axp.apl.pol.run_io import run_io
from axp.inf.mem.fis_mem import add_fis


def crt_fis(tax_id: str, base: float, rate: float) -> dict:
    tax = FisTax(tax_id=tax_id, base=base, rate=rate)

    ok, code = chk_fis(tax)
    if not ok:
        return {
            "ok": False,
            "code": code,
            "tax": asdict(tax),
        }

    add_fis(asdict(tax))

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

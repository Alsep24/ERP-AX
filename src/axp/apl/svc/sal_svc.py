from dataclasses import asdict

from axp.dom.sal import SalDoc, chk_sal
from axp.apl.pol.run_io import run_io


def crt_sal(doc_id: str, cur: str, amt: float) -> dict:
    doc = SalDoc(doc_id=doc_id, cur=cur, amt=amt)

    ok, code = chk_sal(doc)
    if not ok:
        return {
            "ok": False,
            "code": code,
            "doc": asdict(doc),
        }

    io = run_io({
        "task_id": f"sal-{doc_id}",
        "src_mod": "sal",
        "dst_mod": "sal",
    })

    return {
        "ok": True,
        "code": "ok",
        "doc": asdict(doc),
        "io": io,
    }

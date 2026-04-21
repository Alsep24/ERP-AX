from axp.apl.err.err_map import err_map


def nrm_rsp(out: dict) -> dict:
    code = out.get("code")

    if not code:
        if out.get("ok") is True or out.get("pol_ok") is True:
            code = "ok"
        else:
            code = "unk"

    meta = err_map(code)

    return {
        **out,
        "err": {
            "code": code,
            "typ": meta["typ"],
            "msg": meta["msg"],
        },
    }

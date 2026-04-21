def val_pol(chg: dict) -> tuple[bool, str]:
    src_mod = chg.get("src_mod")
    dst_mod = chg.get("dst_mod", src_mod)
    via = chg.get("via")
    is_prod = chg.get("prod", False)

    if is_prod:
        return False, "prod_blk"

    if src_mod and dst_mod and src_mod != dst_mod and via != "evt":
        return False, "xmod_blk"

    return True, "ok"

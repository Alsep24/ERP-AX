ERR_MAP = {
    "ok": {"typ": "ok", "msg": "ok"},
    "amt_gt_0": {"typ": "val", "msg": "amount must be > 0"},
    "typ_inv": {"typ": "val", "msg": "movement type invalid"},
    "rate_rng": {"typ": "val", "msg": "tax rate out of range"},
    "xmod_blk": {"typ": "pol", "msg": "cross module blocked"},
    "prod_blk": {"typ": "pol", "msg": "prod blocked"},
}


def err_map(code: str) -> dict:
    return ERR_MAP.get(code, {"typ": "unk", "msg": "unknown code"})

CRIT_MODS = {"fis", "acc", "tre", "iam", "agcp"}


def cls_rsk(
    mods: list[str] | None = None,
    has_db: bool = False,
    has_evt: bool = False,
    has_sec: bool = False,
) -> str:
    mods = mods or []

    if has_sec or has_db or any(m in CRIT_MODS for m in mods):
        return "red"

    if has_evt or len(set(mods)) > 1:
        return "ylw"

    return "grn"

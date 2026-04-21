from jsonschema import Draft7Validator

from axp.apl.evt.ld_evt_sch import ld_evt_sch
from axp.apl.evt.chk_idp import chk_idp


def val_evt(evt: dict) -> tuple[bool, str]:
    sch = ld_evt_sch()
    Draft7Validator.check_schema(sch)

    ok, miss = chk_idp(evt)
    if not ok:
        return False, "miss:" + ",".join(miss)

    return True, "ok"

from jsonschema import Draft7Validator

from axp.apl.ec.ld_ec_sch import ld_ec_sch
from axp.apl.ec.chk_ec import chk_ec


def val_ec(ec: dict) -> tuple[bool, str]:
    sch = ld_ec_sch()
    Draft7Validator.check_schema(sch)

    ok, miss = chk_ec(ec)
    if not ok:
        return False, "miss:" + ",".join(miss)

    return True, "ok"

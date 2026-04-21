from pathlib import Path

from axp.apl.cb.hash_fp import hash_fp


def test_hash_fp_len():
    fp = Path("gov/pot.yml")
    hx = hash_fp(fp)
    assert isinstance(hx, str)
    assert len(hx) == 12

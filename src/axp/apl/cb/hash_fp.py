from pathlib import Path
import hashlib


def hash_fp(fp: Path) -> str:
    data = fp.read_bytes()
    return hashlib.sha256(data).hexdigest()[:12]

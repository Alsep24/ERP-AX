import json
from pathlib import Path

def test_cb_schema_exists():
    p = Path('gov/cb.schema.json')
    assert p.exists()

def test_cb_has_required_sections():
    data = json.loads(Path('gov/cb.schema.json').read_text())
    req = set(data['required'])
    assert {'hdr','git','ver_lock','ai','ev','cons'}.issubset(req)

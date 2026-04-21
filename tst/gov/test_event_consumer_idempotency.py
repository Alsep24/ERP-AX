import json
from pathlib import Path

def test_evt_schema_exists():
    p = Path('gov/evt.schema.json')
    assert p.exists()

def test_evt_has_idem_fields():
    data = json.loads(Path('gov/evt.schema.json').read_text())
    req = set(data['required'])
    assert {'event_id','idem_key','agg_id','agg_ver'}.issubset(req)

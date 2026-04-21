from pathlib import Path
import yaml

def test_dmap_exists():
    assert Path('gov/dmap.yml').exists()

def test_agcp_exists_in_dmap():
    data = yaml.safe_load(Path('gov/dmap.yml').read_text())
    codes = {c['code'] for c in data['ctx']}
    assert 'agcp' in codes

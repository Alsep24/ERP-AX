from pathlib import Path
import yaml

def test_rsk_file_exists():
    assert Path('gov/rsk.yml').exists()

def test_rsk_has_g_y_r():
    data = yaml.safe_load(Path('gov/rsk.yml').read_text())
    cls = data['cls']
    assert {'g','y','r'}.issubset(set(cls.keys()))

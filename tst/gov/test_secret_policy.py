from pathlib import Path

def test_sec_ci_exists():
    assert Path('sec/sec_ci.md').exists()

def test_sec_inc_exists():
    assert Path('sec/sec_inc.md').exists()

from axp.cfg.env import get_env


def test_get_env_defaults(monkeypatch):
    monkeypatch.delenv("APP_NAME", raising=False)
    monkeypatch.delenv("APP_VER", raising=False)
    monkeypatch.delenv("APP_MODE", raising=False)
    monkeypatch.delenv("APP_DBG", raising=False)

    env = get_env()
    assert env.appn == "axp"
    assert env.appv == "v1"
    assert env.mode == "dev"
    assert env.dbg is False


def test_get_env_custom(monkeypatch):
    monkeypatch.setenv("APP_NAME", "axp-x")
    monkeypatch.setenv("APP_VER", "v2")
    monkeypatch.setenv("APP_MODE", "test")
    monkeypatch.setenv("APP_DBG", "true")

    env = get_env()
    assert env.appn == "axp-x"
    assert env.appv == "v2"
    assert env.mode == "test"
    assert env.dbg is True

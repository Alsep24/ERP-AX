from axp.inf.mem.obs_mem import add_obs, lst_obs, clr_obs


def test_obs_mem_add():
    clr_obs()
    add_obs({"task_id": "t-601"})
    data = lst_obs()
    assert len(data) == 1
    assert data[0]["task_id"] == "t-601"


def test_obs_mem_clr():
    clr_obs()
    assert lst_obs() == []

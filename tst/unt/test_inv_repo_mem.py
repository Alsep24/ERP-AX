from axp.inf.mem.inv_repo_mem import InvRepoMem


def test_inv_repo_mem_add():
    repo = InvRepoMem()
    repo.clr()
    repo.add({"mv_id": "m-r-001"})
    data = repo.lst()
    assert len(data) == 1
    assert data[0]["mv_id"] == "m-r-001"


def test_inv_repo_mem_clr():
    repo = InvRepoMem()
    repo.clr()
    assert repo.lst() == []

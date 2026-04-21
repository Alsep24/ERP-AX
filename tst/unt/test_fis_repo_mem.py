from axp.inf.mem.fis_repo_mem import FisRepoMem


def test_fis_repo_mem_add():
    repo = FisRepoMem()
    repo.clr()
    repo.add({"tax_id": "t-r-001"})
    data = repo.lst()
    assert len(data) == 1
    assert data[0]["tax_id"] == "t-r-001"


def test_fis_repo_mem_clr():
    repo = FisRepoMem()
    repo.clr()
    assert repo.lst() == []

from axp.inf.mem.sal_repo_mem import SalRepoMem


def test_sal_repo_mem_add():
    repo = SalRepoMem()
    repo.clr()
    repo.add({"doc_id": "s-r-001"})
    data = repo.lst()
    assert len(data) == 1
    assert data[0]["doc_id"] == "s-r-001"


def test_sal_repo_mem_clr():
    repo = SalRepoMem()
    repo.clr()
    assert repo.lst() == []

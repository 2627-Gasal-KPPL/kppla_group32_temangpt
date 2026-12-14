import pytest


@pytest.fixture(autouse=True)
def isolated_cwd(tmp_path, monkeypatch):
    """Isolate working directory so tests never touch the repo's tasplit.json."""
    monkeypatch.chdir(tmp_path)
    return tmp_path

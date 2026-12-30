from mcp_server.scanner import scan_folder

FAKE = 'API_KEY = "fake-key-123456"\n'


def test_finds_secret_in_subfolder(tmp_path):
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "config.py").write_text(FAKE)
    assert scan_folder(tmp_path) == ["app/config.py: Line 1: possible hardcoded secret"]


def test_skips_virtual_environment(tmp_path):
    (tmp_path / ".venv").mkdir()
    (tmp_path / ".venv" / "lib.py").write_text(FAKE)
    assert scan_folder(tmp_path) == ["No secrets found in 0 files checked"]


def test_ignores_other_file_types(tmp_path):
    (tmp_path / "notes.txt").write_text(FAKE)
    assert scan_folder(tmp_path) == ["No secrets found in 0 files checked"]
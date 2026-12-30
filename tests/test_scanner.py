from mcp_server.scanner import scan_file


def test_finds_secret(tmp_path):
    (tmp_path / "config.py").write_text('name = "demo"\nAPI_KEY = "fake-key-123456"\n')
    assert scan_file(tmp_path, "config.py") == ["Line 2: possible hardcoded secret"]


def test_ignores_environment_variable(tmp_path):
    (tmp_path / "config.py").write_text('API_KEY = os.getenv("API_KEY")\n')
    assert scan_file(tmp_path, "config.py") == ["No secrets found by this check"]


def test_blocks_outside_folder(tmp_path):
    assert scan_file(tmp_path, "../other.py")[0].startswith("Blocked")


def test_missing_file(tmp_path):
    assert scan_file(tmp_path, "nope.py") == ["File not found"]

def test_finds_secret_with_colon(tmp_path):
    (tmp_path / "config.py").write_text('config = {"password": "fake-pass-9999"}\n')
    assert scan_file(tmp_path, "config.py") == ["Line 1: possible hardcoded secret"]
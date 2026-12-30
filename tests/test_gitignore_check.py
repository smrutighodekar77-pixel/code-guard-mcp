from mcp_server.gitignore_check import check_gitignore_file


def test_no_gitignore(tmp_path):
    assert check_gitignore_file(tmp_path) == ["No .gitignore file found"]


def test_reports_missing_env(tmp_path):
    (tmp_path / ".gitignore").write_text(".venv/\n__pycache__/\n")
    assert check_gitignore_file(tmp_path) == ["Missing: .env"]


def test_all_present(tmp_path):
    (tmp_path / ".gitignore").write_text(".env\n.venv/\n__pycache__/\n")
    assert check_gitignore_file(tmp_path) == ["All required entries are present"]
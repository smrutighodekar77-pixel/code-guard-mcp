from mcp_server.dependency_check import check_dependency_files


def test_no_files(tmp_path):
    assert check_dependency_files(tmp_path) == ["No dependencies found"]


def test_reports_unpinned_requirement(tmp_path):
    (tmp_path / "requirements.txt").write_text("requests\nflask==3.0.0  # web\n")
    assert check_dependency_files(tmp_path) == ["requirements.txt: requests is not pinned"]


def test_reads_pyproject(tmp_path):
    (tmp_path / "pyproject.toml").write_text('[project]\ndependencies = ["mcp>=2,<3"]\n')
    assert check_dependency_files(tmp_path) == ["pyproject.toml: mcp>=2,<3 is not pinned"]


def test_all_pinned(tmp_path):
    (tmp_path / "requirements.txt").write_text("flask==3.0.0\n")
    assert check_dependency_files(tmp_path) == ["All dependencies are pinned"]
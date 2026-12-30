"""Check for dependencies that are not pinned to an exact version."""
import tomllib
from pathlib import Path


def is_pinned(requirement: str) -> bool:
    spec = requirement.split(";")[0]  # ignore conditions such as python_version
    return "==" in spec and "*" not in spec


def check_dependency_files(root: Path) -> list[str]:
    """Read requirements.txt and pyproject.toml and report unpinned packages."""
    found = []  # (file name, requirement)

    requirements = root / "requirements.txt"
    if requirements.is_file():
        for line in requirements.read_text(encoding="utf-8-sig").splitlines():
            line = line.split("#")[0].strip()
            if line and not line.startswith("-"):
                found.append((requirements.name, line))

    pyproject = root / "pyproject.toml"
    if pyproject.is_file():
        data = tomllib.loads(pyproject.read_text(encoding="utf-8-sig"))
        for item in data.get("project", {}).get("dependencies", []):
            found.append((pyproject.name, item))

    if not found:
        return ["No dependencies found"]

    warnings = [f"{name}: {req} is not pinned" for name, req in found if not is_pinned(req)]
    return warnings or ["All dependencies are pinned"]
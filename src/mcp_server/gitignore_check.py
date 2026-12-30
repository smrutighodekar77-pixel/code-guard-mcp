"""Check that sensitive files are listed in .gitignore."""
from pathlib import Path

REQUIRED = [".env", ".venv", "__pycache__"]


def check_gitignore_file(root: Path) -> list[str]:
    """Return a warning for each required entry that is missing."""
    path = root / ".gitignore"
    if not path.is_file():
        return ["No .gitignore file found"]

    text = path.read_text(encoding="utf-8-sig", errors="ignore")
    entries = {line.strip().strip("/") for line in text.splitlines()}

    missing = [f"Missing: {name}" for name in REQUIRED if name not in entries]
    return missing or ["All required entries are present"]
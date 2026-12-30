"""Secret detection logic. No MCP code here, so it is easy to test."""
import os
import re
from pathlib import Path

from mcp_server.entropy import has_random_string

PATTERN = re.compile(
    r"""(api_?key|secret|password|pwd|token)\w*['"]?\s*[=:]\s*['"]([^'"]{8,})['"]""",
    re.IGNORECASE,
)


SKIP_FOLDERS = {".git", ".venv", "venv", "node_modules", "__pycache__"}
FILE_TYPES = {".py", ".js", ".ts", ".json", ".yaml", ".yml", ".toml"}
MAX_BYTES = 1_000_000


def is_harmless(value: str) -> bool:
    """Return True for values that are clearly not real secrets."""
    value = value.lower()
    if value.startswith("your-") or value in {"password", "changeme"}:
        return True  # placeholder or field name
    return value.startswith(("http://", "https://")) and "@" not in value


def scan_file(root: Path, file_path: str) -> list[str]:
    """Return warnings for one file inside the project folder."""
    root = root.resolve()
    path = (root / file_path).resolve()

    if not path.is_relative_to(root):
        return ["Blocked: file is outside the project folder"]
    if not path.is_file():
        return ["File not found"]

    findings = []
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    for number, line in enumerate(lines, start=1):
        named = any(not is_harmless(m.group(2)) for m in PATTERN.finditer(line))
        if named:
            # Report the line number only, never the secret itself
            findings.append(f"Line {number}: possible hardcoded secret")
        elif has_random_string(line):
            findings.append(f"Line {number}: random-looking string (low confidence)")

    return findings or ["No secrets found by this check"]

def scan_folder(root: Path) -> list[str]:
    """Scan every supported file in the project folder."""
    root = root.resolve()
    findings = []
    checked = 0

    for folder, subfolders, files in os.walk(root):
        # Changing the list in place stops os.walk from entering these folders
        subfolders[:] = sorted(d for d in subfolders if d not in SKIP_FOLDERS)

        for name in sorted(files):
            path = Path(folder) / name
            if path.suffix.lower() not in FILE_TYPES and name != ".env":
                continue
            # Skip links that lead outside the project, and very large files
            if not path.resolve().is_relative_to(root) or not path.is_file():
                continue
            if path.stat().st_size > MAX_BYTES:
                continue

            checked += 1
            relative = path.relative_to(root).as_posix()
            for result in scan_file(root, relative):
                if result.startswith("Line "):
                    findings.append(f"{relative}: {result}")

    return findings or [f"No secrets found in {checked} files checked"]
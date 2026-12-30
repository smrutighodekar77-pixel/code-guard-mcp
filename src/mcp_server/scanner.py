"""Secret detection logic. No MCP code here, so it is easy to test."""
import re
from pathlib import Path

PATTERN = re.compile(
    r"""(api_?key|secret|password|pwd|token)\w*['"]?\s*[=:]\s*['"]([^'"]{8,})['"]""",
    re.IGNORECASE,
)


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
        if any(not is_harmless(m.group(2)) for m in PATTERN.finditer(line)):
            # Report the line number only, never the secret itself
            findings.append(f"Line {number}: possible hardcoded secret")

    return findings or ["No secrets found by this check"]
"""Measure the scanner on labelled sample lines. All secrets here are fake."""
import tempfile
from pathlib import Path

from mcp_server.scanner import scan_file

# Lines that SHOULD be flagged
SECRETS = [
    'API_KEY = "fake-key-123456"',
    "password = 'fake-pass-9999'",
    'SECRET_KEY="fake-secret-abcdef"',
    'config = {"password": "fake-pass-9999"}',
    'auth_token = "fake-token-000111"',
    'DB_PASSWORD = "fakepass123"',
    'apikey = "fake-key-123456"',
    'pwd = "fake-pass-9999"',
    'headers = {"Authorization": "Bearer fake-token-000111"}',
    'url = "postgres://admin:fakepass123@localhost/db"',
]

# Lines that should NOT be flagged
SAFE = [
    'API_KEY = os.getenv("API_KEY")',
    'password = input("Enter password: ")',
    'token = None',
    'secret = ""',
    'password_field = "password"',
    'token_url = "https://example.com/token"',
    'API_KEY = "your-api-key-here"',
    'name = "fake-name-123456"',
    '# set your password in the .env file',
    'password = settings.password',
]


def is_flagged(line: str) -> bool:
    with tempfile.TemporaryDirectory() as folder:
        (Path(folder) / "sample.py").write_text(line + "\n", encoding="utf-8")
        return scan_file(Path(folder), "sample.py")[0].startswith("Line")


missed = [line for line in SECRETS if not is_flagged(line)]
false_alarms = [line for line in SAFE if is_flagged(line)]

print(f"Secrets caught: {len(SECRETS) - len(missed)}/{len(SECRETS)}")
print(f"False alarms:   {len(false_alarms)}/{len(SAFE)}")
print("\nMissed:", *missed, sep="\n  ")
print("\nFalse alarms:", *false_alarms, sep="\n  ")
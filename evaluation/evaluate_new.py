"""Test the scanner on lines that were not used while fixing it. All secrets are fake."""
import tempfile
from pathlib import Path

from mcp_server.scanner import scan_file

SECRETS = [
    'client_secret: "fake-client-778899"',
    'PASSWORD="Fake@Pass#2026"',
    "github_token = 'fake_ghp_abcdefgh123456'",
    'access_key = "fake-access-445566"',
    'private_key = "fake-private-112233"',
    'API-KEY: "fake-key-654321"',
    'db_pass = "fake-pass-2468"',
    'password = "fk12345"',
    'PASSWORD=fake-pass-135790',
    'token: str = "fake-token-222333"',
]

SAFE = [
    'password = os.environ["DB_PASSWORD"]',
    'secret = get_secret("name")',
    'token = request.headers.get("Authorization")',
    'password_error = "Password is too short"',
    'token_type = "bearer_token"',
    'secret_file = "config/secrets.yaml"',
    'API_KEY = "<paste-key-here>"',
    'password_label = "Enter your password"',
    'key = "username"',
    'total_tokens = 4096',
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
"""Compare name rules alone with name rules plus entropy. All values are made up."""
from mcp_server.entropy import has_random_string
from mcp_server.scanner import PATTERN, is_harmless

SECRETS = [
    'access_key = "Zx81QpLm47TnVb29RsKd63Hf"',
    'private_key = "m4N8vB2cX7zL1kJ9hG5fD3sA6"',
    'client = connect("Yt5Rw9Qa2Sd7Fg4Hj8Kl1Zx6")',
    'API-KEY: "p0O9i8U7y6T5r4E3w2Q1aSdF"',
    'db_pass = "Vq3!mZ8#pL"',
    'webhook = "Hn7Bg2Vf9Cd4Xs6Za1Qw8Er3"',
    'auth = "9f8b2c7d4e1a6f3b5c0d9e8a7b2c4d6f"',
    'password = "Kp7mQ2xV9n"',
    'DB_PASSWORD=Lm4Tq8Wz2Rk6Yv1Nb5Xc',
    'headers = {"Authorization": "Bearer Ju6Hy3Gt8Fr1De5Sw9Aq2Zx7"}',
]
SAFE = [
    'alphabet = "abcdefghijklmnopqrstuvwxyz0123456789"',
    'commit = "3f2a9c1e7b4d8a6f0c5e2b9d1a7f4c8e6b3d5a0f"',
    'request_id = "550e8400-e29b-41d4-a716-446655440000"',
    'path = "src/components/dashboard/v2/index"',
    'title = "Annual report for the year 2026"',
    'model = "sentence-transformers/all-MiniLM-L6-v2"',
    'css = "btn-primary-large-rounded-2"',
    'version = "1.0.0"',
    'url = os.getenv("DATABASE_URL")',
    'label = "Enter the value"',
]


def names_only(line):
    return any(not is_harmless(m.group(2)) for m in PATTERN.finditer(line))


def names_and_entropy(line):
    return names_only(line) or has_random_string(line)


for title, check in [("Name rules only", names_only), ("Name rules + entropy", names_and_entropy)]:
    print(f"{title}:")
    print(f"  Secrets caught: {sum(map(check, SECRETS))}/{len(SECRETS)}")
    print(f"  False alarms:   {sum(map(check, SAFE))}/{len(SAFE)}")
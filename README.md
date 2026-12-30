# Code Guard: MCP Security Server

An MCP server with three tools that help catch common security mistakes **before you push to GitHub**.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![MCP](https://img.shields.io/badge/MCP-Python%20SDK%20v2-purple)
![Tests](https://img.shields.io/badge/tests-14%20passing-brightgreen)

## Demo

**Find a hardcoded secret**

![scan_secrets result](assets/Screenshot%202026-12-30%20140805.png)

**Spot a missing .gitignore entry**

![check_gitignore result](assets/Screenshot%202026-12-30%20140734.png)

**Report unpinned dependencies**

![check_dependencies result](assets/Screenshot%202026-12-30%20140701.png)

| You run | Example result |
| --- | --- |
| `scan_secrets` on a file with a fake key | `Line 1: possible hardcoded secret` |
| `check_gitignore` without `.env` listed | `Missing: .env` |
| `check_dependencies` on this project | `pyproject.toml: mcp[cli]>=2,<3 is not pinned` |

## Highlights

- Three MCP tools served over stdio, tried in the MCP Inspector
- Detection logic kept separate from the server code, so each check is easy to test
- File access limited to the project folder; secret values are never returned
- 14 automated tests
- Scanner measured on tuned and unseen samples, with failures reported

## Tools

| Tool | What it does |
| --- | --- |
| `scan_secrets` | Flags lines in a file that may contain hardcoded secrets |
| `check_gitignore` | Reports whether `.env`, `.venv` and `__pycache__` are missing from `.gitignore` |
| `check_dependencies` | Reports packages in `requirements.txt` or `pyproject.toml` without an exact version |

## How it works

```
MCP client         ->  code-guard server  ->  Python check  ->  result
```

The tools check the folder the server is started from. `scan_secrets` refuses paths outside that folder and reports line numbers only, never the secret itself.

## Project structure

```
src/mcp_server/   server and the three checks
tests/            automated tests
evaluation/       scanner measurement scripts
```

## Tech stack

Python, MCP Python SDK v2, regular expressions, pytest, uv

## Setup

```bash
git clone https://github.com/smrutighodekar77-pixel/code-guard-mcp.git
cd code-guard-mcp
```

Requires Python 3.11+, [uv](https://docs.astral.sh/uv/) and, for the Inspector, Node.js.

```bash
uv sync --all-groups
```

## Run

Try the tools in the MCP Inspector:

```bash
npx @modelcontextprotocol/inspector uv run python -m mcp_server
```

## Tests

```bash
uv run python -m pytest
```

## Scanner evaluation

Each set has 10 lines with fake secrets and 10 safe lines. I used small, hand-made sets, so these numbers are not real-world accuracy.

| Test set | Stage | Secrets caught | False alarms |
| --- | --- | --- | --- |
| Tuning lines | Before adding `apikey`, `pwd` | 6/10 | 3/10 |
| Tuning lines | After adding `apikey`, `pwd` | 8/10 | 3/10 |
| Tuning lines | After ignoring placeholders and links | 8/10 | 0/10 |
| New lines | Final scanner | **3/10** | **5/10** |

The gap between the two sets shows that the rules fit the lines they were tuned on and do not generalise well.

```bash
uv run python evaluation/evaluate.py
uv run python evaluation/evaluate_new.py
```

## Limitations

- Misses key names such as `access_key`, `private_key` and `db_pass`
- Misses unquoted values, short passwords, bearer tokens and passwords inside database URLs
- Flags some harmless text, such as password error messages and labels
- Skips any value starting with `your-`, even if it is real
- `check_gitignore` matches exact names only, not wider patterns such as `*.env`
- `check_dependencies` does not check for known vulnerabilities or read `uv.lock`

## Future work

- Entropy checks to detect random-looking strings
- Scan a whole folder instead of one file
- Compare results with an existing scanner such as Gitleaks
- Connect and test with an AI app such as VS Code or Cursor

## Author

**Smruti Ghodekar**, BE Computer Engineering, Pune  
[GitHub](https://github.com/smrutighodekar77-pixel)

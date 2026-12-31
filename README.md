# Code Guard: MCP Security Server

An MCP server with four tools that help catch common security mistakes **before you push to GitHub**.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![MCP](https://img.shields.io/badge/MCP-Python%20SDK%20v2-purple)
![Tests](https://img.shields.io/badge/tests-22%20passing-brightgreen)

## Demo

**Find secrets in a file (name rules and entropy)**

![scan_secrets result](assets/scan-secrets.png)

**Scan the whole project**

![scan_project result](assets/scan-project.png)

**Check .gitignore**

![check_gitignore result](assets/gitignore.png)

**Report unpinned dependencies**

![check_dependencies result](assets/dependencies.png)

| You run | Example result |
| --- | --- |
| `scan_secrets` on the demo file | A name match and a low-confidence random string |
| `scan_project` | Findings listed with file names, including fake test data |
| `check_gitignore` | `All required entries are present` |
| `check_dependencies` on this project | `pyproject.toml: mcp[cli]>=2,<3 is not pinned` |

## Highlights

- Four MCP tools served over stdio, tried in the MCP Inspector
- Detection logic kept separate from the server code, so each check is easy to test
- File access limited to the project folder; secret values are never returned
- 22 automated tests
- Entropy detection for random-looking strings, reported separately as low confidence
- Scanner measured on tuned and unseen samples, with failures reported

## Tools

| Tool | What it does |
| --- | --- |
| `scan_secrets` | Flags lines in a file that may contain hardcoded secrets |
| `scan_project` | Scans supported code and config files across the project, skipping `.venv`, `.git`, `node_modules` and `__pycache__` |
| `check_gitignore` | Reports whether `.env`, `.venv` and `__pycache__` are missing from `.gitignore` |
| `check_dependencies` | Reports packages in `requirements.txt` or `pyproject.toml` without an exact version |

## How it works

```
MCP client         ->  code-guard server  ->  Python check  ->  result
```

The tools check the folder the server is started from. `scan_secrets` refuses paths outside that folder and reports line numbers only, never the secret itself.

## Project structure

```
src/mcp_server/   server and the checks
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
| New lines | Name rules only | **3/10** | **5/10** |

The gap between the two sets shows that the rules fit the lines they were tuned on and do not generalise well.

```bash
uv run python evaluation/evaluate.py
uv run python evaluation/evaluate_new.py
```

The results above measure the name-based rules before entropy detection was added.

### Effect of entropy detection

A separate set of 10 made-up secrets and 10 safe lines, many using random-looking values:

| Method | Secrets caught | False alarms |
| --- | --- | --- |
| Name rules only | 1/10 | 0/10 |
| Name rules + entropy | 7/10 | 5/10 |

Entropy catches more keys but also flags things such as commit hashes and IDs, so findings from entropy alone are marked low confidence. I wrote these lines knowing how the method works, so treat the scores as a demonstration.

```bash
uv run python evaluation/evaluate_entropy.py
```

## Limitations

- Name rules miss key names such as `access_key`, `private_key` and `db_pass`
- Misses unquoted values, short passwords, bearer tokens and passwords inside database URLs
- Flags test data, hashes, IDs and some harmless text, such as password error messages and labels
- Skips any value starting with `your-`, even if it is real
- `check_gitignore` matches exact names only, not wider patterns such as `*.env`
- `check_dependencies` does not check for known vulnerabilities or read `uv.lock`

## Future work

- Reduce entropy false alarms on hashes and IDs
- Compare results with an existing scanner such as Gitleaks
- Connect and test with an AI app such as VS Code or Cursor

## Author

**Smruti Ghodekar**, BE Computer Engineering, Pune  
[GitHub](https://github.com/smrutighodekar77-pixel)

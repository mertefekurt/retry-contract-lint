# Retry Contract Lint

| | |
| --- | --- |
| Focus | API behavior |
| Command | `retry-contract-lint` |
| Inputs | text, JSON, JSONL, or CSV |
| Output | Markdown or JSON |

![Retry Contract Lint cover](assets/readme-cover.svg)

Check integration retry contracts for jitter, bounds, and status filters. In practice it is a narrow guardrail for HTTP behavior, fixtures, SDK examples, auth, and contract drift: one command, a concrete report, and very little ceremony.

## Policy surface

| Rule | Level | Why it matters |
| --- | --- | --- |
| `unlimited-retry` | high | retry count is unbounded |
| `missing-jitter` | medium | jitter is missing |
| `all-statuses` | low | all statuses are retried |

## Local run

```bash
git clone https://github.com/mertefekurt/retry-contract-lint.git
cd retry-contract-lint
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
retry-contract-lint examples/sample.txt
retry-contract-lint examples/sample.txt --json
```

## Why the sample fails

`retry unlimited jitter none status all` is intentionally shaped to hit the rules above, so it is useful as a quick smoke test after edits.

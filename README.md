# retry-contract-lint

> Check integration retry contracts for jitter, bounds, and status filters.

## Quick start Overview

Check integration retry contracts for jitter, bounds, and status filters. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 11

Accepts retry policy text. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 11

```bash
python -m pip install -e ".[dev]"
retry-contract-lint examples/sample.txt
retry-contract-lint examples/sample.txt --json --fail-on medium
python -m retry_contract_lint --help
```

## Rule Surface 11

| Rule | Severity | Meaning |
|---|---:|---|
| `unlimited-retry` | high | retry count is unbounded |
| `missing-jitter` | medium | jitter is missing |
| `all-statuses` | low | all statuses are retried |

## Validation Notes 11

```bash
ruff check .
pytest
python -m retry_contract_lint --help
```

Example risky input:

```text
retry unlimited jitter none status all
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.

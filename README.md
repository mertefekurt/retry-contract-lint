# Retry Contract Lint

![Retry Contract Lint cover](assets/readme-cover.svg)

## Where it helps

This repository turns a tiny plain text into reviewable signals for API behavior.

| Detail | Value |
| --- | --- |
| Area | api contracts |
| Entry | `retry-contract-lint` |
| Input | plain text |
| Output | terminal findings, optional JSON |

## Signal route

![Signal map](assets/readme-diagram.svg)

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `unlimited-retry` | high | retry count is unbounded | use bounded retries |
| `missing-jitter` | medium | jitter is missing | add jitter to backoff |
| `all-statuses` | low | all statuses are retried | retry only safe transient statuses |

## One-pass run

```bash
git clone https://github.com/mertefekurt/retry-contract-lint.git
cd retry-contract-lint
python -m pip install -e ".[dev]"
retry-contract-lint examples/sample.txt
```

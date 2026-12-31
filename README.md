# retry-contract-lint

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check retry-contract-lint`. This repository is archived.

Check integration retry contracts for jitter, bounds, and status filters.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `unlimited-retry` | high | Retry count is unbounded | Use bounded retries |
| `missing-jitter` | medium | Jitter is missing | Add jitter to backoff |
| `all-statuses` | low | All statuses are retried | Retry only safe transient statuses |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/retry-contract-lint.git
cd retry-contract-lint
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
retry unlimited jitter none status all
```

```bash
retry-contract-lint examples/sample.txt
```

```text
# retry-contract-lint report

risk level: **high**
score: `9`
records scanned: `1`

## Findings

- **high** `unlimited-retry` in `line:1`: retry count is unbounded
  - recommendation: use bounded retries
- **medium** `missing-jitter` in `line:1`: jitter is missing
  - recommendation: add jitter to backoff
- **low** `all-statuses` in `line:1`: all statuses are retried
  - recommendation: retry only safe transient statuses
```

A record that passes every check looks like this:

```text
retry 3 jitter full status 429,503
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/retry_contract_lint/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)

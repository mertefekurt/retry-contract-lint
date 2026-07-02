from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from typing import Any

from retry_contract_lint.models import AuditReport, Finding
from retry_contract_lint.rules import RULES, SUBJECT_FIELDS, TEXT_FIELDS

SEVERITY_SCORE = {"low": 1, "medium": 3, "high": 5}
FAIL_LEVEL = {"low": 1, "medium": 3, "high": 5}


def read_records(path: Path, input_format: str = "auto") -> list[dict[str, Any]]:
    resolved = _format(path, input_format)
    if resolved == "text":
        return _read_text(path)
    if resolved == "jsonl":
        return _read_jsonl(path)
    if resolved == "csv":
        return _read_csv(path)
    if resolved == "json":
        return _read_json(path)
    raise ValueError(f"unsupported input format: {resolved}")


def audit_records(records: list[dict[str, Any]]) -> AuditReport:
    findings: list[Finding] = []
    for index, record in enumerate(records, start=1):
        subject = _subject(record, index)
        body = _body(record)
        for rule in RULES:
            if re.search(rule.pattern, body, re.IGNORECASE | re.MULTILINE):
                findings.append(
                    Finding(
                        code=rule.code,
                        severity=rule.severity,
                        subject=subject,
                        message=rule.message,
                        recommendation=rule.recommendation,
                    )
                )
    score = sum(SEVERITY_SCORE[finding.severity] for finding in findings)
    return AuditReport(
        findings=tuple(findings),
        records_scanned=len(records),
        risk_level=_risk_level(score),
        score=score,
    )


def render_markdown(report: AuditReport, title: str) -> str:
    lines = [
        f"# {title} report",
        "",
        f"risk level: **{report.risk_level}**",
        f"score: `{report.score}`",
        f"records scanned: `{report.records_scanned}`",
        "",
        "## Findings",
        "",
    ]
    if not report.findings:
        lines.append("- no findings")
    for finding in report.findings:
        lines.append(
            f"- **{finding.severity}** `{finding.code}` in `{finding.subject}`: "
            f"{finding.message}"
        )
        lines.append(f"  - recommendation: {finding.recommendation}")
    return "\n".join(lines) + "\n"


def render_json(report: AuditReport) -> str:
    return json.dumps(report.to_dict(), indent=2, sort_keys=True) + "\n"


def should_fail(report: AuditReport, fail_on: str) -> bool:
    threshold = FAIL_LEVEL[fail_on]
    return any(SEVERITY_SCORE[finding.severity] >= threshold for finding in report.findings)


def _format(path: Path, requested: str) -> str:
    if requested != "auto":
        return requested
    if path.suffix.lower() in {".jsonl", ".ndjson"}:
        return "jsonl"
    if path.suffix.lower() == ".csv":
        return "csv"
    if path.suffix.lower() == ".json":
        return "json"
    return "text"


def _read_text(path: Path) -> list[dict[str, Any]]:
    records = [
        {"id": f"line:{index}", "text": line.strip()}
        for index, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
        if line.strip()
    ]
    return records or [{"id": str(path), "text": ""}]


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        raw = json.loads(line)
        if not isinstance(raw, dict):
            raise ValueError(f"line {line_number} must be a JSON object")
        records.append(raw)
    return records


def _read_csv(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV input requires a header row")
        return [dict(row) for row in reader]


def _read_json(path: Path) -> list[dict[str, Any]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict):
        return [raw]
    if isinstance(raw, list) and all(isinstance(item, dict) for item in raw):
        return raw
    raise ValueError("JSON input must be an object or list of objects")


def _subject(record: dict[str, Any], index: int) -> str:
    for field in SUBJECT_FIELDS:
        value = record.get(field)
        if value is not None and str(value).strip():
            return str(value).strip()
    return str(index)


def _body(record: dict[str, Any]) -> str:
    values = [str(value) for field in TEXT_FIELDS if (value := record.get(field))]
    return "\n".join(values) if values else json.dumps(record, sort_keys=True, default=str)


def _risk_level(score: int) -> str:
    if score >= 8:
        return "high"
    if score >= 3:
        return "medium"
    return "low"

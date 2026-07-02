from __future__ import annotations

from retry_contract_lint.models import Rule

PROJECT_NAME = 'retry-contract-lint'
SUMMARY = 'Check integration retry contracts for jitter, bounds, and status filters.'
SAMPLE_RISK = 'retry unlimited jitter none status all'
SAMPLE_CLEAN = 'retry 3 jitter full status 429,503'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='unlimited-retry',
        severity='high',
        pattern='retry\\s+unlimited|retries\\s+unlimited',
        message='retry count is unbounded',
        recommendation='use bounded retries',
    ),
    Rule(
        code='missing-jitter',
        severity='medium',
        pattern='jitter\\s+(none|missing|unknown)',
        message='jitter is missing',
        recommendation='add jitter to backoff',
    ),
    Rule(
        code='all-statuses',
        severity='low',
        pattern='status\\s+all',
        message='all statuses are retried',
        recommendation='retry only safe transient statuses',
    ),
)

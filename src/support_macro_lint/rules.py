from __future__ import annotations

from support_macro_lint.models import Rule

PROJECT_NAME = 'support-macro-lint'
SUMMARY = 'Lint customer support macros for unsafe promises and missing escalation language.'
SAMPLE_RISK = 'we guarantee refund immediately share your password escalation none'
SAMPLE_CLEAN = 'we can review eligibility never share passwords escalation support-lead'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "endpoint", "service", "job", "route", "event")

RULES = (
    Rule(
        code='password-request',
        severity='high',
        pattern='\\bshare your password|send password\\b',
        message='macro asks for a password',
        recommendation='Remove credential requests and link secure reset flow.',
    ),
    Rule(
        code='guaranteed-refund',
        severity='medium',
        pattern='\\bguarantee refund|refund immediately\\b',
        message='macro makes a strong refund promise',
        recommendation='Use policy-aware language and eligibility checks.',
    ),
    Rule(
        code='missing-escalation',
        severity='low',
        pattern='\\bescalation\\s*(none|missing|null)\\b',
        message='escalation path is missing',
        recommendation='Add escalation guidance for edge cases.',
    ),
)

# Support Macro Lint

> A small command-line review pass for support operations.

![Support Macro Lint cover](assets/readme-cover.svg)

Lint customer support macros for unsafe promises and missing escalation language. This repo keeps the work close to the terminal: clear input, predictable output, and no service to babysit.

## Signals in plain English

- `password-request` (high): macro asks for a password. Fix: Remove credential requests and link secure reset flow..
- `guaranteed-refund` (medium): macro makes a strong refund promise. Fix: Use policy-aware language and eligibility checks..
- `missing-escalation` (low): escalation path is missing. Fix: Add escalation guidance for edge cases..

## Input and report

The reader accepts text, JSON, JSONL, or CSV. The default report is readable in a terminal or pull request; `--json` keeps the same findings available to automation.

## Demo

```bash
git clone https://github.com/mertefekurt/support-macro-lint.git
cd support-macro-lint
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
support-macro-lint examples/sample.txt
support-macro-lint examples/sample.txt --json
```

## Sanity checks

```bash
ruff check .
pytest
python -m support_macro_lint --help
```

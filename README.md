# Support Macro Lint

This repository turns a tiny plain text into reviewable signals for support operations.

![Support Macro Lint cover](assets/readme-cover.svg)

## Review notes

- `password-request` - macro asks for a password (high); Remove credential requests and link secure reset flow..
- `guaranteed-refund` - macro makes a strong refund promise (medium); Use policy-aware language and eligibility checks..
- `missing-escalation` - escalation path is missing (low); Add escalation guidance for edge cases..

## Inspection line

![Workflow diagram](assets/readme-diagram.svg)

## Run the sample

```bash
git clone https://github.com/mertefekurt/support-macro-lint.git
cd support-macro-lint
python -m pip install -e ".[dev]"
support-macro-lint examples/sample.txt
```

## Check before changing

```bash
ruff check .
pytest
python -m support_macro_lint --help
```

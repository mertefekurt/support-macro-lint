# support-macro-lint

**Engineering Notes.** Lint customer support macros for unsafe promises and missing escalation language.

## Motivation

Support macros shape customer expectations. This CLI catches risky wording before macros are published.

## Implementation

`support-macro-lint` accepts support macro text or template inventory in text, JSON, JSONL, or CSV form.

## Commands

```bash
python -m pip install -e ".[dev]"
support-macro-lint examples/sample.txt
support-macro-lint examples/sample.txt --json --fail-on medium
```

## Rule Coverage

| Rule | Severity | Meaning |
|---|---:|---|
| `password-request` | high | macro asks for a password |
| `guaranteed-refund` | medium | macro makes a strong refund promise |
| `missing-escalation` | low | escalation path is missing |

## License

```bash
ruff check .
pytest
python -m support_macro_lint --help
```

License: MIT

### Example Input

```text
we guarantee refund immediately share your password escalation none
```

### Architecture

`cli.py` reads files, `core.py` evaluates records, and `rules.py` keeps the support-macro-lint policy surface explicit.

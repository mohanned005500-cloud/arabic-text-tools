# Contributing

شكرًا لاهتمامك بالمساهمة! Thanks for your interest in contributing.

## Reporting issues

Please include the exact input text, the output you got, and the output you
expected. Arabic spelling variants are the heart of this library, so real
examples are especially valuable.

## Development

```bash
git clone https://github.com/mohanned005500-cloud/arabic-text-tools.git
cd arabic-text-tools
python -m unittest discover -s tests -v
```

- Keep the library dependency-free.
- Every new function needs tests in `tests/test_core.py`.
- Lossy conversions (like ة → ه) must be opt-in, never silent defaults,
  unless there is a strong search-related reason discussed in the issue.
- Update the README API table when adding a public function.

## Pull requests

Small, focused pull requests are easiest to review. Please describe the
Arabic-language reasoning behind a change, not just the code change.

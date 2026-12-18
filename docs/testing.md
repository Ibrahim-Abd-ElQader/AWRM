# Testing

Run all tests:

```bash
python -m unittest discover -s tests -v
```

Run a validator:

```bash
python scripts/check_math.py tests/fixtures/mixed.md
python scripts/check_bidi.py tests/fixtures/mixed.md
python scripts/check_numbers.py tests/fixtures/mixed.md
python scripts/validate_documents.py tests/fixtures/malformed.md
```

Each test fixture should define input, expected behavior or output, the capability exercised, and known limitations.

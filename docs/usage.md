# Usage

## Agent use
Load `SKILL.md` and consult only the relevant files under `references/`.

## Validator use

```bash
python scripts/check_bidi.py document.md
python scripts/check_math.py document.md
python scripts/check_numbers.py document.md
python scripts/validate_documents.py document.md document.html
```

JSON output is available with `--format json`.

The scripts report warnings and confirmed structural errors; they do not modify files.

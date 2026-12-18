# Contributing

## Development setup

Python 3.10+ is sufficient. No package installation is required.

```bash
git clone https://github.com/Ibrahim-Abd-ElQader/arabic-mixed-writing-skill.git
cd arabic-mixed-writing-skill
python -m unittest discover -s tests -v
```

## What to contribute

- Reproducible bidi and mixed-language fixtures
- Conservative numerical, LaTeX, or document diagnostics
- Platform compatibility evidence
- Before/after examples
- Documentation corrections

## Quality rules

1. Add a failing test before changing validator behavior.
2. Keep diagnostics explainable and line-oriented.
3. Never rewrite source content automatically.
4. Do not claim a static checker proves mathematical or renderer correctness.
5. Avoid dependencies for checks implementable by the standard library.
6. Protect Arabic text, Unicode controls, URLs, code, and numerical precision in fixtures.

## Pull requests

Describe the content type, platform, input fixture, expected behavior, and known limitations. Include test commands and results.

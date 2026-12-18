# AWRM

**Arabic–English Writing & Rendering Master**

Intelligent Multilingual, Numerical, Mathematical & Scientific Formatting.

AWRM is an open-source AI-oriented formatting skill for clear, consistent, and testable Arabic–English mixed writing. It covers Unicode bidirectional text, technical terminology, numbers, units, dates, currencies, mathematics, LaTeX, scientific notation, code, tables, and document formats.

## Project overview

Arabic–English output often becomes difficult to read because of mixed text direction, misplaced punctuation, broken URLs, inconsistent numbers, malformed equations, or renderer-specific behavior. AWRM separates concise agent instructions from detailed references and provides safe static validators.

## Main features

- Context-aware Arabic/English formatting rules
- Unicode bidi diagnostics for isolates and control characters
- Numerical and locale-sensitive formatting guidance
- LaTeX, MathJax, and KaTeX guidance
- Scientific and statistical notation
- Mixed-direction tables, lists, code, and URLs
- Markdown, HTML, TXT, DOCX, and PDF validation guidance
- Platform compatibility notes
- Before/after examples and a real Python test suite

## Architecture

```text
SKILL.md                Concise, actionable agent rules
references/             Domain-specific detailed guidance
scripts/                Non-rewriting diagnostic tools
tests/                  unittest suite and fixtures
examples/               Practical before/after material
docs/                   Architecture, usage, limitations, testing
```

## Installation

No third-party Python package is required. Python 3.10 or newer is recommended.

```bash
git clone https://github.com/Ibrahim-Abd-ElQader/arabic-mixed-writing-skill.git
cd arabic-mixed-writing-skill
python -m unittest discover -s tests -v
```

Copy `SKILL.md` and the `references/` directory into the skill or agent instruction location used by the target platform. Repository instructions belong in `AGENTS.md`.

## Usage

```bash
python scripts/check_bidi.py file.md
python scripts/check_math.py file.md
python scripts/check_numbers.py file.md
python scripts/validate_documents.py file.md file.html
```

All scripts support `--format json` and exit with a nonzero status for confirmed structural errors.

Example:

```text
قيمة المتغير x تساوي 25 عند تطبيق المعادلة.

إذا كان \(f(x)=x^2+3x+2\)، احسب المشتقة.

التعقيد الزمني للخوارزمية هو \(O(n \log n)\).
```

## Supported platforms

The repository documents current compatibility considerations for ChatGPT, Claude, Google Antigravity, Cursor, GitHub Copilot, VS Code, Microsoft Word, Google Docs, HTML browsers, Markdown renderers, and PDF viewers. Native support differs from support added through MathJax or KaTeX.

## Testing

```bash
python -m unittest discover -s tests -v
```

## Limitations

The validators are conservative static diagnostics. They do not prove mathematical correctness, complete Unicode rendering, PDF visual layout, or exact cross-platform behavior. Automatic rewriting is intentionally not provided.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).

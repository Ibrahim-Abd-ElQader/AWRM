# AWRM

### Arabic–English Writing & Rendering Master

**Intelligent Formatting and Validation for Multilingual, Numerical, Mathematical & Scientific Content.**

[![CI](https://github.com/Ibrahim-Abd-ElQader/arabic-mixed-writing-skill/actions/workflows/tests.yml/badge.svg)](https://github.com/Ibrahim-Abd-ElQader/arabic-mixed-writing-skill/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/github/license/Ibrahim-Abd-ElQader/arabic-mixed-writing-skill)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)

AWRM is an open-source, AI-oriented writing and formatting skill designed to improve the consistency, readability, and structural correctness of Arabic–English mixed content.

It provides practical formatting rules, technical writing guidance, mathematical notation conventions, and static validation tools for multilingual and scientific documents.

---

## Overview

Writing Arabic and English in the same document introduces challenges that ordinary formatting rules do not always handle correctly.

Common issues include:

- Incorrect bidirectional text rendering.
- Misplaced punctuation and parentheses.
- Broken URLs and mixed-direction technical expressions.
- Inconsistent numbers, dates, currencies, and measurement units.
- Malformed mathematical expressions and LaTeX delimiters.
- Inconsistent scientific and statistical notation.
- Formatting differences between document editors and rendering platforms.

AWRM addresses these challenges through structured instructions, specialized references, practical examples, and non-rewriting validation scripts.

## Core Capabilities

### 1. Arabic–English Bidirectional Formatting
- Unicode bidirectional text considerations.
- Mixed Arabic and English technical terminology.
- Punctuation, parentheses, brackets, and quotation marks.
- URLs, identifiers, and inline technical expressions.
- Improved readability in mixed-direction lists and tables.

### 2. Numerical and Locale Formatting
- Numbers and decimal separators.
- Dates and time expressions.
- Currency formatting.
- Measurement units and percentages.
- Consistent numerical presentation in Arabic–English content.

### 3. Mathematical and Scientific Formatting
- Inline and display mathematics.
- LaTeX delimiters and environments.
- MathJax and KaTeX rendering considerations.
- Scientific notation and mathematical symbols.
- Equations, matrices, fractions, and complex expressions.
- Statistical and algorithmic notation.

### 4. Technical Document Structure
- Markdown and HTML formatting guidance.
- Code blocks and inline code.
- Tables, headings, lists, and nested content.
- Technical terminology and abbreviations.
- Structured document consistency.

### 5. Static Validation Tools

AWRM includes Python-based diagnostic scripts designed to identify common structural formatting problems without rewriting the original content.

| Validator | Purpose |
|---|---|
| `check_bidi.py` | Detects bidirectional text issues and suspicious Unicode controls. |
| `check_math.py` | Checks mathematical delimiters and supported structural patterns. |
| `check_numbers.py` | Reports numerical formatting inconsistencies. |
| `validate_documents.py` | Validates supported document structures. |

The validators support JSON output through `--format json`.

They are diagnostic tools, not automatic formatting or mathematical verification systems.

---

## Project Architecture

```text
AWRM/
│
├── SKILL.md
│
├── references/
│   └── Detailed formatting guidelines
│
├── scripts/
│   ├── check_bidi.py
│   ├── check_math.py
│   ├── check_numbers.py
│   └── validate_documents.py
│
├── tests/
│   ├── fixtures/
│   └── Unit tests
│
├── examples/
│   └── Practical formatting examples
│
├── docs/
│   └── Architecture and documentation
│
├── .github/
│   └── Workflows and repository automation
│
├── AGENTS.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Installation

### Requirements

- Python 3.10 or newer.
- Git.
- No third-party Python packages are required for the core validation scripts.

### Clone the Repository

```bash
git clone https://github.com/Ibrahim-Abd-ElQader/arabic-mixed-writing-skill.git

cd arabic-mixed-writing-skill
```

### Run the Test Suite

```bash
python -m unittest discover -s tests -v
```

## Usage

### Run Individual Validators

```bash
python scripts/check_bidi.py document.md

python scripts/check_math.py document.md

python scripts/check_numbers.py document.md

python scripts/validate_documents.py document.md
```

### Generate JSON Diagnostics

```bash
python scripts/check_math.py document.md --format json
```

The validators report detected issues and use nonzero exit codes for confirmed structural errors.

### Integrating AWRM with AI Agents

Use `SKILL.md` as the main instruction file and include the `references/` directory to provide the detailed formatting rules.

Adapt the installation location to the instruction or skill-loading mechanism supported by your AI platform.

---

## Example

**Input:**

```text
قيمة المتغير x تساوي 25 عند تطبيق المعادلة.
إذا كان f(x)=x^2+3x+2 احسب المشتقة.
The algorithm has a time complexity of O(n log n).
```

**Formatting objective:**

- Preserve correct Arabic and English text direction.
- Keep mathematical expressions readable.
- Maintain consistent spacing and punctuation.
- Avoid breaking technical identifiers and expressions.

Mathematical expressions should use the syntax supported by the target renderer.

For example:

Inline equation:

```latex
\(f(x)=x^2+3x+2\)
```

Display equation:

```latex
\[
f'(x)=2x+3
\]
```

---

## Platform Compatibility

AWRM provides formatting instructions and compatibility guidance for workflows involving:

- ChatGPT
- Claude
- Google Antigravity
- Cursor
- GitHub Copilot
- Visual Studio Code
- Microsoft Word
- Google Docs
- Markdown and HTML rendering environments

**Important:** Actual rendering behavior depends on the target application, editor, document format, and available mathematical rendering engines such as MathJax or KaTeX.

---

## Quality Assurance

AWRM includes:

- Automated Python unit tests.
- Valid and malformed document fixtures.
- Regression tests for previously identified formatting issues.
- Static validation scripts.
- GitHub Actions workflow integration.

Run the test suite locally before submitting changes:

```bash
python -m unittest discover -s tests -v
```

## Design Principles

AWRM follows several engineering principles:

1. **Consistency:** Apply predictable formatting conventions across multilingual content.
2. **Clarity:** Prioritize readability over unnecessary formatting complexity.
3. **Non-destructive Validation:** Diagnostic tools must not silently modify source documents.
4. **Modularity:** Separate core instructions from detailed domain-specific references.
5. **Transparency:** Report limitations instead of claiming perfect rendering or mathematical correctness.
6. **Maintainability:** Use automated tests to reduce regressions.

## Limitations

AWRM is a formatting guidance and static diagnostic project.

Its validators do not guarantee:

- Mathematical correctness of equations.
- Perfect Unicode rendering across every platform.
- Identical visual output across all document viewers.
- Complete detection of every possible formatting issue.
- Automatic correction of source documents.

Always review the final output in its intended rendering environment.

## Contributing

Contributions, bug reports, suggestions, and improvements are welcome.

Please review [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a contribution.

## License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

**AWRM — Making Multilingual Technical Writing More Consistent.**

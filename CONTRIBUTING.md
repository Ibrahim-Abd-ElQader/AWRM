# Contributing to AWRM

Thank you for your interest in contributing to **AWRM (Arabic–English Writing & Rendering Master)**.

AWRM is an open-source project focused on improving the consistency, readability, and technical reliability of multilingual content, particularly Arabic–English mixed writing, numerical formatting, mathematical notation, and scientific documents.

We welcome contributions that improve correctness, usability, documentation, testing, and platform compatibility.

This document defines the development standards, contribution workflow, testing expectations, and quality requirements for the project.

---

## 1. Before You Contribute

Before opening an issue or submitting a Pull Request:

- Check existing issues and Pull Requests to avoid duplicate work.
- Review the project's `README.md` and `SKILL.md`.
- Understand the intended behavior of the relevant component.
- Keep proposed changes focused and independently testable.
- Discuss significant architectural changes with the maintainers before implementation.

### Areas Open for Contribution

We welcome contributions in the following areas:

- **Unicode & Bidirectional Text:** Arabic–English directionality, Unicode handling, punctuation, and mixed-script rendering.
- **Numerical Formatting:** Number grouping, decimal separators, percentages, currencies, dates, and measurement units.
- **Mathematical Content:** LaTeX delimiters, mathematical environments, equations, scientific notation, and formula formatting.
- **Document Validation:** Markdown structure, tables, code blocks, links, and document consistency.
- **AI Skill Instructions:** Improving clarity, precision, consistency, and compatibility across AI assistants.
- **Testing & Fixtures:** Reproducible edge cases, regression tests, and realistic examples.
- **Documentation:** Usage guides, technical explanations, compatibility notes, and practical examples.
- **Performance & Reliability:** Improving validation efficiency, error handling, and maintainability without compromising correctness.

---

## 2. Development Environment

### Requirements

- Python 3.10 or later.
- Git.
- A code editor of your choice.

The core validation tools are designed to use Python's standard library without requiring third-party packages.

### Clone the Repository

```bash
git clone https://github.com/Ibrahim-Abd-ElQader/AWRM.git
cd AWRM
```

### Run the Test Suite

```bash
python -m unittest discover -s tests -v
```

Run the test suite before making changes to establish a baseline and again after implementing your changes.

### Explore Available Validators

```bash
python scripts/check_bidi.py --help
python scripts/check_math.py --help
python scripts/check_numbers.py --help
python scripts/validate_documents.py --help
```

Consult each script's help output before using optional arguments.

---

## 3. Core Development Principles

Every contribution must respect the following principles.

### 3.1 Correctness Over Aggressive Formatting

Prefer conservative, explainable diagnostics over assumptions.

A validator should report a potential issue only when its detection rules provide sufficient evidence.

Do not classify every unusual character, mathematical expression, or formatting pattern as an error.

### 3.2 Preserve Original Content

Validators must not silently rewrite, normalize, delete, or modify user content.

The default validation workflow must remain read-only.

Any proposed content transformation feature must be discussed separately and must not compromise existing diagnostic behavior.

### 3.3 Minimize False Positives

Pay special attention to cases where similar symbols have different meanings.

Examples include:

- Currency symbols versus mathematical delimiters.
- Arabic punctuation versus Latin punctuation.
- Escaped characters versus active formatting syntax.
- Mathematical expressions versus ordinary prose.
- URLs and code versus surrounding document text.
- Unicode control characters versus visible text.

A diagnostic should be based on a defensible rule, not merely an unusual pattern.

### 3.4 Make Diagnostics Explainable

Diagnostics should be understandable, reproducible, and actionable.

Where applicable, report:

- The issue category.
- The affected line.
- The relevant character or expression.
- Why the pattern may be problematic.
- A reasonable suggested correction.

Do not present uncertain detection results as proven errors.

### 3.5 Keep the Project Lightweight

- Prefer Python's standard library.
- Avoid unnecessary dependencies.
- Keep modules focused and maintainable.
- Avoid complex abstractions for simple validation tasks.
- Introduce new dependencies only when their benefits justify the additional maintenance and security costs.

---

## 4. Testing Requirements

Testing is mandatory for every change that affects project behavior.

### 4.1 Test-Driven Bug Fixes

When fixing a bug:

1. Identify and reproduce the original issue.
2. Add a regression test demonstrating the expected behavior.
3. Confirm that the test fails before the fix, where practical.
4. Implement the smallest reasonable correction.
5. Confirm that the new test passes.
6. Run the complete test suite.
7. Review the final changes for unintended regressions.

### 4.2 Test Coverage Expectations

New tests should cover relevant edge cases, including:

- Valid and malformed input.
- Arabic-only and English-only content.
- Arabic–English mixed sentences.
- Unicode characters and bidirectional controls.
- Escaped symbols and special characters.
- Currency values and numerical expressions.
- Inline and display mathematics.
- LaTeX environments and delimiters.
- Markdown code blocks and document boundaries.
- Empty files and unusual whitespace.
- Multiple issues within the same document.

Not every test applies to every component. Focus on cases relevant to the change.

### 4.3 Test Fixtures

Use fixtures for realistic examples that are difficult to represent through isolated unit tests.

Fixture requirements:

- Keep examples minimal and reproducible.
- Include valid and intentionally malformed cases when useful.
- Document expected behavior.
- Preserve the exact Unicode characters being tested.
- Avoid private, personal, or confidential information.
- Ensure that malformed fixtures fail for the intended reasons.

### 4.4 Required Verification Commands

Before submitting a Pull Request, run:

```bash
python -m unittest discover -s tests -v
```

When modifying Python files, also run:

```bash
python -m compileall -q scripts tests
```

Review the changes:

```bash
git diff --check
git status --short
```

Report actual results. Never claim that a test, check, or security scan passed unless it was executed successfully.

---

## 5. Code Quality Standards

Contributions to Python scripts should follow these guidelines:

- Use descriptive function and variable names.
- Keep functions focused on a single responsibility.
- Prefer explicit conditions over unnecessarily clever logic.
- Handle malformed input safely.
- Provide meaningful error messages.
- Avoid broad exception handling that hides unexpected failures.
- Preserve deterministic output whenever practical.
- Keep command-line behavior consistent across validators.
- Use appropriate type hints and docstrings where they improve clarity.
- Avoid unnecessary global state.
- Keep changes compatible with the project's supported Python version.

Do not introduce unrelated refactoring into a focused bug fix.

### Maintainability

Code should be easy for another contributor to understand, test, and modify.

Prefer simple, predictable implementations over premature optimization.

---

## 6. Documentation Standards

Documentation is part of the project's functionality.

When changing behavior:

- Update the relevant documentation.
- Keep command examples executable.
- Ensure file paths and filenames are accurate.
- Explain limitations and unsupported cases.
- Distinguish between detected issues and rendering behavior.
- Avoid unsupported compatibility or accuracy claims.
- Keep terminology consistent throughout the project.
- Include examples when they make complex behavior easier to understand.

Examples should demonstrate realistic Arabic–English technical content.

If a feature depends on a particular renderer, application, or environment, explicitly state that dependency.

Do not document a feature as implemented until it actually exists and has been verified.

---

## 7. Security Guidelines

Security-related contributions must follow responsible development practices.

- Never commit API keys, passwords, tokens, private keys, or credentials.
- Never include private or confidential user documents in fixtures.
- Treat input files as untrusted data.
- Avoid executing untrusted content during validation.
- Do not introduce unnecessary file-system, network, or process execution capabilities.
- Validate input sizes and handle malformed data safely.
- Do not expose sensitive information in diagnostic output.
- Keep dependencies minimal and review newly introduced dependencies.
- Avoid unsafe deserialization and unnecessary dynamic code execution.

### Reporting Security Vulnerabilities

Please do not disclose exploitable vulnerabilities in public issues before coordinating with the maintainers.

Use GitHub's private vulnerability reporting feature if it is enabled for the repository. Otherwise, contact the maintainers privately through GitHub.

Include enough information to reproduce the issue safely without exposing real credentials or sensitive data.

---

## 8. Branching and Commit Conventions

Use a separate branch for each logical contribution.

### Branch Naming

Examples:

```text
feat/advanced-number-validation
fix/math-validation-edge-case
docs/improve-installation-guide
test/add-bidi-regression-fixtures
refactor/validator-architecture
security/harden-input-validation
```

Suggested prefixes:

- `feat/` — New functionality.
- `fix/` — Bug fixes.
- `docs/` — Documentation changes.
- `test/` — Test improvements.
- `refactor/` — Internal restructuring.
- `security/` — Security-related improvements.

### Commit Messages

Use clear, descriptive commit messages.

Examples:

```text
feat: improve numerical diagnostics
fix: handle escaped currency symbols
test: add Arabic bidi regression fixtures
docs: clarify mathematical validation limitations
security: improve malformed input handling
```

Each commit should represent a meaningful and understandable change whenever practical.

---

## 9. Pull Request Workflow

We use Pull Requests to review and integrate contributions.

### Step 1: Synchronize Your Branch

Before starting new work, update your local main branch:

```bash
git checkout main
git pull origin main
```

### Step 2: Create a Feature Branch

```bash
git checkout -b fix/math-validation-edge-case
```

### Step 3: Implement Focused Changes

Keep each Pull Request limited to one logical objective.

Avoid mixing unrelated features, formatting changes, and refactoring.

### Step 4: Run Tests

Execute relevant tests and the complete test suite.

Review your Git diff to ensure that only intended files were changed.

### Step 5: Commit Your Changes

```bash
git add .
git commit -m "fix: handle math validation edge cases"
```

Stage only intended files when working in a shared or sensitive repository.

### Step 6: Push Your Branch

```bash
git push -u origin fix/math-validation-edge-case
```

### Step 7: Open a Pull Request

Submit your branch against the repository's `main` branch.

A Pull Request should include:

- A concise description of the change.
- The problem being addressed.
- The implementation approach.
- Relevant tests and their actual results.
- Before/after examples when applicable.
- Known limitations or potential regressions.
- Related issue references, if applicable.

---

## 10. Pull Request Checklist

Before submitting, verify the following:

- [ ] The change addresses a clear problem or documented improvement.
- [ ] The implementation is focused and maintainable.
- [ ] Relevant regression tests have been added or updated.
- [ ] The complete test suite passes.
- [ ] Python compilation checks pass when applicable.
- [ ] Documentation has been updated where necessary.
- [ ] No unrelated files or generated artifacts were included.
- [ ] No secrets or private information were committed.
- [ ] Original input content is not silently modified.
- [ ] Diagnostics remain explainable and conservative.
- [ ] No unnecessary dependencies were introduced.
- [ ] Compatibility and correctness claims are supported by evidence.
- [ ] The Pull Request description accurately reflects the changes.

---

## 11. Compatibility and Rendering Limitations

AWRM aims to improve multilingual technical writing, but different applications and rendering engines may interpret content differently.

Contributors should distinguish between:

1. **Text Structure:** The characters and formatting instructions present in the source.
2. **Validation:** Issues that can be detected through static analysis.
3. **Rendering:** How an application or renderer visually displays the content.

A successful static validation does not guarantee identical rendering across ChatGPT, Claude, Microsoft Word, Google Docs, browsers, Markdown renderers, or PDF viewers.

When reporting compatibility, specify:

- Application or renderer name.
- Version, if available.
- Operating environment.
- Input format.
- Reproducible example.
- Expected and actual behavior.

Avoid claiming universal compatibility based on a single environment.

---

## 12. Review and Maintainer Expectations

Every contribution is subject to review.

Maintainers may request:

- Additional tests.
- Documentation improvements.
- Revisions to implementation details.
- Evidence supporting compatibility claims.
- Changes that reduce false positives.
- Improvements to security or maintainability.

A Pull Request may be declined if it introduces unsupported claims, unsafe behavior, unnecessary dependencies, insufficient testing, or changes that conflict with the project's design principles.

Be respectful and constructive during technical discussions.

Focus on the quality of the contribution rather than the contributor.

---

## 13. License and Contribution Terms

By submitting a contribution, you agree that your contribution will be distributed under the same license as the project.

Please ensure that you have the right to submit the code, documentation, examples, or other materials included in your contribution.

Do not submit content copied from third-party sources unless its license permits redistribution and the required attribution is provided.

---

## 14. Final Note

AWRM is built around a simple principle:

**Make multilingual technical content more consistent without compromising its original meaning or integrity.**

Every contribution should strengthen that principle through correctness, clarity, reproducibility, and responsible engineering.

Thank you for helping improve AWRM.

**AWRM — Making Multilingual Technical Writing More Consistent.**

# Agent instructions

When working in this repository:

- Follow `SKILL.md` for AWRM behavior and progressive disclosure.
- Do not silently change numerical values, mathematical meaning, executable code, or source precision.
- Put detailed domain guidance in `references/`, not in `SKILL.md`.
- Use Python 3.10+ with only the standard library unless a dependency is justified.
- Validators must distinguish confirmed structural errors from locale-sensitive or visual warnings.
- Validators must never execute input files or rewrite source content.
- Keep tests deterministic and use realistic Arabic/English, LaTeX, URL, table, and numeric examples.
- Run `python -m unittest discover -s tests -v` after changes.
- Run relevant scripts against fixtures before handoff.
- Preserve ASCII in code unless an Arabic or Unicode test fixture genuinely requires Unicode.
- Update documentation when behavior or diagnostics change.

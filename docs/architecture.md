# Architecture

AWRM follows progressive disclosure:

- `SKILL.md` contains the core decision system and short rules.
- `references/` contains domain details loaded only when relevant.
- `scripts/` perform conservative static diagnostics without rewriting.
- `tests/` verify validator behavior and fixture expectations.
- `examples/` show practical formatting outcomes.

The architecture preserves the original mixed-writing scope while separating numerical, mathematical, scientific, code, table, document, and platform concerns.

# AWRM: Arabic–English Writing & Rendering Master

Use AWRM when producing or validating Arabic, English, mixed-language, numerical, scientific, mathematical, or technical content.

## 1. Decide context first
Identify, before formatting:
1. primary language and secondary language;
2. paragraph and document direction;
3. numbers, units, dates, currencies, or equations;
4. code, URLs, tables, charts, or lists;
5. output format and target platform.

Apply only the least disruptive rules needed. Formatting must not calculate, translate, round, convert, or change meaning.

## 2. Mixed text
- Preserve technical English terms unless the user asks for translation.
- In Arabic paragraphs, keep English terms, identifiers, URLs, code, and complete LTR expressions isolated at the paragraph level.
- Use paragraph `dir="rtl"` for predominantly Arabic paragraphs and `dir="ltr"` for predominantly English paragraphs.
- For HTML, set `lang` and `dir` on the relevant element; use `bdi` for unknown or embedded strong direction.
- Prefer `LRI...PDI` for an LTR fragment inside RTL text, `RLI...PDI` for RTL text inside an English context, and `FSI...PDI` when the first strong character is unknown.
- Do not insert LRM/RLM, embeddings, or overrides by default. Do not add invisible controls merely to make a visual result appear correct.
- Keep code, commands, filenames, paths, and executable identifiers unchanged.

## 3. Numbers
- Preserve the original value and precision.
- Do not add grouping, change decimal separators, round, convert units, or switch numeral forms unless explicitly requested.
- Keep a number and its unit together when the platform supports it.
- Use a consistent style within one table or report.
- Date ambiguity: prefer `2026-12-18` or a named month. Confirm locale for `12/03/2026`.
- Negative financial values: retain the author’s convention or state it explicitly.

## 4. Mathematics
- Use inline math \(x^2+1\) for short expressions within sentences.
- Use display math for complex, important, or multi-line equations.
- Preserve every variable, operator, exponent, subscript, and delimiter.
- Use `aligned` for aligned multi-line equations, `cases` for piecewise functions, and `matrix`/`bmatrix`/`pmatrix` where appropriate.
- Treat syntax validation as a diagnostic only, not a proof of mathematical correctness.

## 5. LaTeX
- Use `\( ... \)` inline and `\[ ... \]` display unless a renderer or source format requires a documented alternative.
- Match `\begin{...}` and `\end{...}`, braces, brackets, and parentheses.
- Avoid unnecessary delimiters and unsupported custom macros.
- Do not assume every renderer supports every command. Check mobile, MathJax, KaTeX, Word, PDF, and copy/paste behavior.

## 6. Tables and documents
- Set direction per table, row, column, and cell where needed.
- Make code and URLs LTR. Right-align Arabic text and generally decimal-align or right-align numeric data.
- In Markdown, keep code in fenced blocks and use inline code only for short commands or identifiers.
- In HTML, use `dir` and `lang`; in DOCX, set paragraph/table direction in the document model, not as text-only controls.
- For PDF, preserve embedded fonts and shape Arabic correctly; report extraction and copy/paste limitations honestly.

## 7. Before returning work
- Re-read mixed paragraphs for punctuation, nested parentheses, and URLs.
- Run the relevant validator: `python scripts/check_bidi.py`, `check_math.py`, `check_numbers.py`, or `validate_documents.py`.
- Use tests to confirm behavior. Never claim that a checker proves mathematical meaning or visual rendering.
- Do not silently rewrite source values or executable code.

See `references/` for domain-specific guidance.

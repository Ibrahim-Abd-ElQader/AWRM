# Known limitations

- Regex-based LaTeX checks cannot parse arbitrary TeX macros or prove correctness.
- Bidi status is static; visual rendering depends on the renderer and font.
- Numeric checks cannot infer the intended locale or distinguish all date formats.
- DOCX structural validation is limited; paragraph and table direction require format-aware inspection.
- PDF validation cannot extract reliable semantics without a document-specific renderer and text-extraction tool.
- Platform support varies and changes independently of this repository.
- A successful validator run does not guarantee a correct visual result.

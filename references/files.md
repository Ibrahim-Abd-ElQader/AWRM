# DOCX, PDF, HTML, Markdown, and TXT

## DOCX
Set document, paragraph, and table direction in the DOCX structure. Use RTL font support and embedded fonts. Keep code and equations in appropriate LTR containers.

## PDF
PDF visual quality depends on shaping, embedded fonts, equation tooling, and extraction. Validate text extraction separately; visual correctness does not guarantee searchability or copy/paste correctness.

## HTML
Set `lang` and `dir` at document and relevant block levels:

```html
<p lang="ar" dir="rtl">القيمة في <bdi lang="en" dir="ltr">API</bdi> هي 25.</p>
<pre lang="en" dir="ltr"><code>print("أو English داخل تعليق")</code></pre>
```

Use `bdi` for unknown embedded direction. Avoid embedding bidi overrides in source text.

## Markdown
Most Markdown renderers use CSS and document direction inconsistently. Use fenced code blocks, tables, and explicit HTML only when the target supports it.

## TXT
Plain text cannot encode page-level direction. Preserve source text and use Unicode controls only when the receiving editor requires and supports them.

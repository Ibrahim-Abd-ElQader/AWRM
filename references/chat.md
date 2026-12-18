# Chat and conversational formatting

Use progressive, readable formatting rather than page-layout features unavailable in chat.

## Paragraph rules
- Detect whether the response is mainly Arabic or English.
- Set the sentence direction naturally; keep a short English term in place and isolate it visually when it would otherwise join Arabic text.
- Keep code and URLs in inline code or separate LTR paragraphs/blocks.
- Use Arabic punctuation for Arabic prose; use English punctuation consistently in English prose.

## Mixed examples
- `قيمة المتغير x تساوي 25 عند تطبيق المعادلة.`
- `احسب المتوسط الحسابي (Mean) للقيم التالية.`
- `التعقيد الزمني للخوارزمية هو \(O(n \log n)\).`
- `The probability of event A is 0.75.`

Do not add Unicode control characters in normal chat output unless a renderer demonstrably loses direction. Prefer semantic Markdown and HTML-capable platforms.

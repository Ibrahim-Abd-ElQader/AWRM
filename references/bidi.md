# Unicode bidirectional formatting

## Controls
- LRI U+2066 opens an LTR isolate.
- RLI U+2067 opens an RTL isolate.
- FSI U+2068 opens an isolate whose direction follows its first strong character.
- PDI U+2069 closes an isolate.
- LRE/RLE/LRO/RLO and PDF are legacy embedding/override controls and require care.
- LRM U+200E and RLM U+200F mark strong direction; prefer isolates.

## Use
- Wrap an English term in Arabic: `\u2066Mean\u2069`.
- Wrap Arabic text in a predominantly English context with RLI.
- Use FSI only when the fragment direction is genuinely unknown.
- Prefer HTML `dir` and `bdi` for browser documents.
- Avoid controls around ordinary text, and never add controls to executable code or URL source.

The bidi checker reports unbalanced controls and potentially malformed URLs. It does not rewrite text or simulate visual rendering.

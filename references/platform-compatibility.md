# Platform compatibility

This is a capability reference, not a guarantee of identical rendering.

| Platform | RTL/LTR | Math | Recommended strategy |
|---|---|---|---|
| ChatGPT | Usually chat rendering | Markdown or renderer support varies | Plain text plus standard LaTeX delimiters |
| Claude | Mixed text support varies | Markdown and renderer support varies | Short semantic fragments and isolated code |
| Google Antigravity | Repository instructions and editor preview | Depends on preview renderer | Use AGENTS.md and explicit Markdown/HTML |
| Cursor | VS Code editor and preview integration | Preview depends on extension | Keep code LTR and validate Markdown |
| GitHub Copilot | Repository context; chat preview varies | Markdown renderer support varies | Supply AGENTS.md and concise SKILL.md |
| VS Code | RTL editor rendering varies | Extensions or preview renderers | Fenced code and explicit document direction |
| Microsoft Word | Strong RTL paragraph and table controls | Native equation editor differs from LaTeX | Set DOCX direction and use Equation objects |
| Google Docs | RTL paragraph support | Equation support varies | Set paragraph direction and use the native equation UI |
| HTML browsers | Native dir and lang support | MathML or external MathJax/KaTeX | Set dir/lang/bdi and explicit renderer assets |
| Markdown renderers | Often CSS-dependent | MathJax/KaTeX external support | Document renderer requirements |
| PDF viewers | Depends on font shaping and PDF generation | Depends on equation conversion | Embedded fonts and extraction tests |

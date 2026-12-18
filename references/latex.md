# LaTeX, MathJax, and KaTeX

## Delimiters
- Inline: `\(...\)`.
- Display: `\[...\]`.
- Markdown may use `$...$` or `$$...$$` only when the renderer is known to support it.

## Environments
- `aligned` for aligned equations.
- `gathered` or `gather` for grouped equations without a common alignment point.
- `cases` for piecewise functions.
- `matrix`, `pmatrix`, `bmatrix`, or `Bmatrix` for matrices according to bracket style.
- `\tag{}` or the renderer's equation-number mechanism for references.

Examples:

```latex
\[
\begin{aligned}
f(x) &= x^2+3x+2,\\
f'(x) &= 2x+3.
\end{aligned}
\]

\[
g(x)=
\begin{cases}
x^2,&x\geq0,\\
-x,&x<0.
\end{cases}
\]
```

## Limitations
Static regex validation cannot parse arbitrary macros or prove correctness. MathJax, KaTeX, Word, PDF, and mobile rendering may differ in environments and copy/paste behavior.

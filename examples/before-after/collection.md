# Before/After collection

## 1. Arabic with English terminology
- Before: `استعملنموذجMachine Learning`.
- After: `استعمل نمط **Machine Learning** لتدريب النموذج.`
- Rule: Separate the term and preserve it.

## 2. Arabic with numbers
- Before: `السعر125.50دولار`.
- After: `السعر 125.50 USD.`
- Rule: Separate number and unit; preserve precision.

## 3. Currency
- Before: `-125.50ريال`.
- After: `-125.50 SAR`.
- Rule: Keep the sign and currency convention explicit.

## 4. Dates and percentages
- Before: `التاريخ 03/04/2026 والنمو 12%`.
- After: `التاريخ 2026-04-03، والنمو 12%.`
- Rule: Resolve numeric-date ambiguity and keep percent notation adjacent.

## 5. Inline mathematical expression
- Before: `إذا كان f(x)=x^2فاحسب f'(x)`.
- After: `إذا كان \(f(x)=x^2\)، فاحسب \(f'(x)\).`
- Rule: Isolate short expressions and add natural punctuation.

## 6. Complex LaTeX
- Before: `الحل هو x=(-b±sqrt(b^2-4ac))/(2a).`
- After: \(\displaystyle x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}\).
- Rule: Use grouping, fraction, radical, and display notation when needed.

## 7. Statistical formula
- Before: `المتوسط=sum xi/n`.
- After: \(\displaystyle \bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i\).
- Rule: Preserve symbols and summation structure.

## 8. Scientific notation
- Before: `العدد602200000000000000000000`
- After: \(6.022\times10^{23}\).
- Rule: Use scientific notation only when the source precision and context justify it.

## 9. Mathematical table
- Before: a table with values placed in mixed prose columns.
- After: separate `Metric`, \(x\), and `Unit` columns, with numeric cells aligned consistently.
- Rule: Cell direction follows content; values are not rounded.

## 10. Code inside Arabic
- Before: `استخدمامر print("مرحبا")`.
- After: `استخدم الأمر \`print("مرحبا")\`.`
- Rule: Keep executable code unchanged and LTR.

## 11. Mixed-direction document
- Before: Arabic prose immediately followed by a URL and code.
- After: separate the URL or code into an explicit LTR block or inline isolated fragment.
- Rule: Use block or isolate structure rather than invisible controls by default.

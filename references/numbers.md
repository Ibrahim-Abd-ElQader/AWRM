# Numerical formatting

## Core invariant
Preserve value, unit, precision, significant figures, and uncertainty unless the user explicitly requests conversion or rounding.

## Locale and separators
Do not silently change `1,234.50`, `1.234,50`, Arabic-Indic digits, or decimal conventions. State the locale or use a project-wide style.

## Categories
- Integers and decimals: preserve trailing zeros unless precision changes are requested.
- Scientific notation: keep the coefficient and exponent unchanged, for example \(6.022\times10^{23}\).
- Fractions: prefer \(\frac{a}{b}\) in display math and readable `a/b` only in plain text.
- Ratios: `2:1` or `2 to 1`; avoid a textual ratio that is ambiguous with a date.
- Intervals: \([a,b]\), \((a,b)\), \([a,b)\), or \((a,b]\); state inclusivity.
- Approximation: \(\approx\), not a hyphen or repeated equals.
- Uncertainty: \(12.50\pm0.03\), or \(12.50(3)\) only when the local convention is known.
- Percentages: keep the sign adjacent to the number, such as `25%`; distinguish percentage change from percentage points.

## Dates and time
Use `YYYY-MM-DD` for machine-readable dates. Use an explicit named month for human-readable international documents. Preserve timezone and time range notation.

## Currency
Keep the original amount, currency code or symbol, and placement convention. For example, `125.50 USD`, `USD 125.50`, or `$125.50` should not be mixed unintentionally.

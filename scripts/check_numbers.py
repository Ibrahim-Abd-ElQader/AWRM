#!/usr/bin/python3
"""Conservative numerical-format consistency diagnostics."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Diagnostic:
    line: int
    column: int
    severity: str
    code: str
    message: str


DECIMAL_DOT = re.compile(r"(?<![\w])[-+]?\d+\.\d+(?![\w])")
DECIMAL_COMMA = re.compile(r"(?<![\w])[-+]?\d+,\d{1,2}(?![\w])")
DATE_DMY = re.compile(r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b")
UNIT = re.compile(
    r"(?<![\w])[-+]?(?:\d+(?:[.,]\d+)?)"
    r"(?P<space>\s*)(?P<unit>°C|ms|min|km|cm|mm|kg|g|m|s|h|TB|GB|MB|kPa|MPa|Pa|kW|W|kJ|J|K)\b"
)
CURRENCY = re.compile(
    r"(?:[$€£¥]\s*[-+]?\d+(?:[.,]\d+)?|"
    r"[-+]?\d+(?:[.,]\d+)?\s*(?:USD|EUR|GBP|SAR|EGP)\b)"
)


def _mask_code_and_urls(text: str) -> str:
    parts: list[str] = []
    fence_marker: tuple[str, int] | None = None
    for line in text.splitlines(keepends=True):
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_marker is not None:
            parts.append("".join("\n" if char == "\n" else " " for char in line))
            if fence_match and fence_match.group(1)[0] == fence_marker[0] and len(fence_match.group(1)) >= fence_marker[1]:
                fence_marker = None
            continue
        if fence_match:
            fence_marker = (fence_match.group(1)[0], len(fence_match.group(1)))
            parts.append("".join("\n" if char == "\n" else " " for char in line))
            continue
        line = re.sub(r"`+[^`]*`+", lambda match: " " * len(match.group(0)), line)
        line = re.sub(r"https?://[^\s]+", lambda match: " " * len(match.group(0)), line)
        parts.append(line)
    return "".join(parts)


def check_numbers(text: str) -> list[Diagnostic]:
    found: list[Diagnostic] = []
    source = _mask_code_and_urls(text)
    dot_count = len(DECIMAL_DOT.findall(source))
    comma_count = len(DECIMAL_COMMA.findall(source))
    if dot_count and comma_count:
        found.append(Diagnostic(1, 1, "warning", "MIXED_DECIMAL_SEPARATORS",
                                "Both dot and comma decimal forms occur; confirm locale intent"))
    unit_styles: dict[str, set[bool]] = {}
    unit_locations: dict[str, list[tuple[int, int, bool]]] = {}
    for line_no, line in enumerate(source.splitlines(), 1):
        for match in re.finditer(r"(?<!\w)\d+(?:[.,]\d+)?\s+(?:%|٪)", line):
            found.append(Diagnostic(line_no, match.start() + 1, "warning", "SPACED_PERCENT",
                                    "Percentage sign is separated from the number"))
        for match in DATE_DMY.finditer(line):
            found.append(Diagnostic(line_no, match.start() + 1, "warning", "AMBIGUOUS_DATE",
                                    "Numeric date may be ambiguous; use ISO 8601 or an explicit month"))
        for match in UNIT.finditer(line):
            unit = match.group("unit")
            has_space = bool(match.group("space"))
            unit_styles.setdefault(unit, set()).add(has_space)
            unit_locations.setdefault(unit, []).append((line_no, match.start() + 1, has_space))
            if not has_space and unit != "°C":
                found.append(Diagnostic(line_no, match.start() + 1, "warning", "MISSING_UNIT_SPACE",
                                        f"Separate the value and SI unit {unit} with a space"))
        for match in CURRENCY.finditer(line):
            found.append(Diagnostic(line_no, match.start() + 1, "warning", "CURRENCY_CHECK",
                                    "Confirm currency placement and decimal convention"))
    for unit, styles in unit_styles.items():
        if len(styles) > 1:
            for line_no, column, _ in unit_locations[unit]:
                found.append(Diagnostic(line_no, column, "warning", "INCONSISTENT_UNIT_SPACING",
                                        f"Spacing before {unit} is inconsistent in this document"))
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)
    rows: list[tuple[Path, Diagnostic]] = []
    for path in args.paths:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            print(f"{path}: error: {exc}", file=sys.stderr)
            return 2
        rows.extend((path, item) for item in check_numbers(text))
    if args.format == "json":
        print(json.dumps([{"path": str(p), "line": d.line, "column": d.column,
                           "severity": d.severity, "code": d.code, "message": d.message}
                          for p, d in rows], ensure_ascii=False))
    else:
        if not rows:
            print("No suspicious numerical formatting found.")
        for path, d in rows:
            print(f"{path}:{d.line}:{d.column}: {d.severity}: {d.code}: {d.message}")
    return 1 if any(d.severity == "error" for _, d in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())

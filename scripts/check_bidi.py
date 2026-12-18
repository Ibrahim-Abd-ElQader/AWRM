#!/usr/bin/env python3
"""Static bidirectional-text diagnostics. It never rewrites input."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

CONTROLS = {
    "\u200e": ("LRM", "left-to-right mark"),
    "\u200f": ("RLM", "right-to-left mark"),
    "\u202a": ("LRE", "left-to-right embedding"),
    "\u202b": ("RLE", "right-to-left embedding"),
    "\u202c": ("PDF", "pop directional formatting"),
    "\u202d": ("LRO", "left-to-right override"),
    "\u202e": ("RLO", "right-to-left override"),
    "\u2066": ("LRI", "left-to-right isolate"),
    "\u2067": ("RLI", "right-to-left isolate"),
    "\u2068": ("FSI", "first strong isolate"),
    "\u2069": ("PDI", "pop directional isolate"),
}


@dataclass(frozen=True)
class Diagnostic:
    line: int
    column: int
    severity: str
    code: str
    message: str


def check_bidi(text: str) -> list[Diagnostic]:
    found: list[Diagnostic] = []
    isolate_stack: list[tuple[str, int, int]] = []
    format_stack: list[tuple[str, int, int]] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        for col, char in enumerate(line, 1):
            if char in CONTROLS:
                name, _ = CONTROLS[char]
                if name in {"LRI", "RLI", "FSI"}:
                    isolate_stack.append((name, line_no, col))
                elif name == "PDI":
                    if isolate_stack:
                        isolate_stack.pop()
                    else:
                        found.append(Diagnostic(line_no, col, "error", "ORPHAN_PDI",
                                                "PDI has no matching directional isolate"))
                elif name in {"LRE", "RLE", "LRO", "RLO"}:
                    format_stack.append((name, line_no, col))
                elif name == "PDF":
                    if format_stack:
                        format_stack.pop()
                    else:
                        found.append(Diagnostic(line_no, col, "error", "ORPHAN_PDF",
                                                "PDF has no matching directional embedding/override"))
                elif name in {"LRM", "RLM"}:
                    found.append(Diagnostic(line_no, col, "warning", "UNEXPECTED_MARK",
                                            f"{name} is a strong-formatting mark; prefer an isolate"))
        for match in re.finditer(r"https?://[^\s]+", line):
            url = match.group(0).rstrip(".,;:!?)]}")
            try:
                parsed = urlsplit(url)
                if not parsed.netloc:
                    raise ValueError
            except ValueError:
                found.append(Diagnostic(line_no, match.start(0) + 1, "warning",
                                        "SUSPICIOUS_URL", "URL may be malformed or visually reordered"))
    for name, line_no, col in isolate_stack:
        found.append(Diagnostic(line_no, col, "error", "UNBALANCED_ISOLATE",
                                f"{name} has no matching PDI"))
    for name, line_no, col in format_stack:
        found.append(Diagnostic(line_no, col, "error", "UNBALANCED_FORMAT",
                                f"{name} has no matching PDF"))
    return sorted(found, key=lambda d: (d.line, d.column))


def read_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(path)
    if not path.is_file():
        raise ValueError(f"Not a regular file: {path}")
    return path.read_text(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check bidirectional Unicode formatting")
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)
    diagnostics: list[tuple[Path, Diagnostic]] = []
    for path in args.paths:
        try:
            text = read_text(path)
            for item in check_bidi(text):
                diagnostics.append((path, item))
        except (OSError, UnicodeDecodeError, ValueError) as exc:
            print(f"{path}: error: {exc}", file=sys.stderr)
            return 2
    if args.format == "json":
        import json
        print(json.dumps([
            {"path": str(path), "line": d.line, "column": d.column,
             "severity": d.severity, "code": d.code, "message": d.message}
            for path, d in diagnostics
        ], ensure_ascii=False))
    else:
        if not diagnostics:
            print("No bidirectional issues found.")
        for path, d in diagnostics:
            print(f"{path}:{d.line}:{d.column}: {d.severity}: {d.code}: {d.message}")
    return 1 if any(d.severity == "error" for _, d in diagnostics) else 0


if __name__ == "__main__":
    raise SystemExit(main())

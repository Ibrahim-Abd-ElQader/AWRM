#!/usr/bin/env python3
"""Conservative LaTeX and math-delimiter diagnostics."""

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


MATH_DELIMITER = re.compile(r"(?<!\\)(\\\[|\\\]|\\\(|\\\)|\$\$)")
ENVIRONMENT = re.compile(r"\\(begin|end)\{([A-Za-z*]+)\}")
PAIRS = {"(": ")", "[": "]", "{": "}"}


def _mask_markdown_code(text: str) -> str:
    """Replace Markdown code with spaces while preserving offsets and lines."""
    masked: list[str] = []
    fence: tuple[str, int] | None = None
    for line in text.splitlines(keepends=True):
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence is not None:
            masked.append("".join("\n" if char == "\n" else " " for char in line))
            if fence_match and fence_match.group(1)[0] == fence[0] and len(fence_match.group(1)) >= fence[1]:
                fence = None
            continue
        if fence_match:
            fence = (fence_match.group(1)[0], len(fence_match.group(1)))
            masked.append("".join("\n" if char == "\n" else " " for char in line))
            continue
        masked.append(re.sub(
            r"(`+)(.*?)\1",
            lambda match: "".join("\n" if char == "\n" else " " for char in match.group(0)),
            line,
        ))
    return "".join(masked)


def _line_column(text: str, offset: int) -> tuple[int, int]:
    line = text.count("\n", 0, offset) + 1
    last_newline = text.rfind("\n", 0, offset)
    return line, offset - last_newline


def _check_math_grouping(expression: str, offset: int, source: str) -> list[Diagnostic]:
    found: list[Diagnostic] = []
    stack: list[tuple[str, int]] = []
    escaped = False
    for index, char in enumerate(expression):
        if char == "\\":
            escaped = not escaped
            continue
        if escaped:
            escaped = False
            continue
        if char in PAIRS:
            stack.append((char, index))
        elif char in PAIRS.values():
            is_interval_end = (
                bool(stack)
                and (stack[-1][0], char) in {("[", ")"), ("(", "]")}
                and "," in expression[stack[-1][1] + 1:index]
            )
            if is_interval_end:
                stack.pop()
            elif not stack or PAIRS[stack[-1][0]] != char:
                line, column = _line_column(source, offset + index)
                found.append(Diagnostic(line, column, "warning", "NESTING_MISMATCH",
                                        f"Unexpected closing delimiter {char} in math"))
            else:
                stack.pop()
    for char, index in stack:
        line, column = _line_column(source, offset + index)
        found.append(Diagnostic(line, column, "warning", "UNCLOSED_DELIMITER",
                                f"Unclosed delimiter {char} in math"))
    return found


def check_math(text: str) -> list[Diagnostic]:
    found: list[Diagnostic] = []
    source = _mask_markdown_code(text)
    active: tuple[str, int] | None = None
    math_regions: list[tuple[int, int]] = []
    closing = {r"\(": r"\)", r"\[": r"\]", "$$": "$$"}
    for match in MATH_DELIMITER.finditer(source):
        token = match.group(0)
        if active is None:
            if token in {r"\)", r"\]", "$$"}:
                line, column = _line_column(text, match.start())
                found.append(Diagnostic(line, column, "error", "ORPHAN_DELIMITER",
                                        f"Closing math delimiter {token} has no opening delimiter"))
            else:
                active = (token, match.end())
            continue
        opener, body_start = active
        if token == closing[opener]:
            math_regions.append((body_start, match.start()))
            active = None
        elif token in {r"\(", r"\["} or (token == "$$" and opener != "$$"):
            line, column = _line_column(text, match.start())
            found.append(Diagnostic(line, column, "error", "NESTED_DELIMITER",
                                    f"Math delimiter {token} opened before {opener} was closed"))
    if active is not None:
        opener, _ = active
        line, column = _line_column(text, source.find(opener))
        found.append(Diagnostic(line, column, "error", "UNBALANCED_DELIMITER",
                                f"Math delimiter {opener} has no matching {closing[opener]}"))

    for start, end in math_regions:
        found.extend(_check_math_grouping(source[start:end], start, text))
        environment_stack: list[tuple[str, int]] = []
        for match in ENVIRONMENT.finditer(source, start, end):
            action, name = match.groups()
            if action == "begin":
                environment_stack.append((name, match.start()))
            elif not environment_stack or environment_stack[-1][0] != name:
                line, column = _line_column(text, match.start())
                found.append(Diagnostic(line, column, "error", "ENVIRONMENT_MISMATCH",
                                        f"Unexpected \\end{{{name}}}"))
            else:
                environment_stack.pop()
        for name, position in environment_stack:
            line, column = _line_column(text, position)
            found.append(Diagnostic(line, column, "error", "ENVIRONMENT_MISMATCH",
                                    f"Environment {name} has no matching \\end"))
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
        rows.extend((path, item) for item in check_math(text))
    if args.format == "json":
        print(json.dumps([{"path": str(p), "line": d.line, "column": d.column,
                           "severity": d.severity, "code": d.code, "message": d.message}
                          for p, d in rows], ensure_ascii=False))
    else:
        if not rows:
            print("No suspicious mathematical syntax found.")
        for path, d in rows:
            print(f"{path}:{d.line}:{d.column}: {d.severity}: {d.code}: {d.message}")
    return 1 if any(d.severity == "error" for _, d in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())

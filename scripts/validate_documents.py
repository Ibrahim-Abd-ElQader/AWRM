#!/usr/bin/python3
"""Safe structural validation for Markdown, HTML, TXT, DOCX, and PDF inputs."""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path


@dataclass(frozen=True)
class Diagnostic:
    line: int
    severity: str
    code: str
    message: str


def validate_markdown(text: str) -> list[Diagnostic]:
    found: list[Diagnostic] = []
    fence: tuple[str, int, int] | None = None
    for line_no, line in enumerate(text.splitlines(), 1):
        fence_match = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if fence is not None:
            if (fence_match and fence_match.group(1)[0] == fence[0]
                    and len(fence_match.group(1)) >= fence[1]
                    and not fence_match.group(2).strip()):
                fence = None
            continue
        if fence_match:
            fence = (fence_match.group(1)[0], len(fence_match.group(1)), line_no)
            continue
        if line.startswith("#") and not re.match(r"^#{1,6}\s+\S", line):
            found.append(Diagnostic(line_no, "error", "BAD_HEADING", "Heading is missing a space or title"))
    if fence:
        found.append(Diagnostic(fence[2], "error", "UNBALANCED_FENCE", "Code fence is not closed"))
    return found


def validate_markdown_links(path: Path, text: str) -> list[Diagnostic]:
    found: list[Diagnostic] = []
    root = path.resolve().parent
    while root != root.parent:
        if (root / ".git").exists():
            break
        root = root.parent
    fence_marker: tuple[str, int] | None = None
    for line_no, line in enumerate(text.splitlines(), 1):
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_marker is not None:
            if fence_match and fence_match.group(1)[0] == fence_marker[0] and len(fence_match.group(1)) >= fence_marker[1]:
                fence_marker = None
            continue
        if fence_match:
            fence_marker = (fence_match.group(1)[0], len(fence_match.group(1)))
            continue
        searchable = re.sub(r"`+[^`]*`+", lambda match: " " * len(match.group(0)), line)
        for match in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+['\"].*['\"])?\)", searchable):
            target = match.group(1).strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            candidate = (path.parent / target_path).resolve()
            try:
                candidate.relative_to(root)
            except ValueError:
                found.append(Diagnostic(line_no, "warning", "LOCAL_LINK_ESCAPE",
                                        f"Local Markdown link leaves the repository: {target_path}"))
                continue
            if not candidate.exists():
                found.append(Diagnostic(line_no, "warning", "BROKEN_LOCAL_LINK",
                                        f"Local Markdown link target does not exist: {target_path}"))
    return found


class _HTMLDirectionParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.diagnostics: list[Diagnostic] = []
        self.root_attrs: dict[str, str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key.lower(): value or "" for key, value in attrs}
        line, _ = self.getpos()
        if tag.lower() == "html" and self.root_attrs is None:
            self.root_attrs = values
        if "dir" in values and values["dir"].lower() not in {"rtl", "ltr", "auto"}:
            self.diagnostics.append(Diagnostic(
                line, "warning", "INVALID_DIR", "dir attribute must be rtl, ltr, or auto"
            ))


def validate_html(text: str) -> list[Diagnostic]:
    parser = _HTMLDirectionParser()
    parser.feed(text)
    if parser.root_attrs is not None:
        for attribute in ("lang", "dir"):
            if not parser.root_attrs.get(attribute):
                parser.diagnostics.append(Diagnostic(
                    1, "warning", "HTML_METADATA", f"Root html element lacks {attribute}"
                ))
    return parser.diagnostics


def validate_docx(path: Path) -> list[Diagnostic]:
    found: list[Diagnostic] = []
    try:
        with zipfile.ZipFile(path) as archive:
            names = set(archive.namelist())
            required = {"[Content_Types].xml", "word/document.xml"}
            missing = required - names
            if missing:
                found.append(Diagnostic(1, "error", "INVALID_DOCX", f"Missing DOCX parts: {', '.join(sorted(missing))}"))
    except (zipfile.BadZipFile, OSError) as exc:
        found.append(Diagnostic(1, "error", "INVALID_DOCX", f"Cannot read DOCX archive: {exc}"))
    return found


def validate_document(path: Path) -> list[Diagnostic]:
    suffix = path.suffix.lower()
    if suffix == ".docx":
        return validate_docx(path)
    if suffix == ".pdf":
        if not path.is_file():
            return [Diagnostic(1, "error", "FILE_ERROR", "File not found")]
        return [Diagnostic(1, "warning", "PDF_EXTRACTION",
                           "PDF requires renderer-specific extraction/layout checks; no rewrite performed")]
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [Diagnostic(1, "error", "FILE_ERROR", str(exc))]
    if suffix in {".html", ".htm"}:
        return validate_html(text)
    if suffix in {".md", ".markdown"}:
        return validate_markdown(text) + validate_markdown_links(path, text)
    if suffix in {".txt"}:
        return []
    return [Diagnostic(1, "warning", "UNKNOWN_FORMAT", f"Unsupported document type: {suffix or '(none)'}")]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)
    rows: list[tuple[Path, Diagnostic]] = []
    for path in args.paths:
        rows.extend((path, item) for item in validate_document(path))
    if args.format == "json":
        print(json.dumps([{"path": str(p), "line": d.line, "severity": d.severity,
                           "code": d.code, "message": d.message} for p, d in rows], ensure_ascii=False))
    else:
        if not rows:
            print("Document structure passed basic validation.")
        for path, d in rows:
            print(f"{path}:{d.line}: {d.severity}: {d.code}: {d.message}")
    return 1 if any(d.severity == "error" for _, d in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())

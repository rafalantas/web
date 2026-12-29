#!/usr/bin/env python3
"""Dependency-free structural checks for the static portfolio."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.references = []
        self.anchors = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        element_id = attrs.get("id")
        if element_id:
            if element_id in self.ids:
                errors.append(f"Duplicate id: {element_id}")
            self.ids.add(element_id)
        for key in ("src", "href"):
            value = attrs.get(key, "")
            if value and not value.startswith(("#", "http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
                self.references.append(value.split("#", 1)[0])
        href = attrs.get("href", "")
        if href.startswith("#"):
            self.anchors.append(href[1:])

parser = SiteParser()
parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))
parser.close()

for ref in parser.references:
    if ref and not (ROOT / ref).is_file():
        errors.append(f"Missing local reference: {ref}")
for anchor in parser.anchors:
    if anchor and anchor not in parser.ids:
        errors.append(f"Missing in-page target: #{anchor}")

css = (ROOT / "css/portfolio-v2.css").read_text(encoding="utf-8")
for opening, closing, label in (("{", "}", "CSS braces"), ("(", ")", "CSS parentheses")):
    depth = 0
    for char in css:
        if char == opening:
            depth += 1
        elif char == closing:
            depth -= 1
        if depth < 0:
            errors.append(f"Unbalanced {label}: unexpected {closing}")
            break
    if depth != 0:
        errors.append(f"Unbalanced {label}: final depth {depth}")

if errors:
    print("\n".join(f"ERROR: {item}" for item in errors))
    sys.exit(1)
print(f"OK: {len(parser.ids)} unique IDs, {len(parser.references)} local references, {len(parser.anchors)} in-page anchors, CSS delimiters balanced.")

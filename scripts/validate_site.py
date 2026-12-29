#!/usr/bin/env python3
"""Dependency-free quality checks for the static portfolio."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}

class PortfolioParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = set()
        self.references = []
        self.fragments = []
        self.headings = []
        self.images = 0
        self.nav_labels = []
        self.main_count = 0
        self.h1_count = 0
        self.title = False
        self.lang = None
        self.charset_seen = False
        self.charset_position = None
        self.description = False
        self.canonical = False
        self.og_image = False
        self.json_ld = []
        self.in_json_ld = False
        self.json_ld_buffer = []
        self.external_blank_links = 0

    def handle_starttag(self, tag, raw_attrs):
        attrs = dict(raw_attrs)
        element_id = attrs.get("id")
        if element_id:
            if element_id in self.ids:
                ERRORS.append(f"Duplicate id: {element_id}")
            self.ids.add(element_id)
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "meta":
            if attrs.get("charset"):
                self.charset_seen = True
                self.charset_position = self.getpos()[1]
            if attrs.get("name") == "description" and attrs.get("content"):
                self.description = True
            if attrs.get("property") == "og:image" and attrs.get("content", "").startswith("https://"):
                self.og_image = True
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = bool(attrs.get("href"))
        if tag == "title":
            self.title = True
        if tag == "main":
            self.main_count += 1
        if tag == "h1":
            self.h1_count += 1
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings.append(int(tag[1]))
        if tag == "nav":
            self.nav_labels.append(attrs.get("aria-label", ""))
        if tag == "img":
            self.images += 1
            if "alt" not in attrs:
                ERRORS.append("Image is missing an alt attribute.")
        if tag == "a":
            href = attrs.get("href", "")
            if href.startswith("#"):
                self.fragments.append(href[1:])
            if attrs.get("target") == "_blank":
                rel = set(attrs.get("rel", "").lower().split())
                if not {"noopener", "noreferrer"}.issubset(rel):
                    ERRORS.append(f"External new-tab link lacks safe rel values: {href}")
        for key in ("src", "href"):
            value = attrs.get(key, "")
            if value and not value.startswith(("#", "http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
                parsed = urlsplit(value)
                if parsed.path:
                    self.references.append(parsed.path)
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.in_json_ld = True
            self.json_ld_buffer = []
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "script" and self.in_json_ld:
            raw = "".join(self.json_ld_buffer).strip()
            try:
                self.json_ld.append(json.loads(raw))
            except json.JSONDecodeError as exc:
                ERRORS.append(f"Invalid JSON-LD: {exc}")
            self.in_json_ld = False
        if tag in self.stack:
            if self.stack[-1] != tag:
                ERRORS.append(f"Unbalanced HTML: expected </{self.stack[-1]}> before </{tag}>.")
                self.stack = self.stack[:len(self.stack) - 1 - self.stack[::-1].index(tag)]
            else:
                self.stack.pop()
        else:
            ERRORS.append(f"Unexpected closing tag: </{tag}>.")

    def handle_data(self, data):
        if self.in_json_ld:
            self.json_ld_buffer.append(data)

source = (ROOT / "index.html").read_text(encoding="utf-8")
parser = PortfolioParser()
parser.feed(source)
parser.close()

if parser.lang != "en":
    ERRORS.append("The root html element must declare lang=\"en\".")
if not parser.charset_seen or parser.charset_position is None or parser.charset_position > 120:
    ERRORS.append("UTF-8 charset declaration must appear near the start of the document.")
if not parser.title:
    ERRORS.append("Document title is missing.")
if not parser.description:
    ERRORS.append("Meta description is missing.")
if not parser.canonical:
    ERRORS.append("Canonical URL is missing.")
if not parser.og_image:
    ERRORS.append("A secure Open Graph image URL is missing.")
if parser.main_count != 1:
    ERRORS.append(f"Expected exactly one main landmark, found {parser.main_count}.")
if parser.h1_count != 1:
    ERRORS.append(f"Expected exactly one h1, found {parser.h1_count}.")
if not parser.nav_labels or any(not label for label in parser.nav_labels):
    ERRORS.append("Every navigation landmark must have an accessible name.")
if parser.stack:
    ERRORS.append("Unclosed HTML elements: " + ", ".join(parser.stack[-8:]))

for reference in parser.references:
    target = (ROOT / reference).resolve()
    if ROOT not in target.parents and target != ROOT:
        ERRORS.append(f"Local reference escapes the repository: {reference}")
    elif not target.is_file():
        ERRORS.append(f"Missing local reference: {reference}")
for fragment in parser.fragments:
    if fragment and fragment not in parser.ids:
        ERRORS.append(f"Missing in-page target: #{fragment}")

if not any(item.get("@type") == "Person" for item in parser.json_ld if isinstance(item, dict)):
    ERRORS.append("Schema.org Person structured data is missing or invalid.")

css = (ROOT / "css/site.css").read_text(encoding="utf-8")
for opening, closing, label in (("{", "}", "CSS braces"), ("(", ")", "CSS parentheses")):
    depth = 0
    for char in css:
        if char == opening:
            depth += 1
        elif char == closing:
            depth -= 1
        if depth < 0:
            ERRORS.append(f"Unbalanced {label}: unexpected {closing}.")
            break
    if depth:
        ERRORS.append(f"Unbalanced {label}: final depth {depth}.")

js = (ROOT / "js/site.js").read_text(encoding="utf-8")
if "prefers-reduced-motion" not in js:
    ERRORS.append("JavaScript must respect the reduced-motion preference.")
headers = (ROOT / "_headers").read_text(encoding="utf-8")
for header in ("X-Content-Type-Options", "Referrer-Policy", "X-Frame-Options", "Permissions-Policy"):
    if header not in headers:
        ERRORS.append(f"Missing security response header: {header}.")

if ERRORS:
    print("\n".join(f"ERROR: {item}" for item in ERRORS))
    sys.exit(1)
print(f"OK: {len(parser.ids)} unique IDs, {len(parser.references)} local references, "
      f"{len(parser.fragments)} in-page links, {parser.images} images, "
      f"{len(parser.json_ld)} JSON-LD blocks; HTML structure, CSS and security headers checked.")

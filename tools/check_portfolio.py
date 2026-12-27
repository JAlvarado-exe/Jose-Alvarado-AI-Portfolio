#!/usr/bin/env python3
"""Offline quality/privacy preflight for the portfolio's static text files.

Intentionally dependency-free; not a general Markdown parser, a full secret
scanner, or a substitute for reviewing the exact candidate before publication.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import html
from html.parser import HTMLParser
import ipaddress
import math
import os
from pathlib import Path, PurePosixPath
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

MAX_BYTES = 2_000_000
# Sole binary exception: exact separately reviewed static social card.
# Any replacement requires separate visual/privacy review and a new digest.
APPROVED_PNG = "docs/assets/social-preview.png"
APPROVED_PNG_SHA256 = "2d059f87a422b56f424b838f6ec8d8b026d0057891ad417abc3d65b3e9d2bc4c"
PNG_SIGNATURE = bytes.fromhex("89504e470d0a1a0a")
TEXT_SUFFIXES = {".md", ".svg", ".txt", ".py", ".yaml", ".yml", ".json",
                 ".toml", ".css", ".html", ".js", ".csv", ".xml", ".ini"}
TEXT_NAMES = {".gitignore", ".gitattributes", ".editorconfig", "license", "notice", "cname"}
SENSITIVE_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".jks", ".kdbx", ".sqlite", ".db"}
SENSITIVE_NAMES = {"credentials.json", "secrets.json", "id_rsa", "id_ed25519"}
TOKEN_RULES = {
    "PRIVATE_KEY": re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----"),
    "GITHUB_TOKEN": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,255}|github_pat_[A-Za-z0-9_]{50,255})\b"),
    "AWS_KEY_ID": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "SLACK_TOKEN": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b"),
    "MODEL_API_TOKEN": re.compile(r"\bsk-(?:proj-|ant-api\d+-)?[A-Za-z0-9_-]{24,}\b"),
    "HOSTED_MODEL_TOKEN": re.compile(r"\bhf_[A-Za-z0-9]{25,}\b"),
    "GITLAB_TOKEN": re.compile(r"\bglpat-[A-Za-z0-9_-]{20,}\b"),
    "PACKAGE_REGISTRY_TOKEN": re.compile(r"\bnpm_[A-Za-z0-9]{30,}\b"),
    "PAYMENT_API_TOKEN": re.compile(r"\b(?:sk_live_|rk_live_|whsec_)[A-Za-z0-9]{20,}\b"),
    "BEARER_CREDENTIAL": re.compile(r"(?i)\bauthorization\s*:\s*bearer\s+[A-Za-z0-9._~+/=-]{20,}"),
    "EMAIL_ADDRESS_REVIEW": re.compile(r"(?i)\b[A-Z0-9.!#$%&'*+/=?^_`{|}~-]+@([A-Z0-9-]+(?:\.[A-Z0-9-]+)+)\b"),
    "GOOGLE_API_KEY": re.compile(r"\bAIza[A-Za-z0-9_-]{35}\b"),
    "JWT": re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b"),
    "SENSITIVE_URL_QUERY": re.compile(r"[?&](?:api[_-]?key|access[_-]?token|client[_-]?secret|password)=[^&\s#<>]{8,}", re.I),
    "URL_CREDENTIAL": re.compile(r"[a-z][a-z0-9+.-]*://[^\s:/@]+:[^\s/@]+@", re.I),
    "UNQUOTED_SECRET_ASSIGNMENT": re.compile(r"(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\b\s*=\s*([A-Za-z0-9._~+/!?@#%&=-]{12,})"),
    "QUOTED_SECRET_ASSIGNMENT": re.compile(
        r"""(?ix)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\b
            ["']?\s*[:=]\s*(["'])([^\s"'<>]{8,})\1"""),
    # Local filesystem paths are often copied from internal projects.
    "LOCAL_PATH": re.compile(r"(?i)(?:[A-Z]:\\(?:Users|Documents and Settings)\\[^\s<>\"']+|/(?:home|Users|workspace/scratch)/[^\s<>\"']+)"),
}
PLACEHOLDERS = {"your-api-key", "your-token", "your-password", "replace-me", "changeme",
                "placeholder", "example-value", "test-password", "dummy-token"}
UK_WORDS = {
    "behaviour": "behavior", "behaviours": "behaviors", "behavioural": "behavioral",
    "colour": "color", "colours": "colors", "organisation": "organization",
    "organisations": "organizations", "organisational": "organizational",
    "organise": "organize", "organising": "organizing", "organised": "organized",
    "optimise": "optimize", "optimising": "optimizing", "optimised": "optimized",
    "optimisation": "optimization", "prioritise": "prioritize", "prioritising": "prioritizing",
    "prioritised": "prioritized", "summarise": "summarize", "summarising": "summarizing",
    "summarised": "summarized", "anonymise": "anonymize", "anonymised": "anonymized",
    "anonymisation": "anonymization", "standardise": "standardize",
    "standardised": "standardized", "standardisation": "standardization",
    "analyse": "analyze", "analysed": "analyzed", "analysing": "analyzing",
}
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)\s*$")
REFERENCE = re.compile(r"^ {0,3}\[([^\]]+)\]:\s*(.*)$")
# This subset supports inline links (including nested parenthesized paths),
# full/collapsed reference links, and angle-bracket HTTPS autolinks.
DEST = r'(?:<([^>]+)>|((?:\\.|[^\s()\\]|\([^()]*\))+))'
INLINE_LINK = re.compile(r'(!?)\[((?:\\.|[^\]\\])*)\]\(\s*' + DEST +
                         r'(?:\s+["\'][^"\']*["\'])?\s*\)')
REF_LINK = re.compile(r"(!?)\[([^\]]*)\]\[([^\]]*)\]")
AUTOLINK = re.compile(r"<((?:[a-z][a-z0-9+.-]*:|//)[^ >]+)>", re.I)
BARE_URL = re.compile(r"(?<![\w/])https?://[^\s<>\]\[\"']+", re.I)
SHORTCUT_REF = re.compile(r"(!?)\[([^\]]+)\]")
RAW_HTML = re.compile(r"<!--|<\/?[A-Za-z][A-Za-z0-9:-]*(?:\s[^>]*|/?)>")
TABLE_SEPARATOR = re.compile(r"^:?-{3,}:?$")
SCHEMES = {"https"}
SITE_BASE = "https://jalvarado-exe.github.io/Jose-Alvarado-AI-Portfolio/"
# The owner-selected public address, if any, is allowed only in explicit
# human-facing surfaces. A new address or destination requires owner review.
CONTACT_EMAIL = "jomaalvarado1404" + "@" + "gmail.com"
CONTACT_LINKEDIN = "https://linkedin.com/in/jalvarado-profile"
CONTACT_PATHS = {"README.md", "README.es.md",
                 "00-start-here/executive-brief.md",
                 "00-start-here/executive-brief.es.md",
                 "docs/index.html", "docs/one-pager.html",
                 "docs/es/index.html", "docs/es/one-pager.html"}
CONTACT_MARKER = re.compile("CONTACT_" + "(?:(?:EMAIL|LINKEDIN)_)?PENDING", re.I)
SVG_NS = "http://www.w3.org/2000/svg"
SVG_TAGS = {"svg", "g", "title", "desc", "rect", "circle", "ellipse", "line",
            "polyline", "polygon", "path", "text", "tspan"}
SVG_ATTRS = {"id", "role", "aria-labelledby", "viewBox", "width", "height", "x", "y",
             "x1", "x2", "y1", "y2", "cx", "cy", "r", "rx", "ry", "points", "d",
             "dx", "dy", "fill", "stroke", "stroke-width", "stroke-linecap",
             "stroke-linejoin", "stroke-dasharray", "font-size", "font-family",
             "font-weight", "font-style", "text-anchor", "letter-spacing", "transform",
             "opacity", "fill-opacity", "stroke-opacity"}
COLOR = re.compile(r"^(?:#[0-9a-fA-F]{3}|#[0-9a-fA-F]{6}|none)$")


@dataclass(frozen=True)
class Finding:
    category: str
    path: str
    line: int = 0


def file_inventory(root: Path):
    files, findings = [], []
    def handle_error(error):
        try:
            relative = Path(error.filename).relative_to(root).as_posix()
        except (TypeError, ValueError):
            relative = "<candidate>"
        findings.append(Finding("UNREADABLE_DIRECTORY", relative))
    for here, dirs, names in os.walk(root, followlinks=False, onerror=handle_error):
        directory = Path(here)
        dirs[:] = sorted(d for d in dirs if not (directory == root and d == ".git"))
        for name in list(dirs):
            child = directory / name
            if child.is_symlink() or name == ".git":
                findings.append(Finding("UNSAFE_ENTRY", child.relative_to(root).as_posix()))
                dirs.remove(name)
        for name in sorted(names):
            child = directory / name
            rel = child.relative_to(root).as_posix()
            if child.is_symlink() or not child.is_file():
                findings.append(Finding("UNSAFE_ENTRY", rel))
                continue
            lower_name = child.name.lower()
            if (lower_name == ".env" or lower_name.startswith(".env.") or
                    lower_name in SENSITIVE_NAMES or child.suffix.lower() in SENSITIVE_SUFFIXES):
                findings.append(Finding("SENSITIVE_FILENAME", rel))
                continue
            if (rel not in {"docs/.nojekyll", APPROVED_PNG} and child.suffix.lower() not in TEXT_SUFFIXES
                    and lower_name not in TEXT_NAMES):
                findings.append(Finding("UNAPPROVED_FILE_TYPE", rel))
                continue
            try:
                if child.stat().st_size > MAX_BYTES:
                    findings.append(Finding("OVERSIZE_FILE", rel))
                    continue
                raw = child.read_bytes()
                if rel == "docs/.nojekyll" and raw:
                    findings.append(Finding("NONEMPTY_NOJEKYLL_MARKER", rel))
                    continue
                if len(raw) > MAX_BYTES:
                    findings.append(Finding("OVERSIZE_FILE", rel))
                    continue
                if rel == APPROVED_PNG:
                    if (not raw.startswith(PNG_SIGNATURE) or
                            hashlib.sha256(raw).hexdigest() != APPROVED_PNG_SHA256):
                        findings.append(Finding("UNAPPROVED_BINARY_DIGEST", rel))
                    else:
                        files.append((rel, raw))
                    continue
                if b"\x00" in raw:
                    raise UnicodeError
                files.append((rel, raw.decode("utf-8")))
            except UnicodeError:
                findings.append(Finding("NON_TEXT_ARTIFACT", rel))
            except OSError:
                findings.append(Finding("UNREADABLE_FILE", rel))
    return files, findings


def secret_findings(path: str, content: str | bytes, denylist: tuple[str, ...] = ()):
    findings = []
    if isinstance(content, bytes):
        # Binary bytes have already been matched to the pinned, reviewed hash.
        # Do not infer that text pattern scanning can analyze image pixels.
        if path != APPROVED_PNG or hashlib.sha256(content).hexdigest() != APPROVED_PNG_SHA256:
            return [Finding("UNAPPROVED_BINARY_DIGEST", path)]
        content = ""
    # Check full raw text -- fences, inline code, and comments are NOT exemptions.
    # Also check HTML-decoded entities, common percent encoding and filenames.
    for candidate in {content, html.unescape(content), unquote(content), path}:
        for label, pattern in TOKEN_RULES.items():
            for match in pattern.finditer(candidate):
                if label in {"QUOTED_SECRET_ASSIGNMENT", "UNQUOTED_SECRET_ASSIGNMENT"} and match.group(2 if label == "QUOTED_SECRET_ASSIGNMENT" else 1).lower() in PLACEHOLDERS:
                    continue
                if label == "EMAIL_ADDRESS_REVIEW":
                    domain = match.group(1).lower()
                    if (CONTACT_EMAIL and path in CONTACT_PATHS and match.group().casefold() == CONTACT_EMAIL.casefold()
                            and candidate[max(0, match.start()-7):match.start()].casefold() == "mailto:"):
                        continue
                    if domain in {"example.com", "example.org", "example.net"} or domain.endswith(".invalid"):
                        continue
                line = candidate.count("\n", 0, match.start()) + 1
                findings.append(Finding(label, path, line))
        if CONTACT_MARKER.search(candidate) and path not in {"tools/check_portfolio.py", "tests/quality/test_check_portfolio.py"}:
            findings.append(Finding("UNRESOLVED_CONTACT", path))
        folded = candidate.casefold()
        for term in denylist:
            if term in folded:
                findings.append(Finding("PRIVATE_REVIEW_TERM", path))
    return list(set(findings))


def visible_lines(path: str, content: str, *, mask_code: bool = True):
    """Strip fenced/inline examples only for presentation diagnostics."""
    rows, findings, current = [], [], None
    for number, line in enumerate(content.splitlines(), 1):
        match = FENCE.match(line)
        if current:
            if match and match.group(1)[0] == current[0] and len(match.group(1)) >= len(current) and not match.group(2).strip():
                current = None
            continue
        if match:
            current = match.group(1)
            continue
        rows.append((number, INLINE_CODE.sub(lambda m: " " * len(m.group()), line) if mask_code else line))
    if current:
        findings.append(Finding("UNCLOSED_FENCE", path))
    return rows, findings


def slug(label: str):
    label = html.unescape(label).lower()
    label = re.sub(r"\s+#+\s*$", "", label)
    label = "".join(c for c in label if c.isalnum() or c in "-_ " or unicodedata.category(c).startswith("M"))
    return label.replace(" ", "-")


def anchors(content: str):
    result, counts = set(), Counter()
    for _, line in visible_lines("", content, mask_code=False)[0]:
        match = HEADING.match(line)
        if match:
            label = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", match.group(2))
            base = slug(label)
            index = counts[base]
            value = base if index == 0 else f"{base}-{index}"
            while value in result:
                index += 1
                value = f"{base}-{index}"
            counts[base] = index + 1
            result.add(value)
    return result


def split_pipes(line: str):
    return re.split(r"(?<!\\)\|", line.strip()[1:-1])


def markdown_findings(path: str, content: str, inventory: dict[str, str]):
    rows, findings = visible_lines(path, content)
    references = {}
    for number, line in rows:
        match = REFERENCE.match(line)
        if match:
            destination = re.match(DEST, match.group(2))
            if not destination:
                findings.append(Finding("BAD_LINK_DEFINITION", path, number))
            else:
                references[match.group(1).casefold()] = destination.group(1) or destination.group(2)
    headings, previous_heading, external = [], 0, 0
    table_columns = None
    for number, line in rows:
        heading = HEADING.match(line)
        if heading:
            level = len(heading.group(1))
            headings.append(level)
            if previous_heading and level > previous_heading + 1:
                findings.append(Finding("HEADING_LEVEL_SKIP", path, number))
            previous_heading = level

        if line.strip().startswith("|") and line.strip().endswith("|"):
            cells = split_pipes(line)
            if table_columns is None:
                table_columns = len(cells)
                table_header_line = number
                table_separator_seen = False
            elif len(cells) != table_columns:
                findings.append(Finding("TABLE_COLUMN_COUNT", path, number))
            elif not table_separator_seen:
                table_separator_seen = all(TABLE_SEPARATOR.fullmatch(c.strip()) for c in cells)
                if not table_separator_seen:
                    findings.append(Finding("TABLE_SEPARATOR", path, number))
        elif table_columns is not None:
            if not table_separator_seen:
                findings.append(Finding("TABLE_SEPARATOR", path, table_header_line))
            table_columns = None

        if REFERENCE.match(line):
            continue
        links = []
        for m in INLINE_LINK.finditer(line):
            links.append((bool(m.group(1)), m.group(2), m.group(3) or m.group(4)))
        for m in REF_LINK.finditer(line):
            target = references.get((m.group(3) or m.group(2)).casefold())
            if target:
                links.append((bool(m.group(1)), m.group(2), target))
            else:
                findings.append(Finding("UNRESOLVED_LINK_REFERENCE", path, number))
        # Definitions are checked even when not referenced.
        line_no_links = REF_LINK.sub("", INLINE_LINK.sub("", line))
        for m in SHORTCUT_REF.finditer(line_no_links):
            target = references.get(m.group(2).casefold())
            if target:
                links.append((bool(m.group(1)), m.group(2), target))
        for m in AUTOLINK.finditer(line_no_links):
            links.append((False, "autolink", m.group(1)))
        line_no_links = AUTOLINK.sub("", line_no_links)
        for m in BARE_URL.finditer(line_no_links):
            links.append((False, "bare URL", m.group().rstrip(".,;:!?")))
        line_no_links = BARE_URL.sub("", line_no_links)
        # A broken inline link syntax should not silently bypass validation.
        if re.search(r"!?\[[^\]]*\]\s*\(", line_no_links):
            findings.append(Finding("UNPARSED_LINK", path, number))
        if RAW_HTML.search(line_no_links):
            findings.append(Finding("RAW_HTML_IN_MARKDOWN", path, number))
        for is_image, label, target in links:
            extra, remote = validate_link(path, number, is_image, label, target, inventory)
            findings.extend(extra)
            external += remote
        # Citation labels, link URLs, code and direct quotes are left untouched.
        if not (path.startswith("es/") or path.endswith((".es.md", "-es.md"))) and not line.lstrip().startswith(">"):
            prose = re.sub(r'“[^”]*”|"[^"]*"', "", line_no_links)
            prose = SHORTCUT_REF.sub(lambda m: "" if m.group(2).casefold() in references else m.group(), prose)
            words = re.findall(r"\b[A-Za-z]+\b", prose)
            if any(word.lower() in UK_WORDS for word in words):
                findings.append(Finding("US_ENGLISH_STYLE", path, number))
    if table_columns is not None and not table_separator_seen:
        findings.append(Finding("TABLE_SEPARATOR", path, table_header_line))
    if not headings or headings[0] != 1 or headings.count(1) != 1:
        findings.append(Finding("SINGLE_TOP_LEVEL_HEADING", path))
    for target in references.values():
        extra, remote = validate_link(path, 0, False, "", target, inventory)
        findings.extend(extra)
        external += remote
    return findings, external


def validate_link(path, number, is_image, label, target, inventory):
    def issue(category):
        return [Finding(category, path, number)], 0

    if is_image and not label.strip():
        return issue("IMAGE_ALT_TEXT")
    try:
        parts = urlsplit(html.unescape(target))
        host = parts.hostname
    except ValueError:
        return issue("INVALID_LINK")
    if parts.scheme.lower() == "mailto":
        if (not is_image and path in CONTACT_PATHS and CONTACT_EMAIL and
                target == "mailto:" + CONTACT_EMAIL):
            return [], 0
        return issue("UNAPPROVED_CONTACT_LINK")
    if parts.scheme or parts.netloc:
        if parts.scheme.lower() not in SCHEMES or not host or parts.username or parts.password:
            return issue("UNSAFE_EXTERNAL_LINK")
        if is_image:
            return issue("REMOTE_IMAGE")
        # Keep direct links to localhost, private infrastructure, and file
        # shares out of this public portfolio; never resolve DNS or fetch URLs.
        host = host.rstrip(".").lower()
        if host == "linkedin.com" or host.endswith(".linkedin.com"):
            if not (CONTACT_LINKEDIN and path in CONTACT_PATHS and target == CONTACT_LINKEDIN):
                return issue("UNAPPROVED_CONTACT_LINK")
        try:
            if not ipaddress.ip_address(host).is_global:
                return issue("NON_PUBLIC_LINK_HOST")
        except ValueError:
            if host == "localhost" or host.endswith((".localhost", ".local", ".internal", ".lan")) or "." not in host:
                return issue("NON_PUBLIC_LINK_HOST")
        return [], 1
    target_path = unquote(parts.path)
    if target_path.startswith("/") or "\\" in target_path or "\x00" in target_path or parts.query:
        return issue("UNSAFE_RELATIVE_LINK")
    # Resolve lexically against the candidate inventory, not against host FS.
    candidate = [] if not target_path else list(PurePosixPath(path).parent.parts)
    if not target_path:
        resolved = path
    else:
        for component in target_path.split("/"):
            if component in {"", "."}:
                continue
            if component == "..":
                if not candidate:
                    return issue("ESCAPING_RELATIVE_LINK")
                candidate.pop()
            else:
                candidate.append(component)
        resolved = "/".join(candidate)
        if resolved not in inventory:
            index_name = "index.html" if path.endswith(".html") else "README.md"
            resolved = (resolved + "/" if resolved else "") + index_name
    if resolved not in inventory:
        return issue("BROKEN_RELATIVE_LINK")
    if path.endswith(".html") and path.startswith("docs/") and not resolved.startswith("docs/"):
        return issue("HTML_LINK_OUTSIDE_SITE")
    if is_image and not resolved.endswith(".svg"):
        return issue("NON_SVG_IMAGE")
    if parts.fragment:
        if resolved.endswith(".md"):
            available = anchors(inventory[resolved])
        elif resolved.endswith(".html"):
            available = parse_html(resolved, inventory[resolved]).ids
        else:
            available = set()
        if unquote(parts.fragment) not in available:
            return issue("BROKEN_ANCHOR")
    return [], 0



# A bounded HTML/CSS policy for this static presentation, not an HTML sanitizer.
# It intentionally disallows active content and imported resources. A browser
# still needs to render the exact reviewed site before publication.
HTML_TAGS = {"html", "head", "body", "meta", "title", "link", "header", "main",
             "section", "article", "aside", "footer", "nav", "div", "span",
             "h1", "h2", "h3", "h4", "h5", "h6", "p", "a", "strong",
             "em", "b", "i", "code", "br", "hr", "ul", "ol", "li",
             "dl", "dt", "dd", "img"}
HTML_VOID = {"meta", "link", "br", "hr", "img"}
HTML_GLOBAL_ATTRS = {"id", "class", "lang", "role", "aria-label",
                     "aria-labelledby", "aria-hidden", "aria-current"}
HTML_ATTRS = {"a": {"href", "hreflang"}, "link": {"rel", "href", "hreflang", "type"},
              "img": {"src", "alt", "width", "height"},
              "meta": {"name", "content", "charset", "property"}}
CSS_FORBIDDEN = re.compile(r"@import|@font-face|url\s*\(|expression\s*\(|-moz-binding|(?<![\w-])behavior\s*:", re.I)


class StaticHTML(HTMLParser):
    def __init__(self, path: str):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.errors: list[Finding] = []
        self.ids: set[str] = set()
        self.refs: list[tuple[int, str, str, str]] = []
        self.labels: list[tuple[int, str]] = []
        self.stack: list[str] = []
        self.h1 = self.main = self.doctypes = 0
        self.language = None
        self.alternates = {}
        self.canonical = None

    def fail(self, category: str):
        self.errors.append(Finding(category, self.path, self.getpos()[0]))

    def handle_decl(self, decl):
        if decl.lower().strip() != "doctype html":
            self.fail("UNSAFE_HTML_DECLARATION")
        else:
            self.doctypes += 1

    def handle_pi(self, data):
        self.fail("UNSAFE_HTML_DECLARATION")

    def unknown_decl(self, data):
        self.fail("UNSAFE_HTML_DECLARATION")

    def handle_starttag(self, tag, attrs):
        if tag not in HTML_TAGS:
            self.fail("UNSAFE_HTML_ELEMENT")
        attributes = dict(attrs)
        if len(attributes) != len(attrs):
            self.fail("DUPLICATE_HTML_ATTRIBUTE")
        for name, value in attrs:
            if name not in HTML_GLOBAL_ATTRS | HTML_ATTRS.get(tag, set()) or value is None:
                self.fail("UNSAFE_HTML_ATTRIBUTE")
        identifier = attributes.get("id")
        if identifier:
            if identifier in self.ids:
                self.fail("DUPLICATE_HTML_ID")
            self.ids.add(identifier)
        if attributes.get("aria-labelledby"):
            self.labels.extend((self.getpos()[0], name) for name in attributes["aria-labelledby"].split())
        if tag == "html":
            self.language = attributes.get("lang")
        if tag == "main":
            self.main += 1
        if tag == "h1":
            self.h1 += 1
        if tag == "a":
            href = attributes.get("href")
            if not href:
                self.fail("HTML_MISSING_LINK")
            else:
                self.refs.append((self.getpos()[0], tag, href, ""))
        elif tag == "link":
            href = attributes.get("href")
            rel = attributes.get("rel")
            if rel not in {"stylesheet", "icon", "canonical", "alternate"} or not href:
                self.fail("UNSAFE_HTML_RESOURCE")
            elif rel == "alternate":
                lang = attributes.get("hreflang")
                if lang not in {"en", "es", "x-default"} or lang in self.alternates:
                    self.fail("HTML_INVALID_HREFLANG")
                else:
                    self.alternates[lang] = href
                self.refs.append((self.getpos()[0], "link:alternate", href, lang or ""))
            else:
                if rel == "canonical":
                    if self.canonical is not None:
                        self.fail("HTML_DUPLICATE_CANONICAL")
                    self.canonical = href
                self.refs.append((self.getpos()[0], "link:" + rel, href, ""))
        elif tag == "img":
            src = attributes.get("src")
            alt = attributes.get("alt") or ""
            if not src:
                self.fail("HTML_MISSING_IMAGE")
            else:
                self.refs.append((self.getpos()[0], tag, src, alt))
            if not alt.strip():
                self.fail("IMAGE_ALT_TEXT")
            for dimension in ("width", "height"):
                value = attributes.get(dimension) or ""
                if not value.isascii() or not value.isdigit() or len(value) > 5 or int(value) <= 0:
                    self.fail("HTML_IMAGE_DIMENSION")
        elif tag == "meta":
            if "charset" in attributes:
                if attributes != {"charset": "utf-8"}:
                    self.fail("UNSAFE_HTML_META")
            elif attributes.get("property") in {"og:title", "og:description", "og:type", "og:url", "og:image", "og:locale", "og:locale:alternate", "og:image:alt", "og:image:width", "og:image:height", "og:site_name"} and attributes.get("content"):
                if attributes.get("property") in {"og:url", "og:image"}:
                    self.refs.append((self.getpos()[0], "meta:" + attributes["property"], attributes["content"], ""))
            elif attributes.get("name") not in {"description", "viewport", "color-scheme", "robots"} or not attributes.get("content"):
                self.fail("UNSAFE_HTML_META")
        if tag not in HTML_VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in HTML_VOID:
            self.fail("MALFORMED_HTML")
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.fail("MALFORMED_HTML")
        else:
            self.stack.pop()


def parse_html(path: str, content: str):
    parser = StaticHTML(path)
    try:
        parser.feed(content)
        parser.close()
    except (ValueError, AssertionError):
        parser.fail("MALFORMED_HTML")
    if parser.stack:
        parser.fail("MALFORMED_HTML")
    if parser.h1 != 1 or parser.main != 1 or parser.doctypes != 1 or parser.language != ("es" if path.startswith("docs/es/") else "en"):
        parser.fail("HTML_DOCUMENT_STRUCTURE")
    for line, label in parser.labels:
        if label not in parser.ids:
            parser.errors.append(Finding("HTML_MISSING_ARIA_LABEL_TARGET", path, line))
    return parser


def html_findings(path: str, content: str, inventory: dict[str, str]):
    parser = parse_html(path, content)
    findings, external = list(parser.errors), 0
    for line, tag, target, alt in parser.refs:
        if tag in {"link:stylesheet", "link:icon"}:
            try:
                parts = urlsplit(html.unescape(target))
                suffix = ".css" if tag == "link:stylesheet" else ".svg"
                if parts.scheme or parts.netloc or not unquote(parts.path).endswith(suffix) or parts.fragment:
                    findings.append(Finding("UNSAFE_HTML_RESOURCE", path, line))
                    continue
            except ValueError:
                findings.append(Finding("INVALID_LINK", path, line))
                continue
        elif tag in {"link:canonical", "link:alternate", "meta:og:url", "meta:og:image"}:
            # Metadata may reference only this deployed site's existing files.
            if target.startswith(SITE_BASE):
                local = target[len(SITE_BASE):]
                if local.endswith("/") or not local:
                    local += "index.html"
                resolved = "docs/" + local
                valid = resolved in inventory
                if tag in {"link:canonical", "meta:og:url"}:
                    valid &= resolved == path
                if tag == "meta:og:image":
                    valid &= resolved.endswith(".svg") or (resolved == APPROVED_PNG and isinstance(inventory.get(resolved), bytes))
                if tag == "link:alternate":
                    expected = "es" if resolved.startswith("docs/es/") else "en"
                    valid &= resolved.endswith(".html") and alt in {expected, "x-default"}
                    if valid:
                        reverse = parse_html(resolved, inventory[resolved]).alternates.get(parser.language)
                        absolute = SITE_BASE + path.removeprefix("docs/")
                        valid &= reverse in {absolute, absolute.removesuffix("index.html")}
                if not valid:
                    findings.append(Finding("HTML_METADATA_TARGET", path, line))
                continue
            findings.append(Finding("HTML_METADATA_TARGET", path, line))
            continue
        errors, remote = validate_link(path, line, tag == "img", alt, target, inventory)
        findings.extend(errors)
        external += remote
    return findings, external


def css_findings(path: str, content: str):
    # These curated stylesheets contain no URL functions or escaped CSS. Reject
    # all such constructs rather than allowing remote or encoded references.
    if CSS_FORBIDDEN.search(content) or "\\" in content:
        return [Finding("UNSAFE_CSS_RESOURCE", path)]
    return []

def svg_findings(path: str, content: str):
    findings = []
    def fail(category):
        findings.append(Finding(category, path))

    if re.search(r"<!DOCTYPE|<!ENTITY|<\?(?!xml\s)", content, re.I):
        return [Finding("UNSAFE_SVG", path)]
    try:
        root = ElementTree.fromstring(content)
    except ElementTree.ParseError:
        return [Finding("MALFORMED_SVG", path)]
    if root.tag != f"{{{SVG_NS}}}svg":
        return [Finding("UNSAFE_SVG", path)]
    ids = {}
    for node in root.iter():
        if node.tag not in {f"{{{SVG_NS}}}{tag}" for tag in SVG_TAGS}:
            fail("UNSAFE_SVG_ELEMENT")
        for key, value in node.attrib.items():
            if key not in SVG_ATTRS or re.search(r"url\s*\(|javascript\s*:|data\s*:|@import", value, re.I):
                fail("UNSAFE_SVG_ATTRIBUTE")
            if key in {"fill", "stroke"} and not COLOR.fullmatch(value):
                fail("UNSAFE_SVG_PAINT")
        if node.attrib.get("id"):
            name = node.attrib["id"]
            if name in ids:
                fail("SVG_DUPLICATE_ID")
            ids[name] = node
    label_ids = root.attrib.get("aria-labelledby", "").split()
    title = root.find(f"{{{SVG_NS}}}title")
    desc = root.find(f"{{{SVG_NS}}}desc")
    if (root.attrib.get("role") != "img" or len(label_ids) != 2 or title is None or desc is None or
            not "".join(title.itertext()).strip() or not "".join(desc.itertext()).strip() or
            any(ids.get(key) is not expected for key, expected in zip(label_ids, (title, desc)))):
        fail("SVG_ACCESSIBLE_NAME")
    try:
        box = [float(v) for v in root.attrib["viewBox"].split()]
        if len(box) != 4 or not all(math.isfinite(n) for n in box) or not (0 < box[2] <= 10000 and 0 < box[3] <= 10000):
            raise ValueError
    except (ValueError, KeyError):
        fail("SVG_VIEWBOX")
    return list(set(findings))


def tree_digest(inventory: list[tuple[str, str | bytes]]):
    """Content identity of the scanned, eligible tree (excluding root .git)."""
    digest = hashlib.sha256()
    for path, content in sorted(inventory):
        for part in (path.encode("utf-8"), content if isinstance(content, bytes) else content.encode("utf-8")):
            digest.update(len(part).to_bytes(8, "big"))
            digest.update(part)
    return digest.hexdigest()


def check(root: Path, denylist: tuple[str, ...] = (), *, include_digest: bool = False):
    files, findings = file_inventory(root)
    inventory = dict(files)
    private = []
    for path, content in files:
        private.extend(secret_findings(path, content, denylist))
    # No ordinary diagnostics until the candidate passes privacy screening.
    if findings or private:
        result = (len(files), sorted(set(findings + private), key=lambda f: (f.path, f.line, f.category)), 0)
        return (*result, None) if include_digest else result
    external = 0
    for path, content in files:
        if path.endswith(".md"):
            errors, remote = markdown_findings(path, content, inventory)
            findings.extend(errors)
            external += remote
        elif path.endswith(".svg"):
            findings.extend(svg_findings(path, content))
        elif path.endswith(".html"):
            errors, remote = html_findings(path, content, inventory)
            findings.extend(errors)
            external += remote
        elif path.endswith(".css"):
            findings.extend(css_findings(path, content))
    for path, content in files:
        if path.startswith("docs/assets/") and path.endswith(".svg"):
            source = path.removeprefix("docs/")
            if source in inventory and content.encode("utf-8") != inventory[source].encode("utf-8"):
                findings.append(Finding("UNSYNCED_SITE_ASSET", path))
    if "docs/llms-full.txt" in inventory or "docs/sitemap.xml" in inventory or "tools/build_llms_full.py" in inventory:
        from build_llms_full import PAGES, artifacts, page_url
        try:
            generated = artifacts(inventory)
            for page in PAGES:
                pair = {"en": page_url(page), "es": page_url("es/" + page)}
                for lang, rel in (("en", page), ("es", "es/" + page)):
                    path = "docs/" + rel
                    parsed = parse_html(path, inventory[path])
                    if (parsed.canonical != pair[lang] or
                            any(parsed.alternates.get(key) != url for key, url in pair.items())):
                        findings.append(Finding("MISSING_BILINGUAL_METADATA", path))
            for path, expected in generated.items():
                if inventory.get(path) != expected:
                    findings.append(Finding("STALE_DISCOVERY_ARTIFACT", path))
        except KeyError:
            findings.append(Finding("MISSING_DISCOVERY_SOURCE", "tools/build_llms_full.py"))
    if "README.md" not in inventory:
        findings.append(Finding("MISSING_PORTFOLIO_README", "README.md"))
    result = (len(files), sorted(set(findings), key=lambda f: (f.path, f.line, f.category)), external)
    return (*result, tree_digest(files) if not findings else None) if include_digest else result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--private-denylist", type=Path, help="Owner-approved terms; private file OUTSIDE candidate only")
    parser.add_argument("--local-details", action="store_true", help="Show paths/line numbers only on a trusted local terminal; never use in CI")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if not root.is_dir():
        print("FAIL: candidate is not a directory", file=sys.stderr)
        return 2
    if args.local_details and os.environ.get("GITHUB_ACTIONS") == "true":
        print("FAIL: local details are disabled in CI", file=sys.stderr)
        return 2
    terms = ()
    if args.private_denylist:
        private_path = args.private_denylist.resolve()
        if private_path == root or root in private_path.parents or os.environ.get("GITHUB_ACTIONS") == "true":
            print("FAIL: denylist is private and must be outside candidate/CI", file=sys.stderr)
            return 2
        try:
            terms = tuple(line.strip().casefold() for line in private_path.read_text(encoding="utf-8").splitlines() if line.strip())
            if not terms or any(len(term) < 4 for term in terms):
                raise ValueError
        except (OSError, UnicodeError, ValueError):
            print("FAIL: private denylist unreadable, empty or contains short terms", file=sys.stderr)
            return 2
    known, findings, external, digest = check(root, terms, include_digest=True)
    if findings:
        print(f"FAIL: {len(findings)} finding(s) in candidate")
        for category, total in sorted(Counter(item.category for item in findings).items()):
            print(f"  {category}: {total}")
        if args.local_details:
            for item in findings:
                # No matched text or private review terms; repr prevents control
                # characters in an untrusted file name reaching the terminal.
                print(f"  {item.category}: {item.path!r}:{item.line or '-'}")
        return 1
    print(f"PASS: {known} candidate files; Markdown, static HTML/CSS, local links/anchors, SVG structure and bounded privacy patterns")
    print(f"Candidate text-tree SHA-256: {digest}")
    print(f"ADVISORY: {external} HTTPS link occurrence(s) classified; no network requests made")
    return 0


if __name__ == "__main__":
    sys.exit(main())

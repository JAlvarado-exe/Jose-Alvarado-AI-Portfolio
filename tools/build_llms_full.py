#!/usr/bin/env python3
"""Generate deterministic, privacy-bounded static discovery artifacts."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from xml.sax.saxutils import escape

BASE = "https://jalvarado-exe.github.io/Jose-Alvarado-AI-Portfolio/"
SOURCE = "https://github.com/JAlvarado-exe/Jose-Alvarado-AI-Portfolio/blob/main/"
# This is an explicit publication allowlist, never a directory scan.
PUBLIC_DOCS = (
    "README.md", "README.es.md", "LICENSE.md",
    "00-start-here/executive-brief.md", "00-start-here/executive-brief.es.md",
    "00-start-here/technical-brief.md", "00-start-here/technical-brief.es.md",
    "00-start-here/glossary.md", "01-reading-map/README.md",
    "02-methodology/README.md", "02-methodology/staged-workflow.md",
    "02-methodology/independent-review.md", "02-methodology/agent-mailbox.md",
    "02-methodology/lessons-loop.md", "03-governance/README.md",
    "03-governance/authority-levels.md", "03-governance/change-control.md",
    "03-governance/data-and-confidentiality.md", "03-governance/evidence-and-honesty.md",
    "04-evaluation/README.md", "04-evaluation/role-examinations.md",
    "05-projects/README.md", "05-projects/ai-enabled-process-improvement.md",
    "05-projects/skills-orchestrator.md", "05-projects/role-exam-harness.md",
    "06-templates/README.md", "06-templates/decision-record.md",
    "06-templates/lesson.md", "06-templates/mailbox-task.md",
    "06-templates/model-exam.md", "06-templates/review-report.md",
    "06-templates/task-specification.md", "07-metrics/README.md",
)
PAGES = ("index.html", "one-pager.html", "metrics.html",
         "cases/process-improvement.html", "cases/skills-orchestrator.html",
         "cases/role-exam-harness.html", "briefs/technical.html",
         "briefs/executive.html", "briefs/method.html")
CONTACT_LINE = re.compile(r"mailto:|linkedin\.com|CONTACT_" + r"(?:(?:EMAIL|LINKEDIN)_)?PENDING|^\s*(?:\*\*)?(?:Contact|Contacto):", re.I)


def render_full(inventory: dict[str, str]) -> str:
    chunks = ["# José Alvarado | Public portfolio reading bundle", "",
              "Selected approved public Markdown documents, English and Spanish. "
              "Source URLs identify their canonical repository paths. Relative paths and anchors in each excerpt are relative to that source. "
              "Direct contact details are excluded; see the public website. This is an optional reading aid, not independent validation or an indexing guarantee.", "",
              "Website: " + BASE, ""]
    for path in PUBLIC_DOCS:
        content = inventory[path]
        # Keep contact endpoints consolidated on the intended human-facing pages.
        # Other privacy screening runs against both the source and generated file.
        excerpt = "\n".join(line for line in content.splitlines()
                            if not CONTACT_LINE.search(line))
        chunks.extend(("---", "", "## Source: " + SOURCE + path, "", excerpt.rstrip(), ""))
    return "\n".join(chunks).rstrip() + "\n"


def page_url(path: str) -> str:
    return BASE + (path.removesuffix("index.html") if path.endswith("index.html") else path)


def render_sitemap(inventory: dict[str, str]) -> str:
    rows = ['<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path in PAGES:
        urls = {"en": page_url(path), "es": page_url("es/" + path)}
        # Fail closed if a listed page is absent.
        for lang, relative in (("en", path), ("es", "es/" + path)):
            inventory["docs/" + relative]
            rows.extend(("  <url>", "    <loc>" + escape(urls[lang]) + "</loc>",
                         '    <xhtml:link rel="alternate" hreflang="en" href="' + escape(urls["en"]) + '"/>',
                         '    <xhtml:link rel="alternate" hreflang="es" href="' + escape(urls["es"]) + '"/>',
                         "  </url>"))
    rows.append("</urlset>")
    return "\n".join(rows) + "\n"


def artifacts(inventory: dict[str, str]):
    return {"docs/llms-full.txt": render_full(inventory),
            "docs/sitemap.xml": render_sitemap(inventory)}


def main(argv=None):
    from check_portfolio import file_inventory, secret_findings
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check freshness without writing")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    files, failures = file_inventory(root)
    inventory = dict(files)
    # Screen input before generating outputs, but allow pending contact markers
    # during local authoring; the final repository gate rejects them.
    if failures or any(f.category != "UNRESOLVED_CONTACT"
                       for path, content in files
                       for f in secret_findings(path, content)):
        print("FAIL: candidate privacy or file-type screening; no output written", file=sys.stderr)
        return 1
    try:
        output = artifacts(inventory)
    except KeyError:
        print("FAIL: allowlisted source or site page missing", file=sys.stderr)
        return 1
    if any(secret_findings(path, content) for path, content in output.items()):
        print("FAIL: generated artifact privacy screening", file=sys.stderr)
        return 1
    if args.check:
        if any(inventory.get(path) != value for path, value in output.items()):
            print("FAIL: generated discovery artifacts stale", file=sys.stderr)
            return 1
    else:
        for path, value in output.items():
            (root / path).write_text(value, encoding="utf-8")
    print("PASS: explicit-source discovery artifacts " + ("current" if args.check else "generated"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

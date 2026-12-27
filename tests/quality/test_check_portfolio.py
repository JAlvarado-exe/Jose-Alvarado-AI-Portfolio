"""Synthetic fixtures: no real credentials, private terms, or network calls."""
from contextlib import redirect_stdout, redirect_stderr
import io
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from check_portfolio import check, main, anchors, tree_digest
import check_portfolio
from build_llms_full import PUBLIC_DOCS, PAGES, artifacts, render_full

# Assemble scanner test inputs at runtime instead of including credential-shaped
# literals in repository contents.
PEM_HEADER = "-----" + "BEGIN " + "PRIVATE " + "KEY-----"
TOKEN = "gh" + "p_" + "Z" * 36
FAKE = "fictional" + "-only-" + "review-term"
SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-labelledby="t d"><title id="t">Example</title><desc id="d">A square</desc><rect x="0" y="0" width="100" height="100" fill="#ffffff"/></svg>'


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "candidate"
        self.root.mkdir()
        self.write("README.md", "# Test portfolio\n\nA plain sentence.\n")

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(data, bytes):
            path.write_bytes(data)
        else:
            path.write_text(data, encoding="utf-8")

    def categories(self, terms=()):
        return {finding.category for finding in check(self.root, terms)[1]}

    def test_clean_links_and_accessible_svg(self):
        self.write("assets/example.svg", SVG)
        self.write("brief/README.md", "# Brief\n\n## What's next?\n\n[Home](../README.md#test-portfolio)\n")
        self.write("README.md", "# Test portfolio\n\n[Brief](brief/#whats-next)\n![Example figure](assets/example.svg)\n[Source](https://example.org)\n")
        self.assertEqual(self.categories(), set())

    def test_citations_references_and_code_are_not_spelling_false_positives(self):
        self.write("README.md", "# Test portfolio\n\n[Organisation article](https://example.org/colour)\n[Research][source]\n[source]: https://example.org/behaviour\n\n> A quoted source uses colour.\n\n`summarise` is an identifier.\n\n```text\n# Not a heading\n[not a link](missing.md)\noptimise\n```\n")
        self.assertEqual(self.categories(), set())

    def test_duplicate_heading_anchors_and_inline_code(self):
        self.assertEqual(anchors("# X\n## Running `foo`\n## X\n## X\n"), {"x", "running-foo", "x-1", "x-2"})
        self.write("README.md", "# Test portfolio\n\n## Repeat\n## Repeat\n[Second](#repeat-1)\n")
        self.assertEqual(self.categories(), set())

    def test_missing_path_wrong_case_and_anchor(self):
        self.write("README.md", "# Test portfolio\n\n[Missing](missing.md)\n[Case](readme.md)\n[Anchor](#missing)\n")
        self.assertEqual(self.categories(), {"BROKEN_RELATIVE_LINK", "BROKEN_ANCHOR"})

    def test_path_traversal_encoded(self):
        self.write("README.md", "# Test portfolio\n\n[Escape](%2e%2e/outside.md)\n")
        self.assertIn("ESCAPING_RELATIVE_LINK", self.categories())

    def test_absolute_and_unsafe_relative_links(self):
        self.write("README.md", "# Test portfolio\n\n[Absolute](/private/test.md)\n[Drive](file:///example)\n")
        self.assertEqual(self.categories(), {"UNSAFE_RELATIVE_LINK", "UNSAFE_EXTERNAL_LINK"})

    def test_private_hosts_and_non_https(self):
        self.write("README.md", "# Test portfolio\n\n[Local](https://127.0.0.1:8000)\nhttp://example.org\n")
        self.assertEqual(self.categories(), {"NON_PUBLIC_LINK_HOST", "UNSAFE_EXTERNAL_LINK"})

    def test_unresolved_reference(self):
        self.write("README.md", "# Test portfolio\n\n[Bad][missing]\n")
        self.assertIn("UNRESOLVED_LINK_REFERENCE", self.categories())

    def test_remote_images_and_missing_alt(self):
        self.write("README.md", "# Test portfolio\n\n![Remote](https://example.org/test.svg)\n![](missing.svg)\n")
        self.assertEqual(self.categories(), {"REMOTE_IMAGE", "IMAGE_ALT_TEXT"})

    def test_remote_shortcut_image(self):
        self.write("README.md", "# Test portfolio\n\n![Remote]\n\n[Remote]: https://example.org/image.svg\n")
        self.assertIn("REMOTE_IMAGE", self.categories())

    def test_uk_style_heading_jump_and_bad_table(self):
        self.write("README.md", "# Test portfolio\n\n### Too deep\n\nWe optimise.\n\n| H1 | H2 |\n|---|---|\n| One |\n")
        self.assertEqual(self.categories(), {"HEADING_LEVEL_SKIP", "US_ENGLISH_STYLE", "TABLE_COLUMN_COUNT"})

    def test_unclosed_fence(self):
        self.write("README.md", "# Test portfolio\n\n```text\nNot closed\n")
        self.assertIn("UNCLOSED_FENCE", self.categories())

    def test_bad_svg_element_and_attribute(self):
        self.write("assets/example.svg", SVG.replace("</svg>", "<script>bad</script></svg>").replace('fill="#ffffff"', 'onload="bad" fill="#ffffff"'))
        self.assertEqual(self.categories(), {"UNSAFE_SVG_ELEMENT", "UNSAFE_SVG_ATTRIBUTE"})

    def test_svg_doctype_and_external_paint(self):
        self.write("assets/bad.svg", "<!DOCTYPE svg>" + SVG)
        self.write("assets/paint.svg", SVG.replace("#ffffff", "url(https://example.org/paint)"))
        self.assertEqual(self.categories(), {"UNSAFE_SVG", "UNSAFE_SVG_PAINT", "UNSAFE_SVG_ATTRIBUTE"})

    def test_svg_accessibility_and_viewbox(self):
        self.write("assets/example.svg", SVG.replace('role="img"', 'role="presentation"').replace("0 0 100 100", "0 0 0 0"))
        self.assertEqual(self.categories(), {"SVG_ACCESSIBLE_NAME", "SVG_VIEWBOX"})

    def test_raw_html_active_content(self):
        self.write("README.md", "# Test portfolio\n\n<script>bad</script>\n")
        self.assertIn("RAW_HTML_IN_MARKDOWN", self.categories())

    def test_secrets_inside_fences_and_comments(self):
        self.write("README.md", "# Test portfolio\n\n```text\n" + TOKEN + "\n```\n<!-- " + PEM_HEADER + " -->\n")
        self.assertEqual(self.categories(), {"GITHUB_TOKEN", "PRIVATE_KEY"})

    def test_provider_tokens_unquoted_assignment_and_email_review(self):
        token = "hf" + "_" + "X" * 30
        address = "not-a-person" + "@" + "fictional-domain.test"
        value = "localfixture" + "123456"
        self.write("README.md", "# Test portfolio\n\n" + token + "\n" + address + "\npassword=" + value + "\n")
        self.assertEqual(self.categories(), {"HOSTED_MODEL_TOKEN", "EMAIL_ADDRESS_REVIEW", "UNQUOTED_SECRET_ASSIGNMENT"})

    def test_placeholder_email_is_not_flagged(self):
        self.write("README.md", "# Test portfolio\n\nContact fictional@example.invalid.\n")
        self.assertEqual(self.categories(), set())

    def test_tree_digest_is_order_stable_and_byte_sensitive(self):
        files = [("b.md", "B"), ("a.md", "A")]
        self.assertEqual(tree_digest(files), tree_digest(list(reversed(files))))
        self.assertNotEqual(tree_digest(files), tree_digest([("b.md", "B"), ("a.md", "A\n")]))

    def test_private_terms_casefold_and_quoted_secret(self):
        value = "temporary" + "testvalue123"
        self.write("README.md", "# Test portfolio\n\n" + FAKE.upper() + "\npassword = \"" + value + "\"\n")
        self.assertEqual(self.categories((FAKE.casefold(),)), {"PRIVATE_REVIEW_TERM", "QUOTED_SECRET_ASSIGNMENT"})

    def test_sensitive_filename_and_binary(self):
        self.write(".env", "dummy")
        self.write("example.pdf", b"\x00\x01")
        self.write("example.txt", b"\xff\x00")
        self.assertEqual(self.categories(), {"SENSITIVE_FILENAME", "UNAPPROVED_FILE_TYPE", "NON_TEXT_ARTIFACT"})

    def test_symlink_rejected(self):
        outside = Path(self.temp.name) / "outside.txt"
        outside.write_text("do not traverse", encoding="utf-8")
        (self.root / "link.txt").symlink_to(outside)
        self.assertIn("UNSAFE_ENTRY", self.categories())

    def test_output_never_echoes_secret_or_path_by_default(self):
        self.write("sensitive-example.md", "# Example\n\n" + TOKEN)
        captured = io.StringIO()
        with redirect_stdout(captured):
            self.assertEqual(main(["--root", str(self.root)]), 1)
        self.assertNotIn(TOKEN, captured.getvalue())
        self.assertNotIn("sensitive-example.md", captured.getvalue())

    def test_ci_disallows_local_detail_and_private_denylist(self):
        captured = io.StringIO()
        with patch.dict(os.environ, {"GITHUB_ACTIONS": "true"}), redirect_stderr(captured):
            self.assertEqual(main(["--root", str(self.root), "--local-details"]), 2)
            self.assertEqual(main(["--root", str(self.root), "--private-denylist", str(Path(self.temp.name) / "terms.txt")]), 2)

    def test_private_denylist_must_be_outside_candidate(self):
        self.write("terms.txt", FAKE)
        captured = io.StringIO()
        with redirect_stderr(captured):
            self.assertEqual(main(["--root", str(self.root), "--private-denylist", str(self.root / "terms.txt")]), 2)


    def site_page(self, body, head=""):
        return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<title>Test</title>' + head +
                '</head><body><main><h1 id="home">Test</h1>' + body +
                '</main></body></html>')

    def test_static_site_valid_links_anchors_and_empty_marker(self):
        self.write("docs/.nojekyll", "")
        self.write("docs/portfolio.css", "html { scroll-behavior: auto; color: #202b32; }")
        self.write("docs/assets/figure.svg", SVG)
        self.write("docs/index.html", self.site_page(
            '<section aria-labelledby="label"><h2 id="label">Details</h2>'
            '<a href="#home">Home</a><a href="brief.html#detail">Brief</a>'
            '<a href="https://example.org">Source</a>'
            '<img src="assets/figure.svg" width="100" height="100" alt="Example figure">'
            '</section>', '<link rel="stylesheet" href="portfolio.css">'))
        self.write("docs/brief.html", self.site_page('<p id="detail">Detail</p>'))
        self.assertEqual(self.categories(), set())

    def test_nojekyll_only_exact_empty_marker(self):
        self.write("docs/.nojekyll", "unexpected text")
        self.write(".nojekyll", "")
        self.assertEqual(self.categories(), {"NONEMPTY_NOJEKYLL_MARKER", "UNAPPROVED_FILE_TYPE"})

    def test_static_site_missing_local_path_and_anchor(self):
        self.write("docs/index.html", self.site_page(
            '<a href="missing.html">Missing</a><a href="#unknown">Bad anchor</a>'
            '<a href="brief.html#missing">Another bad anchor</a>'))
        self.write("docs/brief.html", self.site_page('<p>Example</p>'))
        self.assertEqual(self.categories(), {"BROKEN_RELATIVE_LINK", "BROKEN_ANCHOR"})

    def test_static_site_rejects_relative_links_outside_deployment_tree(self):
        self.write("docs/index.html", self.site_page('<a href="../README.md">Outside</a>'))
        self.assertIn("HTML_LINK_OUTSIDE_SITE", self.categories())

    def test_static_site_rejects_remote_stylesheet_image_and_active_content(self):
        self.write("docs/index.html", self.site_page(
            '<script>bad</script><img src="https://example.org/figure.svg" alt="Figure" width="100" height="100">'
            '<a href="javascript:bad" onclick="bad">Unsafe</a>',
            '<link rel="stylesheet" href="https://example.org/style.css">'))
        self.assertTrue({"UNSAFE_HTML_ELEMENT", "REMOTE_IMAGE", "UNSAFE_EXTERNAL_LINK",
                         "UNSAFE_HTML_ATTRIBUTE", "UNSAFE_HTML_RESOURCE"}.issubset(self.categories()))

    def test_static_site_rejects_duplicate_id_missing_label_and_image_alt(self):
        self.write("docs/assets/figure.svg", SVG)
        self.write("docs/index.html", self.site_page(
            '<section id="home" aria-labelledby="unknown">'
            '<img src="assets/figure.svg" width="0" height="100" alt="">'
            '</section>'))
        self.assertTrue({"DUPLICATE_HTML_ID", "HTML_MISSING_ARIA_LABEL_TARGET",
                         "HTML_IMAGE_DIMENSION", "IMAGE_ALT_TEXT"}.issubset(self.categories()))

    def test_static_site_rejects_malformed_and_active_meta(self):
        self.write("docs/index.html", self.site_page('<div><span>Unclosed</div>',
                        '<meta name="description" content="x" http-equiv="refresh">'))
        self.assertTrue({"MALFORMED_HTML", "UNSAFE_HTML_ATTRIBUTE"}.issubset(self.categories()))

    def test_static_css_rejects_imports_resources_and_escapes(self):
        self.write("docs/style.css", '@import "https://example.org/style.css";')
        self.write("docs/figure.css", '.figure { background: url(https://example.org/figure.svg); }')
        self.write("docs/escaped.css", '.figure { background: ' + chr(92) + '75rl(ignored); }')
        self.assertEqual(self.categories(), {"UNSAFE_CSS_RESOURCE"})

    def test_only_exact_reviewed_png_path_and_digest_allowed(self):
        import hashlib
        fake = check_portfolio.PNG_SIGNATURE + b"synthetic test bytes"
        with patch.object(check_portfolio, "APPROVED_PNG_SHA256", hashlib.sha256(fake).hexdigest()):
            self.write(check_portfolio.APPROVED_PNG, fake)
            self.assertEqual(self.categories(), set())
            self.write(check_portfolio.APPROVED_PNG, fake + b"changed")
            self.assertEqual(self.categories(), {"UNAPPROVED_BINARY_DIGEST"})
            self.write(check_portfolio.APPROVED_PNG, fake)
            self.write("docs/assets/other.png", fake)
            self.assertEqual(self.categories(), {"UNAPPROVED_FILE_TYPE"})

    def test_duplicate_svg_byte_sync(self):
        self.write("assets/example.svg", SVG)
        self.write("docs/assets/example.svg", SVG + "\n")
        self.assertIn("UNSYNCED_SITE_ASSET", self.categories())
        self.write("docs/assets/example.svg", SVG)
        self.assertEqual(self.categories(), set())

    def test_nested_spanish_navigation(self):
        self.write("docs/index.html", self.site_page('<a href="es/index.html">Español</a>'))
        self.write("docs/es/index.html", self.site_page('<a href="../index.html">English</a>').replace('<html lang="en"', '<html lang="es"'))
        self.assertEqual(self.categories(), set())
        self.write("docs/es/index.html", self.site_page('<p>Wrong language</p>'))
        self.assertIn("HTML_DOCUMENT_STRUCTURE", self.categories())

    def test_contact_links_exact_and_scoped(self):
        # Construct a synthetic non-placeholder domain/address at runtime.
        address = "owner" + "@" + "contact-test.test"
        linked = "https://www.linkedin.com/in/fictional-owner"
        links = "[Email](mailto:" + address + ")\n[LinkedIn](" + linked + ")"
        with patch.object(check_portfolio, "CONTACT_EMAIL", address), patch.object(check_portfolio, "CONTACT_LINKEDIN", linked):
            self.write("README.md", "# Test\n" + links)
            self.assertEqual(self.categories(), set())
            self.write("other.md", "# Other\n" + links)
            self.assertIn("EMAIL_ADDRESS_REVIEW", self.categories())
            self.write("other.md", "# Other")
            self.write("README.md", "# Test\n[Email](mailto:" + address + "?subject=bad)")
            self.assertIn("UNAPPROVED_CONTACT_LINK", self.categories())

    def test_contact_placeholder_blocks_publication(self):
        self.write("README.md", "# Test\nCONTACT_" + "EMAIL_PENDING")
        self.assertIn("UNRESOLVED_CONTACT", self.categories())

    def test_explicit_discovery_sources_and_freshness(self):
        inventory = {p: "# Sample\n" for p in PUBLIC_DOCS}
        inventory.update({"docs/" + lang + p: self.site_page("")
                          for p in PAGES for lang in ("", "es/")})
        inventory["README.md"] += "Contact: [Email](mailto:fictional@example.invalid)\n"
        inventory["private.md"] = "do not export"
        result = artifacts(inventory)
        full = result["docs/llms-full.txt"]
        self.assertNotIn("do not export", full)
        self.assertNotIn("mailto:", full)
        self.assertIn("README.es.md", full)
        self.assertEqual(result, artifacts(dict(reversed(list(inventory.items())))))
        self.assertEqual(result["docs/sitemap.xml"].count("<url>"), 2 * len(PAGES))
        for path, value in inventory.items():
            self.write(path, value)
        for path, value in result.items():
            self.write(path, value)
        self.assertNotIn("STALE_DISCOVERY_ARTIFACT", self.categories())
        self.write("README.md", inventory["README.md"] + "New paragraph.")
        self.assertIn("STALE_DISCOVERY_ARTIFACT", self.categories())

    def test_missing_discovery_source_fails_closed(self):
        self.write("docs/llms-full.txt", "incomplete")
        self.assertIn("MISSING_DISCOVERY_SOURCE", self.categories())

    def test_approved_metadata_targets_and_reciprocity(self):
        base = check_portfolio.SITE_BASE
        en = '<link rel="canonical" href="' + base + '"><link rel="alternate" hreflang="es" href="' + base + 'es/"><meta property="og:image" content="' + base + 'assets/test.svg">'
        es = '<link rel="canonical" href="' + base + 'es/"><link rel="alternate" hreflang="en" href="' + base + '">'
        self.write("docs/index.html", self.site_page("", en))
        self.write("docs/es/index.html", self.site_page("", es).replace('<html lang="en"', '<html lang="es"'))
        self.write("docs/assets/test.svg", SVG)
        self.assertEqual(self.categories(), set())
        self.write("docs/es/index.html", self.site_page("", "").replace('<html lang="en"', '<html lang="es"'))
        self.assertIn("HTML_METADATA_TARGET", self.categories())

if __name__ == "__main__":
    unittest.main()

# Portfolio validation

The portfolio applies its own evidence and confidentiality principles to changes. The included offline preflight is a first-pass gate for the **exact candidate tree**, not a certification that publication is safe.

## Run locally

From the candidate root, using Python 3.11 or newer:

```sh
python3 -B tools/build_llms_full.py --check
python3 -B tools/check_portfolio.py
python3 -B -m unittest discover -s tests/quality -v
```

A failing check returns nonzero. A passing check prints a stable SHA-256 identity of the scanned file names and raw bytes (excluding root Git metadata). Record it alongside the approved version; it is not a Git commit hash. On a trusted local terminal, add `--local-details` to obtain paths and line numbers (never matched secret values). A reviewer can use `--root` to scan a separate staged candidate using a known-good checker. Keep the approved review terms outside the tree and supply their file using `--private-denylist` locally. The file contains one case-insensitive term per line; it is never embedded in the repository or sent to CI. Do not use local-detail output in public logs.

## What is covered

| Control | Mechanism |
|---|---|
| Local navigation | Validate common Markdown inline and reference links, relative path containment, exact-case destinations, and Markdown heading or static HTML anchors. HTML links must remain inside the deployment directory or point to HTTPS public sources or the exact approved contact endpoint on approved surfaces. |
| Presentation | Check fenced-block closure, a single top-level heading, heading progression, pipe-table structure, image descriptions, and selected American English terms in English-language prose. |
| Static web presentation | Validate the curated HTML subset, document structure, local references, anchors, accessible image names and dimensions, and check bilingual metadata targets and reciprocal alternate references, and reject active elements, event handlers, remote resources and CSS URL/import/escape constructs. The empty `docs/.nojekyll` marker and one separately reviewed social PNG with exact path and SHA-256 pin are the only non-text exceptions. |
| Static visuals | Validate SVG XML, allow only simple static elements and attributes, reject external resources and active content, require accessible title/description references and a positive view box. Compare duplicate root/site SVG content byte for byte. |
| Privacy preflight | Inspect raw UTF-8 text, including examples and comments, for selected credential formats, credential-bearing URLs, secret-looking assignments, non-placeholder email addresses for review (except the exact owner-approved mail link on designated contact surfaces), local paths and optional owner-provided private terms. Reject symlinks, credential filenames, unknown file types, unapproved binaries, and oversized files. |

The checker never contacts linked services, executes document examples, downloads assets, reads outside the candidate, or prints matched secret values. HTTPS link occurrences are reported separately; they are **not** confirmed live. A human reviewer should open intended public sources, validate every published measurement and its interpretation, inspect visual rendering and contrast on desktop and mobile, and verify author-approved provenance and confidentiality.

The Markdown and HTML/CSS checks deliberately cover this portfolio's conventions rather than arbitrary documents, CSS syntax, or a complete browser/security sanitizer. They do not establish rendered layout or visual accessibility. Fenced and inline code, citation labels and direct quotation wording are exempt from spelling checks, but not from privacy scanning. Binary artifacts require deliberate separate review. The sole pinned PNG is not pattern-scanned for image contents; identity is checked against its reviewed digest.

This is a bounded pattern screen, not an exhaustive secrets detector or a parser for arbitrary encodings. It cannot establish the absence of credentials, private business information, hidden metadata, or sensitive content in other repository history. If a trusted, version-verified native secret scanner is available, run it locally with redacted output against both the candidate and relevant history. Never include its unredacted reports in a public commit or log.

## Generated discovery artifacts

Run `python3 -B tools/build_llms_full.py` after editing approved Markdown or changing the declared page routes. It regenerates the selected public reading bundle and bilingual sitemap from fixed source and page allowlists. Direct contact lines are intentionally omitted from the bundle. Both are scanned by the ordinary privacy gate; stale artifacts or missing allowlisted sources fail the checker. The generator does not discover private files, traverse arbitrary paths or contact external services. Neither file guarantees discoverability, search placement or model indexing.

## CI and release discipline

The workflow runs on a disposable GitHub-hosted runner, with a read-only repository token, no persisted checkout credentials, no repository secrets, no published artifacts, and no privileged pull-request trigger. Its only external action is pinned to a full release commit SHA. The checker itself and its synthetic regression suite have no package dependencies.

CI is a **post-push** feedback mechanism and cannot undo public exposure. A malicious change can also change its own checks. Before any public branch, commit, or pull request is created:

1. Construct and review a candidate outside the publication repository.
2. Run the preflight and tests with a trusted copy of the checker.
3. Manually review the exact candidate, including filenames, every changed file, sources, generated assets, and proposed public history and metadata. Record remaining limitations.
4. Obtain the owner's approval tied to the exact candidate and re-review material changes.
5. Publish only the approved content; then verify remote CI and the rendered result.

No CI run is evidence that a disclosure or business outcome was independently audited.

# Static bilingual portfolio presentation

The public site contains paired English and Spanish pages, printable executive summaries, case summaries, a metrics register summary, and conceptual executive and technical briefs. The original public Markdown is the technical source. Each web page has explicit language navigation and no JavaScript, cookies, analytics, external fonts, runtime network dependencies, or build secrets. Case source links remain available for deeper inspection.

- `index.html`, `es/index.html`: recruiting and evidence entry pages.
- `one-pager.html`, `es/one-pager.html`: printable Letter summaries.
- `cases/`, `es/cases/`: curated case summaries.
- `briefs/`, `es/briefs/`, `metrics.html`, `es/metrics.html`: evidence and governance reading routes.
- `assets/`: self-contained visual assets; copies of root graphics must remain synchronized.
- `llms.txt`: public navigation index, not a guarantee of indexing or ranking.

Preview locally from the repository root: `python -m http.server 8000 --directory docs --bind 127.0.0.1`. Open the local address and test both languages. Print with browser headers and footers disabled and backgrounds enabled. Update the summaries whenever underlying evidence changes; verify language navigation, contact links, rendering, and evidence boundaries before publishing.

The HTML links to content-fingerprinted stylesheets so the bilingual navigation is not affected by a stale browser cache. The unversioned stylesheets are retained for compatibility with previously cached pages.

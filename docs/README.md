# Static portfolio presentation

Source for a curated, no-JavaScript, no-network-runtime presentation of the public portfolio. [View the published website](https://jalvarado-exe.github.io/Jose-Alvarado-AI-Portfolio/) and [printable executive brief](https://jalvarado-exe.github.io/Jose-Alvarado-AI-Portfolio/one-pager.html). It is intentionally not an automatic export of repository content, and it has no analytics, cookies, external fonts, remote includes or build-time secrets.

- `index.html` and `portfolio.css`: recruiter-first view with source links.
- `one-pager.html` and `one-pager.css`: printable executive brief (letter format). Browser print-to-PDF; turn browser-generated headers and footers off, and enable background graphics for the intended design.
- `assets/portfolio-controls.svg` and `assets/portfolio-validation.svg`: copies of the two named, self-contained portfolio graphics from the root asset folder. Keep these copies synchronized only after the exact source graphic has been reviewed.
- `llms.txt`: optional curated navigation index of existing public source links; not a promise of indexing or ranking.
- `.nojekyll`: suppresses Jekyll processing if this directory is explicitly selected as a future GitHub Pages source.

## Preview without publishing

From the repository root, run `python -m http.server 8000 --directory docs --bind 127.0.0.1`. Open `http://127.0.0.1:8000/` locally. No install, package, API key or external service is required. The source links go to public GitHub evidence, not to private employer material. The HTML and source links can also be opened directly from the local folder.

## Publication gate

Only select this directory as a public Pages source after the owner has reviewed the complete candidate and approved publication. The printable HTML is the executive brief source. No binary PDF is included. No auto-deploy workflow is included. Revalidate the HTML, source links, evidence boundaries, allowed local assets and mobile layout when claims change. Check the career claims against the approved professional case and metrics register; the technical claims against the public Skills Orchestrator validation report and the versioned Role Exam Harness report; and the process claims against the technical brief. This is a curated summary, so update it explicitly when those sources change. Do not add a sitemap or canonical URL until the deployed URL has been verified. Do not export the full repository or use arbitrary files as input.

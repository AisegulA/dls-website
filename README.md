# Digital Legal Studies — website

Source of https://www.digitallegalstudies.com (preview: https://aisegula.github.io/dls-website/).

- `site/` — the approved one-page design (`index.html`) and its assets, including People portraits.
- `content/posts/` — journal posts in Markdown, one file per post; the file name is the URL (`/post/<name>/`).
- `content/pages/` — simple text pages (disclaimer).
- `content/images/` — post images.
- `tools/build.py` — builds everything into `_site/`; GitHub Actions runs it on every push to `main` and publishes with GitHub Pages.

Local build: `pip install markdown python-frontmatter && python3 tools/build.py` → open `_site/index.html`.

How to add a post each month: [PUBLISHING-TR.md](PUBLISHING-TR.md). Migration status and open items: [MIGRATION-TR.md](MIGRATION-TR.md).
The design handoff from the owner: [CLAUDE.md](CLAUDE.md), [PEOPLE-PORTRAITS-TR.md](PEOPLE-PORTRAITS-TR.md).

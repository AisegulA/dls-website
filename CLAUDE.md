# Digital Legal Studies — implementation handoff

## Objective
Implement the supplied, owner-approved visual direction as a maintainable website, with version control in a GitHub repository owned by the DLS founder (preferably under a DLS organization). The existing Wix website remains live until content migration and owner approval are complete. Do not change production DNS, cancel Wix, publish new claims, or overwrite existing content without approval.

## Design baseline
`site/index.html` is the exact latest prototype, not a request for a new design. Preserve its one-page editorial flow, warm ivory (#F3F0E7), deep olive (#39463B), original navy DLS geometric monogram and wordmark, Cormorant Garamond / Manrope typography, italic two-tone headings, smooth scrolling and abstract data illustrations. No furniture, hotel or decorative stock imagery. Retain legitimate existing academic portraits and research/blog images. The embedded logo is screenshot-derived; `site/assets/` includes matching local web/reference files. Do not redesign or recolor the logo. Request the original vector/master artwork for print separately.

## Content and institutional identity
English first. “Where law meets data.” Independent in thought; international through collaboration. DLS is an independent research initiative with an ambition to build a research, education and academic community ecosystem. Present the conference and fellowship as future ambitions, not active programmes. Distinguish original DLS research from external research examples. The proposed ICSID tracker is a pilot in preparation, not a published dataset. Verify all affiliations and preserve original profile names, portraits, LinkedIn and other links with permission. Do not imply formal partnerships with ESELS, IAAIL or universities without confirmation.

## Build and migration sequence
1. Establish the exact baseline in Git with a first commit. Preserve the supplied HTML; avoid needless redesign or complex infrastructure. For the first stage, static HTML/CSS/JS is sufficient. Refactor into components only if helpful, without visual drift.
2. Inventory the live Wix site at https://www.digitallegalstudies.com/ — all blog posts, authors, dates, slugs, pages, images, profile URLs, SEO metadata, contact forms, privacy/disclaimer pages, and any subscriptions. Use owner-provided Wix exports or Media Manager access where needed. Report gaps; never fabricate portraits, profile links or missing text.
3. Implement a low-friction publishing workflow: each month the founder should be able to add a journal post via Markdown or an easy editorial interface without changing layout code. Store content and media in exportable formats; retain all existing post paths where feasible (especially /post/...). Plan redirects for changed routes. GitHub Pages does not provide general server-side 301 redirects; if exact redirects or forms need a backend, propose suitable GitHub-connected hosting before committing to a production architecture.
4. Replace Wix-dependent internal links with equivalent migrated routes only when content exists. Keep external resource links working. Download and locally serve permitted images, preserve credits, verify team permissions, and replace screenshot logo with true master if supplied. The present prototype has two external Wix-hosted article images, one individual LinkedIn link, and a link to the existing team page; it does not yet contain all original portraits and links. Google Fonts are externally loaded; consider self-hosting appropriately licensed font assets.
5. Test at mobile and desktop widths, keyboard navigation, reduced motion, readable contrast, semantic headings, image alt text, anchor links, article routes, forms or mail links, social previews, search metadata, sitemap, and 404 behavior. Check there are no loops or dead links when the main domain changes hosting.
6. Deploy a preview from a separate GitHub branch or staging project without moving the primary domain. Get the owner's approval of the design, complete content and functioning routes. Keep pre-release content out of public repositories and public staging if not intended for publication.
7. Only after approval, verify ownership of the custom domain, configure DNS and HTTPS according to the selected host, preserve email records (MX/TXT), and maintain rollback information. Keep Wix until the migration and rollback plan are verified.

## Repository and publishing
Use GitHub as the source of truth for public website code/content. Keep private research drafts, personal data, credentials, and the internal DLS action plan outside the public website repository. Do not commit secrets. If using simple GitHub Pages, upload the contents of `site/` as the repository root, use Settings > Pages > Deploy from a branch > main > /(root), and keep `.nojekyll`. GitHub Pages has no application server. A separate editorial/CMS, newsletter or forms service may be required. Public repos and normally Pages sites are publicly readable. Do not move domain settings before acceptance.

## Deliverables
- A visually faithful, responsive preview and owner-controlled source repository.
- A content/URL migration checklist, including all unresolved media/profile links and blog posts.
- A documented monthly publishing process, plus instructions for deployment, backup and rollback.
- Owner sign-off before production changes.

## References
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
- https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https


## Latest owner request — graceful People portraits
Read `PEOPLE-PORTRAITS-TR.md`. Add the real existing People portraits, using the
included CSS/JS. On fine-pointer devices portraits start grayscale and transition
to natural colour over 750 ms on row hover or keyboard focus; no zoom/shadows.
Use a restrained vertical 4:5 image beside the existing name and affiliations.
Touch devices display colour without requiring hover. Respect reduced motion.
**Status: no portrait files are included.** The data file deliberately uses null;
this preserves the previous name-only layout until verified portraits are added.
Do not call this migration finished. Preserve known LinkedIn links and obtain
missing links from the owner/current site; do not invent any profile URLs.

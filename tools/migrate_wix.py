# -*- coding: utf-8 -*-
"""One-off migration: Wix blog posts -> Markdown files with front matter.

Usage: python3 migrate_wix.py RAW_DIR REPO_DIR
RAW_DIR holds the saved post pages (<slug>.html) from https://www.digitallegalstudies.com/post/<slug>.
Writes REPO_DIR/content/posts/<slug>.md and REPO_DIR/content/images/<slug>/*.
"""
import json, os, re, subprocess, sys, html, datetime
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup, NavigableString
from markdownify import markdownify

RAW, REPO = sys.argv[1], sys.argv[2]
SITE_TZ = ZoneInfo('Europe/Istanbul')  # the Wix site shows dates in this time zone

# Categories as listed on the Wix category pages (checked 6 Dec 2026).
CATEGORY = {}
for cat, slugs in {
    'Investment Arbitration': 'can-an-icsid-award-be-sold-without-the-state-s-consent-operafund-v-spain nextera-v-spain-which-consent-matters-at-the-enforcement-stage petersen-v-argentina-new-investment-treaty-arbitration-following-us-court-ruling sonora-lithium-three-icsid-proceedings-consolidation-funding jupiter-nigeria-lithium-dispute-critical-minerals-data ukraine-wartime-investment-arbitration-attribution al-habtoor-lebanon-icsid-banking-crisis-claim panama-ports-dispute-arbitration-spillover-effects singapore-sicc-investor-state-enforcement-role withdrawal-is-not-an-exit annulment-stay-transparency-icsid-caseload-2025 zeph-investments-australia-jurisdiction-foreign-investor exxon-russia-sakhalin-no-treaty-enforcement-gap state-owned-investors-icsid-jurisdiction-broches-test shell-bolivia-criminal-proceedings-treaty-claim',
    'Regulation & Policy': 'saudi-arabia-capital-market-foreign-investment-reform-2026 investment-arbitration-risk-signals-2026-forecasts the-investment-map-is-being-redrawn',
    'Legal Data & Methods': 'unctad-investment-policy-monitor-32-national-investment-laws uncitral-wgiii-isds-reform-drafting-record-corpus',
    'Law & Technology': 'what-the-microsoft-openai-non-merger-teaches-regulators private-equity-law-firms-mso-legal-services-regulation google-ai-training-data-publishers-class-action',
}.items():
    for s in slugs.split():
        CATEGORY[s] = cat

KEEP = {'p': 'p', 'h1': 'h2', 'h2': 'h2', 'h3': 'h3', 'h4': 'h3', 'h5': 'h3', 'h6': 'h3', 'ul': 'ul', 'ol': 'ol', 'li': 'li',
        'blockquote': 'blockquote', 'strong': 'strong', 'b': 'strong', 'em': 'em', 'i': 'em', 'br': 'br',
        'figcaption': 'figcaption', 'sup': 'sup', 'sub': 'sub', 'table': 'table', 'thead': 'thead', 'tbody': 'tbody',
        'tr': 'tr', 'td': 'td', 'th': 'th'}

def media_base(src):
    m = re.match(r'(https://static\.wixstatic\.com/media/[^/?#]+)', src or '')
    return m.group(1) if m else None

def download(url, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        subprocess.run(['curl', '-s', '-m', '60', '-A', 'Mozilla/5.0', '-o', path, url], check=False)
    return os.path.exists(path) and os.path.getsize(path) > 1000

def clean(node, slug, imgs):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            out.append(html.escape(str(c).replace('​', ''), quote=False))
            continue
        n = c.name
        if n in ('script', 'style', 'svg', 'button', 'noscript'):
            continue
        if n == 'img':
            base = media_base(c.get('src'))
            if base:
                k = len(imgs) + 1
                rel = f'images/{slug}/{k}.jpg'
                if download(f'{base}/v1/fit/w_1600,h_1600,q_85,enc_jpg/img.jpg', os.path.join(REPO, 'content', rel)):
                    imgs.append(rel)
                    out.append(f'<img src="/{rel}" alt="{html.escape(c.get("alt") or "")}">')
            continue
        if n == 'a':
            href = c.get('href') or ''
            inner = clean(c, slug, imgs)
            if href.startswith('https://www.digitallegalstudies.com/post/'):
                href = '/post/' + href.split('/post/')[1].strip('/') + '/'
            out.append(f'<a href="{html.escape(href)}">{inner}</a>' if href.startswith(('http', '/post/')) else inner)
            continue
        inner = clean(c, slug, imgs)
        if n == 'figure':
            if '<img' in inner:
                out.append(f'<figure>{inner}</figure>')
            continue
        t = KEEP.get(n)
        if t == 'br':
            out.append('<br>')
        elif t:
            if t == 'li':
                inner = re.sub(r'</?p>', '', inner)
            if t in ('p', 'h2', 'h3', 'li') and not re.sub(r'<[^>]+>|\s|&nbsp;', '', inner):
                continue
            out.append(f'<{t}>{inner.strip()}</{t}>')
        else:
            out.append(inner)
    return ''.join(out)

def yq(s):
    return json.dumps(s, ensure_ascii=False)  # JSON strings are valid YAML

report = []
os.makedirs(os.path.join(REPO, 'content', 'posts'), exist_ok=True)
for f in sorted(os.listdir(RAW)):
    if not f.endswith('.html'):
        continue
    slug = f[:-5]
    soup = BeautifulSoup(open(os.path.join(RAW, f), encoding='utf-8').read(), 'html.parser')
    ld = None
    for s in soup.find_all('script', type='application/ld+json'):
        try:
            d = json.loads(s.string or '')
        except Exception:
            continue
        if isinstance(d, dict) and d.get('@type') == 'BlogPosting':
            ld = d
    art = soup.find('article')
    body_node = art.find(attrs={'data-hook': 'post-description'})
    tags = []
    for a in art.select('a[href*="/blog/tags/"]'):
        t = a.get_text(strip=True)
        if t and t not in tags:
            tags.append(t)
    imgs = []
    body_html = re.sub(r'(<p>\s*</p>)+', '', clean(body_node, slug, imgs))
    # keep spaces that sit just inside inline tags (Markdown would drop them)
    for _ in range(3):
        body_html = re.sub(r'(\s+)(</(?:em|strong|a)>)', r'\2\1', body_html)
        body_html = re.sub(r'(<(?:em|strong)>|<a [^>]*>)(\s+)', r'\2\1', body_html)
    md = markdownify(body_html, heading_style='ATX', bullets='-', strip=['span', 'div'])
    md = re.sub(r'\n{3,}', '\n\n', md).strip() + '\n'
    published = datetime.datetime.fromisoformat(ld['datePublished'].replace('Z', '+00:00')).astimezone(SITE_TZ)
    cover = None
    img = (ld.get('image') or {}).get('url')
    if media_base(img):
        rel = f'images/{slug}/cover.jpg'
        if download(f'{media_base(img)}/v1/fit/w_1600,h_1600,q_85,enc_jpg/cover.jpg', os.path.join(REPO, 'content', rel)):
            cover = '/' + rel
    title = html.unescape(ld['headline'])
    fm = ['---',
          f'title: {yq(title)}',
          f'date: {published.date().isoformat()}',
          f'author: {yq(ld.get("author", {}).get("name", "Aişe Gül Akkoyun"))}',
          f'category: {yq(CATEGORY.get(slug, ""))}',
          f'tags: {yq(tags)}',
          f'summary: {yq(html.unescape(ld.get("description", "")).strip())}',
          f'cover: {yq(cover or "")}',
          f'show_cover: {"false" if imgs else "true"}',
          f'wix_url: {yq("https://www.digitallegalstudies.com/post/" + slug)}',
          '---', '']
    open(os.path.join(REPO, 'content', 'posts', slug + '.md'), 'w', encoding='utf-8').write('\n'.join(fm) + md)
    report.append((published.date().isoformat(), slug, CATEGORY.get(slug, '—'), len(tags), len(imgs), bool(cover), len(md.split())))

for r in sorted(report, reverse=True):
    print(*r, sep=' | ')

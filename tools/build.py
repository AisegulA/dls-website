# -*- coding: utf-8 -*-
"""Builds the Digital Legal Studies website into ./_site.

    python3 tools/build.py [--base /dls-website]

Sources
  site/                 the approved one-page design (index.html + assets). Never rewritten.
  content/posts/*.md    journal posts (Markdown + front matter). File name = URL slug: /post/<slug>/
  content/pages/*.md    simple text pages, e.g. disclaimer.md -> /disclaimer/
  content/images/       images used by posts

The home page keeps its exact markup; only the two journal entries are filled with the two
latest posts. Post, journal and text pages reuse the home page's own header, footer, styles and
script, so the design stays one design.
"""
import argparse, base64, datetime, html, math, os, re, shutil, sys
from email.utils import format_datetime
import frontmatter, markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE, CONTENT, OUT = (os.path.join(ROOT, d) for d in ('site', 'content', '_site'))
DOMAIN = 'https://www.digitallegalstudies.com'
CONTACT = os.environ.get('DLS_CONTACT_EMAIL', '').strip()  # set as a GitHub repository variable; never stored in the repo
e = lambda s: html.escape(str(s), quote=True)

ap = argparse.ArgumentParser()
ap.add_argument('--base', default='', help='URL path the site is served under, e.g. /dls-website on github.io')
BASE = ap.parse_args().base.rstrip('/')
PREVIEW = bool(BASE)  # served under a sub-path (github.io preview): keep it out of search engines until the real domain is used
import json
SITE_NAME = 'Digital Legal Studies'

def icons(P):
    return (f'<link rel="icon" href="{P}assets/icons/favicon.ico" sizes="any"/><link rel="icon" type="image/png" href="{P}assets/icons/favicon-32.png"/>'
            f'<link rel="apple-touch-icon" href="{P}assets/icons/apple-touch-icon.png"/>'
            + ('<meta name="robots" content="noindex"/>' if PREVIEW else ''))

def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('</', '<\\/') + '</script>'

ORG = {'@type': 'Organization', '@id': DOMAIN + '/#organization', 'name': SITE_NAME, 'alternateName': 'DLS', 'url': DOMAIN + '/',
       'logo': {'@type': 'ImageObject', 'url': DOMAIN + '/assets/icons/icon-512.png', 'width': 512, 'height': 512},
       'founder': {'@type': 'Person', 'name': 'Aişe Gül Akkoyun'}}

# ------------------------------------------------------------------ content
def md_html(text):
    return markdown.markdown(text, extensions=['extra', 'sane_lists', 'smarty'], output_format='html')

def inline(text):
    return re.sub(r'^<p>|</p>$', '', md_html(text).strip())

def fdate(d):
    return f'{d.day} {d.strftime("%B %Y")}'

problems = []
def load(folder, need_date=True):
    items = []
    path = os.path.join(CONTENT, folder)
    for f in sorted(os.listdir(path)):
        if not f.endswith('.md') or f.startswith('_'):
            continue
        slug = f[:-3]
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug):
            problems.append(f'{folder}/{f}: file name must be lowercase words joined by hyphens (it becomes the URL).')
            continue
        p = frontmatter.load(os.path.join(path, f))
        m = dict(p.metadata)
        if m.get('draft'):
            continue
        if not m.get('title'):
            problems.append(f'{folder}/{f}: missing "title".'); continue
        d = m.get('date')
        if need_date:
            if isinstance(d, str):
                try: d = datetime.date.fromisoformat(d)
                except ValueError: d = None
            if not isinstance(d, datetime.date):
                problems.append(f'{folder}/{f}: "date" must look like 2026-12-15.'); continue
        m.update(slug=slug, date=d, body=p.content)
        m['tags'] = [t for t in (m.get('tags') or []) if t]
        m['words'] = len(re.sub(r'[#*_>\[\]()!`-]', ' ', p.content).split())
        items.append(m)
    return items

posts = sorted(load('posts'), key=lambda p: (p['date'], p['slug']), reverse=True)
pages = load('pages', need_date=False)
if problems:
    print('Cannot build:\n  ' + '\n  '.join(problems)); sys.exit(1)

# ------------------------------------------------------------------ the approved page, as a template
index = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()

def between(s, start, end):
    a = s.index(start); b = s.index(end, a) + len(end)
    return s[a:b]

style = re.search(r'<style>(.*?)</style>', index, re.S).group(1)
logo_uri = re.search(r'src="(data:image/png;base64,[^"]+)"', index).group(1)
header = between(index, '<header class="top">', '</header>')
footer = between(index, '<footer class="footer dark" id="contact">', '</footer>')
script = between(index, '<script>', '</script>')
fonts = between(index, '<link href="https://fonts.googleapis.com" rel="preconnect"/>', 'display=swap" rel="stylesheet"/>')

def for_subpage(fragment, P):
    """Point the shared header/footer at the home page from a page P levels deep."""
    fragment = fragment.replace(f'src="{logo_uri}"', f'src="{P}assets/dls-logo.png"')
    fragment = re.sub(r'href="#', f'href="{P}#', fragment)
    return localise(fragment, P)

def localise(fragment, P):
    """Links to pages that now live on this site point here instead of to Wix."""
    fragment = fragment.replace(f'href="{DOMAIN}/blog"', f'href="{P}blog/"')
    for pg in pages:  # text pages that now live on this site (disclaimer, publications, ...)
        fragment = fragment.replace(f'href="{DOMAIN}/{pg["slug"]}"', f'href="{P}{pg["slug"]}/"')
    fragment = re.sub(rf'href="{re.escape(DOMAIN)}/post/([a-z0-9-]+)/?"', lambda m: f'href="{P}post/{m.group(1)}/"', fragment)
    if CONTACT:
        fragment = fragment.replace(f'href="{DOMAIN}/contact"', f'href="mailto:{CONTACT}"')
    return fragment

def rel_urls(fragment, P):
    """Root-relative links inside Markdown (/post/x/, /images/x.jpg) -> relative, so the site works under any base path."""
    return re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{P}', fragment)

# ------------------------------------------------------------------ home page
def label(p):
    return p.get('label') or (p.get('category') or 'Journal').capitalize()

def display_title(p):
    return inline(p.get('display_title') or p['title'])

def journal_entry(p, P=''):
    # Not loading="lazy": the design hides .journal-photo until it has loaded, and browsers never lazy-load hidden images.
    img = ''
    if p.get('cover'):
        img = (f'<img alt="{e(p.get("cover_alt", ""))}" class="journal-photo" decoding="async" onerror="this.hidden=true" '
               f'onload="this.classList.add(\'is-loaded\')" src="{P}{p["cover"].lstrip("/")}"/>')
    return (f'<article class="journal-entry">{img}<span class="eyebrow muted">{e(label(p))}</span>'
            f'<h3><a href="{P}post/{p["slug"]}/">{display_title(p)}</a></h3>'
            f'<div class="eyebrow muted">{e(p.get("author", ""))}</div></article>')

grid_open = '<div class="journal-grid reveal">'
old_grid = between(index, grid_open, '</article></div>')
home = index.replace(old_grid, grid_open + ''.join(journal_entry(p) for p in posts[:2]) + '</div>')
home = localise(home, '')
home_desc = re.search(r'<meta content="([^"]*)" name="description"/>', home).group(1)
home_head = (f'<link href="{DOMAIN}/" rel="canonical"/>' + icons('') +
    f'<link rel="alternate" type="application/rss+xml" title="DLS Journal" href="blog-feed.xml"/>'
    f'<meta property="og:site_name" content="{SITE_NAME}"/><meta property="og:type" content="website"/><meta property="og:url" content="{DOMAIN}/"/>'
    f'<meta property="og:title" content="{SITE_NAME} — Where law meets data"/><meta property="og:description" content="{home_desc}"/>'
    f'<meta property="og:image" content="{DOMAIN}/assets/icons/social-card.jpg"/><meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/>'
    f'<meta name="twitter:card" content="summary_large_image"/>'
    + jsonld({'@context': 'https://schema.org', '@graph': [ORG, {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'name': SITE_NAME,
              'alternateName': 'DLS', 'url': DOMAIN + '/', 'publisher': {'@id': DOMAIN + '/#organization'}, 'inLanguage': 'en'}]}))
home = home.replace(f'<meta content="{home_desc}" name="description"/>', f'<meta content="{home_desc}" name="description"/>' + home_head, 1)

# ------------------------------------------------------------------ shared page shell
def shell(P, title, desc, path, body, og_image=None, og_type='website', extra_head=''):
    canon = DOMAIN + path
    og = f'<meta property="og:image" content="{DOMAIN}{og_image or "/assets/icons/social-card.jpg"}"/>'
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/><meta content="width=device-width, initial-scale=1" name="viewport"/><meta content="#F3F0E7" name="theme-color"/>
<title>{e(title)}</title><meta content="{e(desc)}" name="description"/><link href="{canon}" rel="canonical"/>
<meta property="og:title" content="{e(title)}"/><meta property="og:description" content="{e(desc)}"/><meta property="og:type" content="{og_type}"/><meta property="og:url" content="{canon}"/><meta property="og:site_name" content="Digital Legal Studies"/>{og}<meta name="twitter:card" content="summary_large_image"/>
{icons(P)}{extra_head}<link rel="alternate" type="application/rss+xml" title="DLS Journal" href="{P}blog-feed.xml"/>
{fonts}
<link href="{P}assets/dls-base.css" rel="stylesheet"/><link href="{P}assets/journal.css" rel="stylesheet"/></head><body class="subpage">
<a class="skip" href="#main">Skip to content</a>
{for_subpage(header, P)}
<main id="main">{body}</main>
{for_subpage(footer, P)}
{script}
</body></html>'''

def write(path, s):
    full = os.path.join(OUT, path.strip('/'), 'index.html') if not path.endswith(('.html', '.xml', '.txt')) else os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(s)

# ------------------------------------------------------------------ build
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(SITE, OUT)
shutil.copytree(os.path.join(CONTENT, 'images'), os.path.join(OUT, 'images'))
open(os.path.join(OUT, 'assets', 'dls-logo.png'), 'wb').write(base64.b64decode(logo_uri.split(',', 1)[1]))
open(os.path.join(OUT, 'assets', 'dls-base.css'), 'w', encoding='utf-8').write(style)
shutil.copy(os.path.join(ROOT, 'tools', 'journal.css'), os.path.join(OUT, 'assets', 'journal.css'))
write('/index.html', home)

# posts
for i, p in enumerate(posts):
    P = '../../'
    newer = posts[i - 1] if i > 0 else None
    older = posts[i + 1] if i + 1 < len(posts) else None
    cover = ''
    if p.get('cover') and p.get('show_cover', True):
        cover = f'<figure class="post-cover"><img src="{P}{p["cover"].lstrip("/")}" alt="{e(p.get("cover_alt", ""))}" width="1400" loading="eager"/></figure>'
    tags = ''.join(f'<li>{e(t)}</li>' for t in p['tags'])
    nav = ''
    if older: nav += f'<a class="older" href="{P}post/{older["slug"]}/"><span class="eyebrow muted">← Earlier</span><span class="t">{e(older["title"])}</span></a>'
    if newer: nav += f'<a class="newer" href="{P}post/{newer["slug"]}/"><span class="eyebrow muted">Later →</span><span class="t">{e(newer["title"])}</span></a>'
    mins = max(1, math.ceil(p['words'] / 220))
    body = f'''<article class="section post"><div class="wrap">
<div class="toprule"><a class="eyebrow" href="{P}blog/">Journal</a><span class="eyebrow muted">{e(label(p))}</span></div>
<header class="post-head"><h1>{display_title(p)}</h1>{f'<p class="post-summary">{e(p["summary"])}</p>' if p.get('summary') else ''}
<p class="post-meta eyebrow muted"><span>{e(p.get("author", ""))}</span><span><time datetime="{p["date"].isoformat()}">{fdate(p["date"])}</time></span><span>{mins} min read</span></p></header>
{cover}<div class="prose">{rel_urls(md_html(p["body"]), P)}</div>
{f'<ul class="post-tags" aria-label="Tags">{tags}</ul>' if tags else ''}
<nav class="post-nav" aria-label="More from the journal">{nav}</nav>
<div class="more"><a class="link" href="{P}blog/">All journal entries <span aria-hidden="true" class="arrow">↘</span></a></div>
</div></article>'''
    write(f'/post/{p["slug"]}/', shell(P, f'{p["title"]} — Digital Legal Studies', p.get('summary') or p['title'], f'/post/{p["slug"]}', body,
                                        og_image=p.get('cover') or None, og_type='article',
                                        extra_head=f'<meta property="article:published_time" content="{p["date"].isoformat()}"/>' + jsonld({
                                            '@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'],
                                            'description': p.get('summary', ''), 'datePublished': p['date'].isoformat(),
                                            'author': {'@type': 'Person', 'name': p.get('author', '')},
                                            'publisher': ORG, 'mainEntityOfPage': f'{DOMAIN}/post/{p["slug"]}',
                                            **({'image': DOMAIN + p['cover']} if p.get('cover') else {}),
                                            **({'keywords': ', '.join(p['tags'])} if p['tags'] else {}),
                                            **({'articleSection': p['category']} if p.get('category') else {})})))

# journal index (/blog/ keeps the Wix address)
P = '../'
cats = [c for c in dict.fromkeys(p.get('category') for p in posts) if c]
chips = ''.join(f'<button class="chip" type="button" data-c="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in cats)
rows, year = [], None
for p in posts:
    if p['date'].year != year:
        year = p['date'].year
        rows.append(f'<h2 class="year eyebrow">{year}</h2>')
    rows.append(f'''<a class="jrow" href="{P}post/{p["slug"]}/" data-c="{e(p.get("category") or "")}">
<span class="d eyebrow muted"><time datetime="{p["date"].isoformat()}">{fdate(p["date"])}</time></span>
<span class="m"><span class="t">{display_title(p)}</span>{f'<span class="s">{e(p["summary"])}</span>' if p.get('summary') else ''}</span>
<span class="c eyebrow muted">{e(p.get("category") or "")}</span></a>''')
body = f'''<section class="section journal-index"><div class="wrap">
<div class="toprule"><span class="eyebrow">Journal</span><span class="eyebrow muted">{len(posts)} entries</span></div>
<div class="section-head"><h2>Law, <em>in perspective.</em></h2><p>Reflections on legal developments through the lens of empirical inquiry and data.</p></div>
<div class="chips" role="group" aria-label="Filter by category"><button class="chip" type="button" data-c="" aria-pressed="true">All</button>{chips}</div>
<div class="jrows">{''.join(rows)}</div></div></section>
<script>(()=>{{const b=[...document.querySelectorAll('.chip')],r=[...document.querySelectorAll('.jrow')],y=[...document.querySelectorAll('.jrows .year')];function f(c){{b.forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.c===c)));r.forEach(x=>x.hidden=!!c&&x.dataset.c!==c);y.forEach(h=>{{let n=h.nextElementSibling,v=false;while(n&&!n.classList.contains('year')){{if(!n.hidden)v=true;n=n.nextElementSibling}}h.hidden=!v}})}}b.forEach(x=>x.addEventListener('click',()=>{{f(x.dataset.c);history.replaceState(null,'',x.dataset.c?'?category='+encodeURIComponent(x.dataset.c):location.pathname)}}));const q=new URLSearchParams(location.search).get('category');if(q)f(q)}})();</script>'''
write('/blog/', shell(P, 'Journal — Digital Legal Studies', 'Reflections on legal developments through the lens of empirical inquiry and data.', '/blog', body))

# text pages (optional front matter: section, intro, books)
def book(b, P):
    return (f'<li class="book"><img src="{P}{b["cover"].lstrip("/")}" alt="" loading="lazy" width="400" height="600"/>'
            f'<cite>{e(b["title"])}</cite><small>{e(b.get("authors", ""))}{" · " + e(b["year"]) if b.get("year") else ""}</small></li>')
for pg in pages:
    P = '../'
    books = ''
    if pg.get('books'):
        books = (f'<section class="shelf-wrap"><h2 class="shelf-h">{e(pg.get("books_heading", "Books"))}</h2>'
                 f'<ul class="shelf">{"".join(book(b, P) for b in pg["books"])}</ul></section>')
    intro = f'<p class="post-summary">{e(pg["intro"])}</p>' if pg.get('intro') else ''
    body = f'''<article class="section post page-{pg["slug"]}"><div class="wrap">
<div class="toprule"><a class="eyebrow" href="{P}#{'resources' if pg['slug'] in ('publications', 'databases') else pg['slug'] if pg['slug'] == 'lexcomputa' else 'home'}">{e(pg.get("section") or "Digital Legal Studies")}</a><span class="eyebrow muted">{e(pg["title"])}</span></div>
<header class="post-head"><h1>{inline(pg.get("display_title") or pg["title"])}</h1>{intro}</header>
{books}<div class="prose wide">{rel_urls(md_html(pg["body"]), P)}</div></div></article>'''
    write(f'/{pg["slug"]}/', shell(P, f'{pg["title"]} — Digital Legal Studies', pg.get('summary') or pg['title'], f'/{pg["slug"]}', body))

# Old Wix addresses -> where that content now lives (GitHub Pages cannot send 301s; these pages redirect in the browser).
REDIRECTS = {'about': '#community', 'about-7-1': '#about', 'projects': '#research', 'publications': '#resources',
             'databases': '#resources', 'lexcomputa': '#lexcomputa', 'contact': '#contact', 'home': ''}
for c in cats:
    REDIRECTS['blog/categories/' + re.sub(r'[^a-z0-9]+', '-', c.lower()).strip('-')] = 'blog/?category=' + c.replace('&', '%26').replace(' ', '%20')
for old in [pg['slug'] for pg in pages]:
    REDIRECTS.pop(old, None)  # a real page now lives at this address
for old, target in REDIRECTS.items():
    P = '../' * (old.count('/') + 1)
    to = P + target
    write(f'/{old}/', f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><title>Digital Legal Studies</title>'
                      f'<link rel="canonical" href="{DOMAIN}/{target.lstrip("#")}"/><meta name="robots" content="noindex"/>'
                      f'<meta http-equiv="refresh" content="0; url={to}"/></head><body><p><a href="{to}">Continue to Digital Legal Studies</a></p></body></html>')

# 404 (served from any path, so it uses absolute links)
B = BASE + '/'
body = f'''<section class="section"><div class="wrap"><div class="toprule"><span class="eyebrow">404</span><span class="eyebrow muted">Page not found</span></div>
<div class="section-head"><h2>Nothing <em>here.</em></h2><p>The page may have moved when the site was rebuilt.</p></div>
<a class="link" href="{B}">Back to Digital Legal Studies <span aria-hidden="true" class="arrow">↘</span></a> &nbsp; <a class="link" href="{B}blog/">The journal <span aria-hidden="true" class="arrow">↘</span></a></div></section>'''
write('/404.html', shell(B, 'Page not found — Digital Legal Studies', 'Page not found', '/404', body))

# RSS at the Wix feed address, sitemap, robots
def rfc822(d):
    return format_datetime(datetime.datetime(d.year, d.month, d.day, 9, 0, tzinfo=datetime.timezone.utc))
items = ''.join(f'''<item><title>{e(p["title"])}</title><link>{DOMAIN}/post/{p["slug"]}</link><guid>{DOMAIN}/post/{p["slug"]}</guid>
<pubDate>{rfc822(p["date"])}</pubDate><description>{e(p.get("summary", ""))}</description>{f'<category>{e(p["category"])}</category>' if p.get("category") else ''}</item>''' for p in posts[:30])
write('/blog-feed.xml', f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Digital Legal Studies — Journal</title><link>{DOMAIN}/blog</link><description>Reflections on legal developments through the lens of empirical inquiry and data.</description><language>en</language>{items}</channel></rss>')
urls = [('/', None), ('/blog', None)] + [(f'/post/{p["slug"]}', p['date']) for p in posts] + [(f'/{g["slug"]}', None) for g in pages]
write('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
      ''.join(f'<url><loc>{DOMAIN}{u}</loc>{f"<lastmod>{d.isoformat()}</lastmod>" if d else ""}</url>' for u, d in urls) + '</urlset>')
write('/robots.txt', f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')

print(f'Built {len(posts)} posts, {len(pages)} pages, {len(REDIRECTS)} redirects into _site/ (base "{BASE or "/"}"); contact link: {"e-mail" if CONTACT else "current Wix page"}')

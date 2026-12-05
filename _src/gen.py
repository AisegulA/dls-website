# -*- coding: utf-8 -*-
"""Builds the static DLS site into ./out from the Wix export in ./raw and content.py."""
import json, os, re, shutil, subprocess, html, math, datetime
from bs4 import BeautifulSoup, NavigableString
from content import *

OUT = 'out'
CONTACT_EMAIL = os.environ.get('DLS_EMAIL', '{{DLS_CONTACT}}')  # filled at deploy time from the repository variable DLS_CONTACT
NEWSLETTER_ACTION = os.environ.get('DLS_NEWSLETTER', '')
import hashlib
VER = hashlib.md5(open('assets/site.css','rb').read() + open('assets/site.js','rb').read()).hexdigest()[:8]
BASE = os.environ.get('DLS_BASE', '').rstrip('/')  # e.g. /dls-website for a github.io preview  # form action URL of the mailing-list provider
e = lambda s: html.escape(str(s), quote=True)

# ---------------------------------------------------------------- posts
def media_url(src, w=1400):
    m = re.match(r'(https://static\.wixstatic\.com/media/[^/]+)', src)
    return f"{m.group(1)}/v1/fit/w_{w},h_{w},q_85,enc_jpg/img.jpg" if m else src

def fetch(url, path):
    if not os.path.exists(path):
        subprocess.run(['curl', '-s', '-m', '40', '-A', 'Mozilla/5.0', '-o', path, url], check=False)
    return os.path.exists(path) and os.path.getsize(path) > 1000

ALLOWED = {'p': 'p', 'h1': 'h2', 'h2': 'h2', 'h3': 'h3', 'h4': 'h3', 'h5': 'h3', 'h6': 'h3', 'ul': 'ul', 'ol': 'ol', 'li': 'li',
           'blockquote': 'blockquote', 'strong': 'strong', 'b': 'strong', 'em': 'em', 'i': 'em', 'u': 'em', 'br': 'br', 'figcaption': 'figcaption', 'sup': 'sup', 'sub': 'sub'}

def clean(node, slug, imgs):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            out.append(e(str(c).replace('​', '')))
            continue
        n = c.name
        if n in ('script', 'style', 'svg', 'button', 'noscript'):
            continue
        if n == 'img':
            src = c.get('src') or ''
            if 'static.wixstatic.com/media' in src:
                k = len(imgs) + 1
                local = f'img/posts/{slug}-{k}.jpg'
                if fetch(media_url(src), os.path.join(OUT, local)):
                    imgs.append(local)
                    out.append(f'<img src="/{local}" alt="{e(c.get("alt") or "")}" loading="lazy">')
            continue
        if n == 'a':
            href = c.get('href') or ''
            inner = clean(c, slug, imgs)
            out.append(f'<a href="{e(href)}">{inner}</a>' if href.startswith('http') else inner)
            continue
        if n == 'figure':
            inner = clean(c, slug, imgs)
            if '<img' in inner:
                out.append(f'<figure>{inner}</figure>')
            continue
        inner = clean(c, slug, imgs)
        t = ALLOWED.get(n)
        if t == 'br':
            out.append('<br>')
        elif t:
            if t == 'li':
                inner = re.sub(r'</?p>', '', inner)
            if t in ('p', 'h2', 'h3', 'li') and not re.sub(r'<[^>]+>|\s|&nbsp;', '', inner):
                continue
            out.append(f'<{t}>{inner.strip()}</{t}>' if t not in ('ul', 'ol', 'blockquote') else f'<{t}>{inner}</{t}>')
        else:
            out.append(inner)
    return ''.join(out)

def load_posts():
    meta = json.load(open('posts_meta.json'))
    posts = []
    for i, m in enumerate(meta):
        soup = BeautifulSoup(open(f"raw/{m['slug']}.html", encoding='utf-8').read(), 'html.parser')
        art = soup.find('article')
        sec = art.find(attrs={'data-hook': 'post-description'})
        tags = []
        for a in art.select('a[href*="/blog/tags/"]'):
            t = a.get_text(strip=True)
            if t and t not in tags:
                tags.append(t)
        imgs = []
        body = clean(sec, m['slug'], imgs)
        body = re.sub(r'(<p>\s*</p>)+', '', body)
        words = len(re.sub(r'<[^>]+>', ' ', body).split())
        hero = None
        if m['img'] and fetch(m['img'].replace('/v1/fit/w_1000,h_1000,al_c,q_80/file.png', '/v1/fill/w_1600,h_800,al_c,q_80,enc_jpg/hero.jpg'), f"{OUT}/img/posts/{m['slug']}-hero.jpg"):
            hero = f"/img/posts/{m['slug']}-hero.jpg"
        if '<img' in body:
            hero = None
        desc = m['desc'].split(' Background ')[0].replace('&#38;', '&').strip()
        posts.append(dict(slug=m['slug'], title=m['title'], date=m['date'], desc={'en': desc, 'tr': DESC_TR[i]},
                          cat=m['cat'] or CAT_FIX.get(m['slug'], 'Investment Arbitration'), tags=tags, body=body,
                          mins=max(1, math.ceil(words / 220)), hero=hero, words=words))
    return posts

# ---------------------------------------------------------------- templates
def url(lang, path):
    return ('/tr' if lang == 'tr' else '') + path

def fdate(d, lang):
    y, mo, da = d.split('-')
    return f"{int(da)} {T[lang]['months'][int(mo) - 1]} {y}"

LI = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V21H9z"/></svg>'

def page(lang, path, title, body, alt_path=None, desc=None, cur=None, og_image=None):
    t = T[lang]
    alt = alt_path if alt_path is not None else path
    nav = ''.join(f'<a href="{url(lang, p)}"{" class=cur aria-current=page" if cur == k else ""}>{t[k]}</a>'
                  for k, p in [('learn', '/learn/'), ('people', '/people/'), ('blog', '/blog/'), ('research', '/research/'), ('library', '/library/')])
    en_href, tr_href = (path, '/tr' + alt) if lang == 'en' else (alt, '/tr' + path)
    full_title = f'{title} · Digital Legal Studies' if title else 'Digital Legal Studies'
    canon = SITE + url(lang, path)
    d = e(desc or t['desc'])
    og = f'<meta property="og:image" content="{SITE}{og_image}">' if og_image else ''
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}{en_href}"><link rel="alternate" hreflang="tr" href="{SITE}{tr_href}">
<meta property="og:title" content="{e(full_title)}"><meta property="og:description" content="{d}"><meta property="og:url" content="{canon}"><meta property="og:type" content="website">{og}
<link rel="icon" href="/assets/favicon.png" type="image/png"><link rel="apple-touch-icon" href="/assets/favicon.png">
<link rel="alternate" type="application/rss+xml" title="Digital Legal Studies" href="/blog-feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={VER}">
</head>
<body>
<a class="skip" href="#main">{"Skip to content" if lang == "en" else "İçeriğe geç"}</a>
<header><div class="wrap bar">
<a class="logo" href="{url(lang, '/')}"><img src="/assets/dls-mark.png" alt="" width="38" height="34"><span>Digital Legal<br>Studies</span></a>
<nav aria-label="{'Main' if lang == 'en' else 'Ana menü'}">{nav}
<a href="{url(lang, '/subscribe/')}"{" class=cur aria-current=page" if cur == 'subscribe' else ""}>{t['subscribe']}</a>
<span class="lang"><a href="{en_href}" hreflang="en" lang="en"{' aria-current="true"' if lang == 'en' else ''}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{' aria-current="true"' if lang == 'tr' else ''}>TR</a></span>
</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap foot">
<a href="{url(lang, '/')}" aria-label="Digital Legal Studies"><img src="/assets/dls-logo.png" alt="Digital Legal Studies" width="64" height="60"></a>
<span class="fl"><a href="{url(lang, '/contact/')}">{t['contact']}</a><a href="{url(lang, '/legal/')}">{t['legal']}</a><a href="/blog-feed.xml">RSS</a><a href="https://github.com/AisegulA">GitHub</a></span>
<small>{t['ft']}</small>
</div></footer>
<script src="/assets/site.js?v={VER}" defer></script>
</body>
</html>
'''

def write(path, s):
    s = re.sub(r'<div class="sh"( style="[^"]*")?>(<h2>(?:(?!</h2>).)*</h2>(?:<p>(?:(?!</p>).)*</p>)?)', r'<div class="sh"\1><div>\2</div>', s)
    p = os.path.join(OUT, path.lstrip('/'))
    if p.endswith('/'):
        p += 'index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if BASE and p.endswith('.html'):
        s = re.sub(r'((?:href|src|action)=")/(?!/)', r'\1' + BASE + '/', s)
        s = re.sub(r'(url=)/(?!/)', r'\1' + BASE + '/', s)
    open(p, 'w', encoding='utf-8').write(s)

def ini(n):
    w = [x for x in n.replace('H. ', '').split() if x[0].isupper()]
    return ''.join(x[0] for x in w[:2])

def fig(lang):
    f = T[lang]['fig']; k = ['var(--acc)', '#C9A227', 'var(--mute)']
    s = '<rect x="20" y="30" width="200" height="290" rx="10" fill="var(--card)" stroke="var(--line)"/><rect x="40" y="52" width="110" height="10" rx="3" fill="var(--ink)" opacity=".8"/>'
    for i in range(9):
        y = 82 + i * 25; w = 150 - ((i * 37) % 60)
        s += f'<rect x="40" y="{y}" width="{w}" height="7" rx="3" fill="var(--mute)" opacity=".35"/><rect x="40" y="{y}" width="6" height="7" rx="2" fill="{k[i % 3]}"/>'
    for i in range(9):
        y = 85 + i * 25; ty = 88 + i * 26
        s += f'<path class="ln" d="M196 {y} C 260 {y}, 270 {ty}, 320 {ty}" fill="none" stroke="{k[i % 3]}" stroke-width="1.5" opacity=".55" stroke-dasharray="4 5"/>'
    s += '<rect x="320" y="52" width="180" height="270" rx="10" fill="var(--card)" stroke="var(--line)"/>'
    for j, h in enumerate(f):
        s += f'<text x="{334 + j * 58}" y="72" font-size="11" font-family="Inter,sans-serif" fill="var(--mute)">{h}</text>'
    for i in range(9):
        y = 80 + i * 26
        s += (f'<rect x="330" y="{y}" width="160" height="18" rx="3" fill="{"transparent" if i % 2 else "var(--accbg)"}"/><circle cx="338" cy="{y + 9}" r="4" fill="{k[i % 3]}"/>'
              f'<rect x="350" y="{y + 6}" width="30" height="6" rx="2" fill="var(--ink)" opacity=".5"/><rect x="392" y="{y + 6}" width="40" height="6" rx="2" fill="var(--ink)" opacity=".3"/><rect x="450" y="{y + 6}" width="28" height="6" rx="2" fill="var(--ink)" opacity=".3"/>')
    return f'<svg viewBox="0 0 520 360" role="img" aria-label="{e(T[lang]["figA"])}">{s}</svg>'

def steps(lang):
    return ''.join(f'<li class="rv"><b>{T[lang]["mod"]} {r}</b><span>{e(c)}</span></li>' for r, c in zip(['I', 'II', 'III', 'IV', 'V'], CLS[lang]))

def board(lang):
    return ''.join(f'<article class="rv"><div class="ph" role="img" aria-label="{e(T[lang]["photo"])} {e(n)}">{ini(n)}</div><h3>{e(n)}</h3><p>{e(U[u][lang])}</p><a class="li" href="{l}">{LI}LinkedIn</a></article>' for n, u, l in BOARD)

def post_row(p, lang, short=False):
    tags = ''.join(f'<i>{e(TAG_TR.get(x, x) if lang == "tr" else x)}</i>' for x in p['tags'][:3])
    ex = '' if short else f'<span class="ex">{e(p["desc"][lang])}</span>'
    return (f'<a class="row rv" href="/post/{p["slug"]}/" data-c="{e(p["cat"])}" data-s="{e((p["title"] + " " + p["desc"][lang] + " " + " ".join(p["tags"])).lower())}"{" hreflang=en" if lang == "tr" else ""}>'
            f'<span class="d">{fdate(p["date"], lang)}</span><span class="t" lang="en">{e(p["title"])}</span><span class="c"><i class="k">{e(CATS[p["cat"]][lang])}</i>{tags}</span>{ex}</a>')

# ---------------------------------------------------------------- pages
def build():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(f'{OUT}/img/posts')
    shutil.copytree('../dls-site/covers', f'{OUT}/covers')
    shutil.copytree('assets', f'{OUT}/assets')
    posts = load_posts()
    for lang in ('en', 'tr'):
        t = T[lang]
        # home
        h = HOME[lang]
        body = f'''<section class="wrap hero"><img class="mark rv" src="/assets/dls-mark.png" alt="" width="72" height="64"><span class="eye">Digital Legal Studies</span>
<h1>{h['h1']}</h1><p class="lead">{t['heroP']}</p>
<div class="cta"><a class="btn" href="{url(lang, '/learn/')}">{t['heroB1']}</a><a class="btn" href="{url(lang, '/research/')}">{h['b2']}</a></div><span class="down" aria-hidden="true"></span></section>
<section class="alt"><div class="wrap band two"><div><span class="eye">{h['fe']}</span><h2>Digital Legal <em>Studies.</em></h2><hr class="rule"></div>
<div>{''.join(f'<p>{x}</p>' for x in h['fp'])}<div class="facts">{''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in h['facts'])}</div></div></div></section>
<section class="wrap band"><div class="sh"><div><span class="eye">{h['we']}</span><h2>{t['wsH']}</h2><p>{t['wsP']}</p></div><a href="{url(lang, '/learn/')}">{t['wsL']}</a></div><ol class="steps">{steps(lang)}</ol></section>
<section class="alt"><div class="wrap band"><div class="sh"><div><span class="eye">{h['ae']}</span><h2>{t['abH']}</h2><p>{t['abP']}</p></div><a href="{url(lang, '/people/')}">{t['abL']}</a></div><div class="adv">{board(lang)}</div></div></section>
<section class="wrap band"><div class="sh"><div><span class="eye">{h['be']}</span><h2>{t['fbH']}</h2></div><a href="{url(lang, '/blog/')}">{t['fbL']}</a></div><div class="rows">{''.join(post_row(p, lang) for p in posts[:3])}</div></section>
<section class="alt"><div class="wrap band subbox"><span class="eye">{h['se']}</span><h2>{t['sbH']}</h2><p>{t['sbP']}</p><a class="btn fill" href="{url(lang, '/subscribe/')}">{t['subscribe']}</a></div></section>'''
        write(url(lang, '/'), page(lang, '/', '', body))
        # learn
        trc = ''
        if lang == 'tr':
            trc = ('<div class="sh" style="margin-top:64px"><h2>Kararları Veri Olarak Okumak</h2><p>Hukukçular için Türkçe bir mini ders: altı kısa ders; her biri bir sayfalık anlatım ve tarayıcıda açılan bir çalışma defteriyle. 2027’de yayında.</p></div>'
                   '<ol class="steps three">' + ''.join(f'<li class="rv"><b>Ders {i + 1}</b><span>{c}</span></li>' for i, c in enumerate(TR_COURSE)) + '</ol>')
        body = f'''<section class="wrap band"><h1 class="pt">{t['learn']}</h1><p class="lead">{t['lrP']}</p>
<div class="sh" style="margin-top:48px"><h2>{t['wsH']}</h2><p>{t['lrWs']}</p></div><ol class="steps">{steps(lang)}</ol>{trc}</section>'''
        write(url(lang, '/learn/'), page(lang, '/learn/', t['learn'], body, cur='learn'))
        # people
        team = ''.join(f'<article class="rv"><div class="ph" role="img" aria-label="{e(t["photo"])} {e(n)}">{ini(n)}</div><b>{e(n)}</b><span>{" · ".join(e(R[r][lang]) for r in rs)}<br>{e(U[u][lang])}</span><a class="li" href="{l}">{LI}LinkedIn</a></article>' for n, rs, u, l in TEAM)
        body = f'''<section class="wrap band"><h1 class="pt">{t['people']}</h1>
<div class="sh" style="margin-top:44px"><h2>{t['abH']}</h2><p>{t['abP']}</p></div><div class="adv">{board(lang)}</div>
<div class="sh" style="margin-top:64px"><h2>{t['tmH']}</h2></div><div class="team">{team}</div></section>'''
        write(url(lang, '/people/'), page(lang, '/people/', t['people'], body, cur='people'))
        # blog
        cats = [c for c in CATS if any(p['cat'] == c for p in posts)]
        chips = f'<button class="chip" type="button" data-c="" aria-pressed="true">{t["all"]}</button>' + ''.join(f'<button class="chip" type="button" data-c="{e(c)}" aria-pressed="false">{e(CATS[c][lang])}</button>' for c in cats)
        note = f'<p class="note">{t["blEn"]}</p>' if lang == 'tr' else ''
        body = f'''<section class="wrap band"><h1 class="pt">{t['blog']}</h1><p class="lead">{t['blP']}</p>{note}
<div class="chips" role="group" aria-label="{'Filter by category' if lang == 'en' else 'Kategoriye göre süz'}">{chips}</div>
<label class="vh" for="q">{t['search']}</label><input id="q" class="search" type="search" placeholder="{t['search']}">
<div class="rows" id="posts">{''.join(post_row(p, lang) for p in posts)}</div><p id="empty" class="note" hidden>{t['noPosts']}</p></section>'''
        write(url(lang, '/blog/'), page(lang, '/blog/', t['blog'], body, cur='blog'))
        # research
        stops = ''.join(f'<div class="stop rv"><h3>{e(a[lang])}</h3><p>{e(b[lang])}</p><p class="to"><b>{t["rsTo"]}:</b> {e(c[lang])}</p></div>' for a, b, c in PROJECTS)
        body = f'<section class="wrap band"><h1 class="pt">{t["research"]}</h1><p class="lead">{t["rsP"]}</p><div class="road">{stops}</div></section>'
        write(url(lang, '/research/'), page(lang, '/research/', t['research'], body, cur='research'))
        # library
        books = ''.join(f'<div class="book rv" lang="en"><img class="cover" src="/covers/{c}.jpg" alt="{e(t["cover"])} {e(ti)}" loading="lazy" width="240" height="360"><b class="bt">{e(ti)}</b><p>{e(a)}, {y}</p></div>' for c, a, ti, y in BOOKS)
        dbs = ''.join(f'<a class="card rv" href="{u_}"><span class="tag{"" if k == "d" else " b"}">{e(KT[k][lang])}</span><h3>{e(n)}</h3><p>{e(d[lang])}</p></a>' for k, n, u_, d in DBS)
        body = f'''<section class="wrap band"><h1 class="pt">{t['library']}</h1><p class="lead">{t['lbP']}</p>
<h2 class="h2">{t['lbR']}</h2><div class="shelf">{books}</div><h2 class="h2" id="databases">{t['lbD']}</h2><div class="grid">{dbs}</div></section>'''
        write(url(lang, '/library/'), page(lang, '/library/', t['library'], body, cur='library'))
        # subscribe
        if NEWSLETTER_ACTION:
            form = f'<form class="form" action="{e(NEWSLETTER_ACTION)}" method="post"><label for="em">{t["suL"]}</label><input id="em" name="email" type="email" required class="search" placeholder="you@university.edu"><button class="btn fill" type="submit">{t["suB"]}</button></form>'
        else:
            form = f'<p class="note">{"To subscribe, write to" if lang == "en" else "Abone olmak için yazın:"} <a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a></p>'
        body = f'<section class="wrap band narrow"><h1 class="pt">{t["sbH"]}</h1><p class="lead">{t["suP"]}</p>{form}</section>'
        write(url(lang, '/subscribe/'), page(lang, '/subscribe/', t['subscribe'], body, cur='subscribe'))
        # contact
        body = f'<section class="wrap band narrow"><h1 class="pt">{t["ctH"]}</h1><p class="lead">{t["ctP"]}</p><p class="big"><a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a></p></section>'
        write(url(lang, '/contact/'), page(lang, '/contact/', t['contact'], body))
        # legal
        lg = ''
        for k, v in LEGAL[lang]:
            lg += f'<{k}>{e(v)}</{k}>' if k != 'ul' else '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in v) + '</ul>'
        write(url(lang, '/legal/'), page(lang, '/legal/', t['legal'], f'<section class="wrap band narrow prose"><h1 class="pt">{t["legal"]}</h1>{lg}</section>'))
        # 404 (one file, English with Turkish line)
    # posts (English pages at the old Wix paths)
    for i, p in enumerate(posts):
        nav = ''
        if i > 0:
            nav += f'<a href="/post/{posts[i - 1]["slug"]}/"><small>{T["en"]["newer"]}</small>{e(posts[i - 1]["title"])}</a>'
        if i < len(posts) - 1:
            nav += f'<a class="r" href="/post/{posts[i + 1]["slug"]}/"><small>{T["en"]["older"]}</small>{e(posts[i + 1]["title"])}</a>'
        tags = ''.join(f'<i>{e(x)}</i>' for x in p['tags'])
        hero = f'<img class="hero-img" src="{p["hero"]}" alt="" width="1600" height="800">' if p['hero'] else ''
        body = f'''<article class="wrap band post">
<p class="meta"><a href="/blog/">{T['en']['back']}</a></p>
<p class="kicker">{e(CATS[p['cat']]['en'])}</p>
<h1>{e(p['title'])}</h1>
<p class="meta">Aişe Gül Akkoyun · <time datetime="{p['date']}">{fdate(p['date'], 'en')}</time> · {p['mins']} {T['en']['minRead']}</p>
{hero}
<div class="prose">{p['body']}</div>
<p class="c tags">{tags}</p>
<div class="subbox"><div><h2>{T['en']['sbH']}</h2><p>{T['en']['sbP']}</p></div><a class="btn fill" href="/subscribe/">{T['en']['subscribe']}</a></div>
<nav class="pn" aria-label="More posts">{nav}</nav>
</article>'''
        write(f'/post/{p["slug"]}/', page('en', f'/post/{p["slug"]}/', p['title'], body, alt_path='/blog/', desc=p['desc']['en'], cur='blog', og_image=p['hero']))
    # redirects from old Wix paths
    redirects = {'/about': '/people/', '/projects': '/research/', '/publications': '/library/', '/databases': '/library/#databases',
                 '/lexcomputa': '/learn/', '/disclaimer': '/legal/', '/home': '/'}
    for src, dst in redirects.items():
        write(src + '/', f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE}{dst}"><meta http-equiv="refresh" content="0; url={dst}"><meta name="robots" content="noindex"></head><body><p><a href="{dst}">This page has moved.</a></p></body></html>')
    # 404
    write('/404.html', page('en', '/404.html', T['en']['notFound'], f'<section class="wrap band narrow"><h1 class="pt">{T["en"]["notFound"]}</h1><p class="lead">{T["en"]["notFoundP"]}</p><p class="lead" lang="tr">{T["tr"]["notFoundP"]}</p><p><a class="btn fill" href="/">{T["en"]["home"]}</a></p></section>').replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="x-canonical"'))
    # RSS at the old Wix feed path
    items = ''.join(f'<item><title>{e(p["title"])}</title><link>{SITE}/post/{p["slug"]}/</link><guid>{SITE}/post/{p["slug"]}/</guid><pubDate>{datetime.datetime.strptime(p["date"], "%Y-%m-%d").strftime("%a, %d %b %Y 09:00:00 +0100")}</pubDate><category>{e(p["cat"])}</category><description>{e(p["desc"]["en"])}</description></item>' for p in posts)
    open(f'{OUT}/blog-feed.xml', 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Digital Legal Studies</title><link>{SITE}/blog/</link><description>{e(T["en"]["blP"])}</description><language>en</language>{items}</channel></rss>')
    # sitemap, robots, CNAME, favicon
    paths = ['/', '/learn/', '/people/', '/blog/', '/research/', '/library/', '/subscribe/', '/contact/', '/legal/']
    locs = [SITE + p for p in paths] + [SITE + '/tr' + p for p in paths] + [f'{SITE}/post/{p["slug"]}/' for p in posts]
    open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{l}</loc></url>' for l in locs) + '</urlset>')
    open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    open(f'{OUT}/CNAME', 'w').write('www.digitallegalstudies.com\n')
    open(f'{OUT}/.nojekyll', 'w').write('')
    open(f'{OUT}/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#14202E"/><text x="32" y="40" font-family="Arial,sans-serif" font-size="22" font-weight="700" fill="#F7F6F2" text-anchor="middle">DLS</text></svg>')
    return posts

if __name__ == '__main__':
    ps = build()
    print(len(ps), 'posts;', sum(1 for p in ps if p['hero']), 'heroes;', sum(p['body'].count('<img') for p in ps), 'inline images')

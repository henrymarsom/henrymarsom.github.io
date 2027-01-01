"""Builds the portfolio into ./site. Edit PROJECTS below, then run: python3 build.py

Text in a ("todo", "...") item renders as a highlighted prompt. Replace it with your own writing.
"""
import os, shutil, html
from bloom_page import BLOOM
from qubesat_page import QUBESAT
from pages_new import J3D, OPENCAL, WING, BAYMAX

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "fonts")
KATEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "katex")

# Each section: (id, heading, [blocks]). Block types:
#   ("todo", text)                    prompt for you to replace
#   ("p", text)                       finished paragraph
#   ("fig", file, caption)            one figure
#   ("wide", file, caption)           figure that runs into the margin
#   ("pair", (file, cap), (file, cap))
#   ("eq", latex)                     display equation
#   ("specs", [(label, value), ...])  two-column table
PROJECTS = [
  QUBESAT,

  OPENCAL,

  BLOOM,

  WING,

  BAYMAX,

  J3D,

]

# short lines that appear under each title on the projects page when you hover
BLURBS = {
    "qubesat": "Project Manager of a 2U CubeSat",
    "opencal": "Volumetric 3D printer made open source",
    "bloom": "Adaptive strength trainer for older adults",
    "wing-mount": "Optimized front-wing mount",
    "baymax": "An autonomous hospital supply robot",
    "j3d": "A modular wearable gripper",
}

# your edits to the page text live in text/<project>.txt (see text_io.py)
import text_io
PROJECTS = text_io.apply(PROJECTS)

THEME_BOOT = ("<script>(function(){var t;try{t=localStorage.getItem('theme')}catch(e){}"
              "if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';"
              "document.documentElement.setAttribute('data-theme',t)})();</script>")

# First open of the site in a tab: everything draws itself in. Refreshes and later pages skip it.
INTRO_BOOT = """<script>(function(){var d=document.documentElement;try{var f=/[?&]intro/.test(location.search);if(f)history.replaceState(null,'',location.pathname+location.hash);if(sessionStorage.getItem('strip:home')||sessionStorage.getItem('strip:more'))d.classList.add('strip-wait');if(!f&&(sessionStorage.getItem('seen')||matchMedia('(prefers-reduced-motion: reduce)').matches))return;sessionStorage.setItem('seen','1');if(document.visibilityState==='hidden')d.setAttribute('data-intro-pending','1');else d.classList.add('intro')}catch(e){}})();</script>"""

import hashlib as _h
# version tag on the stylesheet and script, so browsers fetch fresh copies after every update
VER = _h.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "style.css"), "rb").read() + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "site.js"), "rb").read()).hexdigest()[:8]

def head(title, root, math=False):
    k = ""
    if math:
        k = (f'<link rel="stylesheet" href="{root}assets/katex/katex.min.css">'
             f'<script defer src="{root}assets/katex/katex.min.js"></script>'
             f'<script defer src="{root}assets/katex/contrib/auto-render.min.js" '
             "onload=\"renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\\\(',right:'\\\\)',display:false}]})\"></script>")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="Henry Marsom, mechanical engineering projects.">
{THEME_BOOT}
{INTRO_BOOT}
<link rel="preload" href="{root}assets/fonts/archivo-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/style.css?v={VER}">
{k}
<script defer src="{root}assets/site.js?v={VER}"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>"""

def bar(root, current):
    def link(name, href):
        cur = ' aria-current="page"' if current == name else ""
        return f'<a href="{root}{href}"{cur}>{name}</a>'
    return f"""<header class="bar">
  <a class="name" href="{root}index.html">Henry Marsom</a>
  <nav>{link("Projects", "index.html")}{link("About me", "about.html")}</nav>
  <button class="switch" type="button" aria-label="Dark mode" aria-pressed="false"><span class="track"><span class="knob"></span></span><span class="lbl">Light</span></button>
</header>"""

FOOT = """<footer class="foot"><span>Henry Marsom, UC Berkeley mechanical engineering</span><a href="mailto:charleshenrymarsom@gmail.com">charleshenrymarsom@gmail.com</a></footer>
</body>
</html>"""

def img(root, path, alt):
    return f'<img src="{root}{path}" alt="{html.escape(alt)}" data-ph="{path}" loading="lazy">'

def more_track(cur):
    root = "../"
    others = [q for q in PROJECTS if q["slug"] != cur["slug"]]
    def tile(q, hidden):
        extra = ' aria-hidden="true" tabindex="-1"' if hidden else ""
        return (f'<a class="m-tile" href="{q["slug"]}.html"{extra}>'
                f'<span class="m-img">{img(root, f"images/{q['slug']}/scroll.png", "" if hidden else q["title"])}</span>'
                f'<span class="m-name">{html.escape(q["title"])}</span></a>')
    # four copies so the loop never shows a gap on wide screens; only the first is read out
    return "".join(tile(q, k > 0) for k in range(4) for q in others)

def landing():
    root = ""
    tiles, rows = [], []
    for p in PROJECTS:
        thumb = f"images/{p['slug']}/scroll.png"
        tiles.append((p, thumb))
    def tile(p, thumb, hidden):
        extra = ' aria-hidden="true" tabindex="-1"' if hidden else ""
        return (f'<a class="m-tile" href="projects/{p["slug"]}.html"{extra}>'
                f'<span class="m-img">{img(root, thumb, "" if hidden else p["title"])}</span>'
                f'<span class="m-name">{html.escape(p["title"])}</span></a>')
    track = "".join(tile(p, t, False) for p, t in tiles) + "".join(tile(p, t, True) for p, t in tiles)
    for i, p in enumerate(PROJECTS):
        side = "left" if i % 2 == 0 else "right"
        rows.append(f"""<li class="row {side}"><a href="projects/{p['slug']}.html">
  <span class="row-img">{img(root, f"images/{p['slug']}/thumb.jpg", p['title'])}</span>
  <span class="row-text"><span class="row-title">{html.escape(p['title'])}</span><span class="row-blurb">{html.escape(BLURBS.get(p['slug'], ''))}</span></span>
</a></li>""")
    return f"""{head("Henry Marsom, projects", root)}
{bar(root, "Projects")}
<main id="main">
<div class="marquee" aria-label="Projects">
  <div class="m-track">{track}</div>
</div>
<ol class="rows">
{''.join(rows)}
</ol>
</main>
{FOOT}"""

GALLERY_JS = """<script>(function(){var f=document.currentScript.previousElementSibling;var t=f.querySelector('.g-track'),c=f.querySelector('.g-count'),n=t.children.length;
function i(){return Math.round(t.scrollLeft/t.clientWidth)}function u(){c.textContent=(i()+1)+' / '+n}
f.querySelector('.g-prev').onclick=function(){t.scrollBy({left:-t.clientWidth,behavior:'smooth'})};
f.querySelector('.g-next').onclick=function(){t.scrollBy({left:t.clientWidth,behavior:'smooth'})};
t.addEventListener('scroll',function(){window.requestAnimationFrame(u)});
t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();t.scrollBy({left:t.clientWidth,behavior:'smooth'})}if(e.key==='ArrowLeft'){e.preventDefault();t.scrollBy({left:-t.clientWidth,behavior:'smooth'})}});})();</script>"""

def render_block(b, root, figno):
    kind = b[0]
    if kind == "todo":
        return f'<p><span class="todo">{html.escape(b[1])}</span></p>', figno
    if kind == "p":
        return f"<p>{b[1]}</p>", figno
    if kind == "eq":
        return f'<div class="eq">$${b[1]}$$</div>', figno
    if kind == "specs":
        rows = "".join(f"<tr><th>{html.escape(a)}</th><td>{html.escape(v)}</td></tr>" for a, v in b[1])
        return f'<table class="specs">{rows}</table>', figno
    if kind in ("fig", "wide"):
        figno += 1
        cl = (["wide"] if kind == "wide" else []) + (["natural"] if len(b) > 3 and b[3] == "natural" else [])
        cls = f' class="{" ".join(cl)}"' if cl else ""
        return (f'<figure{cls}><div class="well">{img(root, b[1], b[2])}</div>'
                f'<figcaption><b>Fig. {figno}</b>{html.escape(b[2])}</figcaption></figure>'), figno
    if kind == "gallery":
        items = "".join(f'<a class="g-item" href="{root}{src}" target="_blank" rel="noopener"><img src="{root}{src}" alt="{html.escape(cap)}" loading="lazy"><span>{html.escape(cap)}</span></a>' for src, cap in b[1])
        n = len(b[1])
        return (f'<figure class="gallery"><div class="g-track" tabindex="0" aria-label="Drawings, scroll sideways">{items}</div>'
                f'<div class="g-nav"><button type="button" class="g-prev" aria-label="Previous drawing">&larr;</button>'
                f'<span class="g-count">1 / {n}</span><button type="button" class="g-next" aria-label="Next drawing">&rarr;</button></div>'
                f'<figcaption>{html.escape(b[2])}</figcaption></figure>' + GALLERY_JS), figno
    if kind == "list":
        return "<ul>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>", figno
    if kind == "table":
        head_ = "".join(f"<th>{h}</th>" for h in b[1])
        body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in b[2])
        cap = f"<figcaption>{b[3]}</figcaption>" if len(b) > 3 else ""
        return f'<figure class="tbl"><div class="tbl-scroll"><table class="data"><thead><tr>{head_}</tr></thead><tbody>{body}</tbody></table></div>{cap}</figure>', figno
    if kind == "callouts":
        figno += 1
        _, src, W, H, items, cap = b
        g = []
        for n, tx, ty, bx, by, _l in items:
            dx, dy = bx - tx, by - ty; L = (dx*dx + dy*dy) ** .5 or 1
            ex, ey = bx - dx / L * 26, by - dy / L * 26
            g.append(f'<line x1="{tx}" y1="{ty}" x2="{ex:.0f}" y2="{ey:.0f}"/><circle class="dot" cx="{tx}" cy="{ty}" r="6"/>'
                     f'<circle class="ball" cx="{bx}" cy="{by}" r="26"/><text x="{bx}" y="{by}">{n}</text>')
        legend = "".join(f"<li><b>{n}</b>{html.escape(l)}</li>" for n, *_r, l in items)
        return (f'<figure class="callout-fig"><div class="well callout" style="aspect-ratio:{W}/{H}">{img(root, src, cap)}'
                f'<svg viewBox="0 0 {W} {H}" aria-hidden="true">{"".join(g)}</svg></div>'
                f'<ol class="legend">{legend}</ol>'
                f'<figcaption><b>Fig. {figno}</b>{html.escape(cap)}</figcaption></figure>'), figno
    if kind == "svgfig":
        figno += 1
        return (f'<figure><div class="well svg">{b[1]}</div>'
                f'<figcaption><b>Fig. {figno}</b>{html.escape(b[2])}</figcaption></figure>'), figno
    if kind == "pair":
        out = []
        for f, c in b[1:]:
            figno += 1
            out.append(f'<figure><div class="well">{img(root, f, c)}</div><figcaption><b>Fig. {figno}</b>{html.escape(c)}</figcaption></figure>')
        return '<div class="pair">' + "".join(out) + "</div>", figno
    raise ValueError(kind)

def project(i):
    p = PROJECTS[i]
    root = "../"
    figno = 0
    secs, navs = [], []
    for sid, h, blocks in p["sections"]:
        parts = []
        for b in blocks:
            s, figno = render_block(b, root, figno)
            parts.append(s)
        secs.append(f'<section id="{sid}"><h2>{html.escape(h)}</h2>{"".join(parts)}</section>')
        navs.append(f'<li><a href="#{sid}">{html.escape(h)}</a></li>')
    tb = "".join(f"<div><dt>{html.escape(a)}</dt><dd>{html.escape(v)}</dd></div>" for a, v in p["block"] if a in ("Role", "Tools"))
    prv = PROJECTS[i - 1]; nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    return f"""{head(p['title'] + ', Henry Marsom', root, math=True)}
{bar(root, "")}
<main id="main">
<div class="p-hero"><div class="well">{img(root, p.get("hero", f"images/{p['slug']}/hero.jpg"), p['title'])}</div></div>
<div class="p-title">
  <h1>{html.escape(p['title'])}</h1>
  <p class="dek">{p["dek"] if p.get("dek") else '<span class="todo">One sentence: what it is and what you did.</span>'}</p>
  {('<dl class="stats">' + "".join(f"<div><dt>{html.escape(l)}</dt><dd>{html.escape(v)}</dd></div>" for v, l in p["stats"]) + "</dl>") if p.get("stats") else ""}
</div>
<div class="p-body">
  <nav class="p-nav" aria-label="Sections"><ol>{''.join(navs)}</ol></nav>
  <article class="p-main">{''.join(secs)}</article>
</div>
<section class="more" aria-labelledby="more-h">
  <h2 id="more-h">Check out some of my other work</h2>
  <div class="marquee"><div class="m-track">{more_track(p)}</div></div>
</section>
</main>
{FOOT}"""

ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/></svg>'
ICON_IN = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V16M8 7.6v.1M11.5 16v-5.5M11.5 13c0-1.6 1-2.6 2.3-2.6s2.2.9 2.2 2.6V16"/></svg>'
ICON_DOC = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 15.5h6M9 9h2"/></svg>'

def about():
    root = ""
    return f"""{head("About me, Henry Marsom", root)}
{bar(root, "About me")}
<main id="main" class="about">
  <div>
    <h1>About me</h1>
    <p>I am a second-year at the University of California, Berkeley, majoring in mechanical engineering with a minor in electrical engineering and computer science (EECS). I enjoy working on technically challenging projects and continuously improving my skills. I'm especially interested in space and robotics technology.</p>
    <p>Please reach out if you are interested in collaborating on a project!</p>
    <ul class="contact">
      <li><a href="mailto:charleshenrymarsom@gmail.com">{ICON_MAIL}<span>Email</span></a></li>
      <li><a href="https://www.linkedin.com/in/henry-marsom" rel="noopener">{ICON_IN}<span>LinkedIn</span></a></li>
      <li><a href="Henry_Marsom_Resume.pdf">{ICON_DOC}<span>Resume</span></a></li>
    </ul>
  </div>
  <div class="portrait"><div class="well">{img(root, "images/about/portrait.jpg", "Henry Marsom")}</div></div>
</main>
{FOOT}"""

INTRO_SETS = {
    "index": [".marquee .m-tile:nth-child(-n+9)", ".rows .row:nth-child(-n+2) > a", ".rows .row:nth-child(-n+2) .row-img", ".rows .row:nth-child(-n+2) .row-title"],
    "about": [".about h1", ".about p", ".about .contact li", ".about .portrait", ".foot > *"],
    "project": [".p-hero", ".p-title h1", ".p-title .dek", ".p-title .stats > div", ".p-nav li:nth-child(-n+12)"],
}
def mark_intro(page, kind):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(page, "html.parser")
    els = soup.select(", ".join([".bar .name", ".bar nav a", ".bar .switch"] + INTRO_SETS[kind]))
    for i, el in enumerate(els):
        el["class"] = el.get("class", []) + ["m-on"]
        el["style"] = (el.get("style", "") + f";--i:{i}").lstrip(";")
    return str(soup)

def build():
    # Regenerate pages and assets; never touch site/images (your photos live there).
    for d in ["assets", "projects", "resume"]:
        if os.path.exists(os.path.join(OUT, d)):
            shutil.rmtree(os.path.join(OUT, d))
    os.makedirs(os.path.join(OUT, "assets", "fonts"))
    os.makedirs(os.path.join(OUT, "projects"))
    pdf = os.path.join(SRC, "Henry_Marsom_Resume.pdf")
    if os.path.exists(pdf):
        shutil.copy(pdf, OUT)
    shutil.copy(os.path.join(SRC, "style.css"), os.path.join(OUT, "assets"))
    shutil.copy(os.path.join(SRC, "site.js"), os.path.join(OUT, "assets"))
    shutil.copy(os.path.join(FONTS, "archivo-latin-wdth-normal.woff2"), os.path.join(OUT, "assets", "fonts", "archivo-wdth-normal.woff2"))
    shutil.copy(os.path.join(FONTS, "archivo-latin-wdth-italic.woff2"), os.path.join(OUT, "assets", "fonts", "archivo-wdth-italic.woff2"))
    os.makedirs(os.path.join(OUT, "assets", "katex", "contrib"))
    for f in ["katex.min.css", "katex.min.js"]:
        shutil.copy(os.path.join(KATEX, f), os.path.join(OUT, "assets", "katex"))
    shutil.copy(os.path.join(KATEX, "contrib", "auto-render.min.js"), os.path.join(OUT, "assets", "katex", "contrib"))
    shutil.copytree(os.path.join(KATEX, "fonts"), os.path.join(OUT, "assets", "katex", "fonts"))
    open(os.path.join(OUT, "index.html"), "w").write(landing())
    open(os.path.join(OUT, "about.html"), "w").write(about())
    for i, p in enumerate(PROJECTS):
        open(os.path.join(OUT, "projects", p["slug"] + ".html"), "w").write(project(i))
        os.makedirs(os.path.join(OUT, "images", p["slug"]), exist_ok=True)
    os.makedirs(os.path.join(OUT, "images", "about"), exist_ok=True)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    # keep old links working
    redirect = '<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={0}"><link rel="canonical" href="{0}"><a href="{0}">Continue</a>'
    open(os.path.join(OUT, "projects", "index.html"), "w").write(redirect.format("../index.html"))
    os.makedirs(os.path.join(OUT, "resume"), exist_ok=True)
    open(os.path.join(OUT, "resume", "index.html"), "w").write(redirect.format("../Henry_Marsom_Resume.pdf"))
    print("built", 2 + len(PROJECTS), "pages")

if __name__ == "__main__":
    build()

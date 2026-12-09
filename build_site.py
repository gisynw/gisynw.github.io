#!/usr/bin/env python3
"""Build the static website from data/site.json.

    python build_site.py      # writes index.html, 3d-maps.html, historical-maps.html, teaching.html

CV data (publications, grants, awards, talks, courses, service) lives in data/site.json and is
shared with generate_cv.py and update_from_scholar.py. Page copy that only the website uses is
written inline below. Styling and behaviour: assets/site.css and assets/site.js.
"""

from html import escape as e
import json
import re
from pathlib import Path

from generate_cv import load_info

ROOT = Path(__file__).resolve().parent
SITE = 'https://gisynw.github.io'
EMAIL = 'ywu@uca.edu'
SCHOLAR = 'https://scholar.google.com/citations?user=xVDuszoAAAAJ&hl=en'
ATLAS = 'https://gisyaliny.github.io/uca_3d_campus'
VIDEO = 'https://www.youtube.com/watch?v=qDBbBWzxtkI'
UCA_PAGE = 'https://uca.edu/geography/faculty/yanan-wu/'
SOCIAL = [  # (label, url, Font Awesome class)
    ('GitHub', 'https://github.com/gisynw', 'fa-brands fa-github'),
    ('Medium', 'https://ywu120766.medium.com/', 'fa-brands fa-medium'),
    ('LinkedIn', 'https://www.linkedin.com/in/giswu/', 'fa-brands fa-linkedin-in'),
    ('Google Scholar', SCHOLAR, 'fa-brands fa-google-scholar'),
    ('Email', f'mailto:{EMAIL}', 'fa-solid fa-envelope'),
]
# Home-page anchors and separate pages, in header order. data-spy only applies on the home page.
NAV = [('about', 'About'), ('research', 'Research'), ('publications', 'Publications'),
       ('grants', 'Grants'), ('awards', 'Awards'), ('students', 'Students')]
PAGES = [('3d-maps.html', '3D Maps'), ('teaching.html', 'Teaching &amp; Outreach')]


# ---------------------------------------------------------------- shared chrome

def head(title, description, path, extra=''):
    url = f'{SITE}/{path}' if path else SITE
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{e(description)}">
<meta name="author" content="Yanan Wu">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/Images/site/earth.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{e(description)}">
<link rel="icon" href="https://uca.edu/geography/wp-content/themes/ursidae/images/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500;6..72,600&amp;family=Public+Sans:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.6.0/css/all.min.css">
<link rel="stylesheet" href="assets/site.css">
{extra}</head>
<body>
'''


LIGHTBOX = ('<div class="lightbox" role="dialog" aria-modal="true" aria-label="Enlarged photo">'
            '<button type="button" aria-label="Close"><i class="fa-solid fa-xmark"></i></button>'
            '<figure><img alt=""><figcaption></figcaption></figure></div>')


def social(theme):
    links = ''.join(
        f'<a href="{e(url)}" aria-label="{label}" title="{label}"'
        f'{"" if url.startswith("mailto:") else " target=\"_blank\" rel=\"noopener\""}>'
        f'<i class="{icon}" aria-hidden="true"></i></a>'
        for label, url, icon in SOCIAL)
    return f'<div class="social {theme}">{links}</div>'


def header(active):
    """active: 'home' or a page file name. Same header on every page."""
    home = active == 'home'
    links = ''.join(
        f'<a href="{"" if home else "index.html"}#{key}"{f" data-spy={chr(34)}{key}{chr(34)}" if home else ""}>{label}</a>'
        for key, label in NAV)
    links += ''.join(
        f'<a href="{href}"{" class=\"is-active\" aria-current=\"page\"" if href == active else ""}>{label}</a>'
        for href, label in PAGES)
    return f'''<header class="site-header">
<nav class="wrap" aria-label="Main">
<a class="brand" href="index.html"><img src="Images/site/avatar.jpg" alt="" width="42" height="42"><span><b>Yanan Wu</b><small>Geography, University of Central Arkansas</small></span></a>
<div class="nav-links">{links}<a class="nav-cv" href="cv.html">CV</a></div>
</nav>
</header>
'''


def footer(script=True):
    explore = ''.join(f'<a href="index.html#{k}">{v}</a>' for k, v in NAV[:3])
    explore += ''.join(f'<a href="{h}">{v}</a>' for h, v in PAGES) + '<a href="cv.html">Curriculum vitae</a>'
    elsewhere = ''.join(f'<a href="{e(u)}" target="_blank" rel="noopener">{l}</a>' for l, u, _ in SOCIAL[:4])
    elsewhere += f'<a href="{UCA_PAGE}" target="_blank" rel="noopener">UCA faculty page</a>'
    return f'''<footer class="site-footer">
<div class="wrap cols">
<div style="display:flex;flex-direction:column;gap:14px">
<div class="who"><img src="Images/site/avatar.jpg" alt="" width="52" height="52"><div><b>Yanan Wu</b> <span class="zh" style="color:#ddd0f0;font-size:18px">吴亚南</span></div></div>
<p style="color:#ddd0f0">Assistant Professor, Department of Geography<br>University of Central Arkansas, Conway, AR<br><a href="mailto:{EMAIL}" style="color:#fff">{EMAIL}</a></p>
{social('on-dark')}
</div>
<div class="links"><h4>Explore</h4>{explore}</div>
<div class="links"><h4>Elsewhere</h4>{elsewhere}</div>
</div>
<div class="wrap copy">© 2026 Yanan Wu · Department of Geography, University of Central Arkansas</div>
</footer>
<a class="to-top" href="#top" aria-label="Back to top"><i class="fa-solid fa-arrow-up" aria-hidden="true"></i></a>
{'<script src="assets/site.js" defer></script>' if script else ''}
</body>
</html>
'''


# ---------------------------------------------------------------- data helpers

def dated(entry):
    """'2019–2024 Ph.D. ...\\nThesis ...' -> ('2019–2024', 'Ph.D. ...', 'Thesis ...')."""
    first, _, rest = entry.partition('\n')
    m = re.match(r'(\S+(?: \([^)]*\))?)\s+(.*)', first)
    return m.group(1), m.group(2), rest


def pub_kind(p):
    if p['category'] == 'Preprints':
        return 'preprint'
    if p['category'].startswith('Conference'):
        return 'conference'
    return 'review' if p['subsection'] == 'Under review' else 'journal'


def grant_items(entries):
    """grants[label] alternates '<h4>year</h4>' and '<ul><li>..</li></ul>' (generate_cv format)."""
    year, out = '', []
    for chunk in entries:
        m = re.match(r'<h4>(.*?)</h4>', chunk)
        if m:
            year = m.group(1)
        else:
            out += [(year, li.strip()) for li in re.findall(r'<li>(.*?)</li>', chunk, re.S)]
    return out


def year_groups(by_year, render_item, cls=''):
    """Timeline: each year printed once, sticky, with its items beside it."""
    return ''.join(
        f'<div class="year-group {cls}" data-year="{e(y)}"><div><p>{e(y)}</p></div>'
        f'<div class="year-items">{"".join(render_item(x) for x in items)}</div></div>'
        for y, items in by_year)


# ---------------------------------------------------------------- home page

def home(d):
    pubs = d['publications']
    funded = grant_items(d['grants'].get('Funded', []))
    pending = grant_items(d['grants'].get('Pending', []))
    talks = sum(len(v) for v in d['presentations'].values())
    awards = sorted(d['awards'].items(), key=lambda kv: kv[0], reverse=True)
    n_awards = sum(len(v) for _, v in awards)
    stats = [(sum(pub_kind(p) == 'journal' for p in pubs), 'journal articles'),
             (len(funded), 'funded grants since 2025'), (talks, 'talks since 2019'),
             (175, 'buildings modeled in 3D')]
    cities = [
        ('Conway', 35.09, -92.44, 'Conway, AR · University of Central Arkansas'),
        ('Dallas', 32.99, -96.75, 'Dallas · PhD, UT Dallas'),
        ('Binghamton', 42.10, -75.91, 'Binghamton · MA, SUNY'),
        ('Worcester', 42.26, -71.80, 'Worcester · Clark University'),
        ('Xi’an', 34.34, 108.94, 'Xi’an · BS'),
        ('Denver', 39.74, -104.99, 'Denver · AAG 2023'),
        ('Honolulu', 21.31, -157.86, 'Honolulu · AAG 2024'),
        ('Cape Town', -33.92, 18.42, 'Cape Town · ICC 2023'),
        ('Florence', 43.77, 11.26, 'Florence · ICC 2021'),
        ('Syracuse', 43.05, -76.15, 'Syracuse · UCGIS 2022'),
        ('Redlands', 34.06, -117.18, 'Redlands · AutoCarto 2022'),
        ('Laredo', 27.53, -99.49, 'Laredo · SWAAG 2022'),
        ('Washington', 38.90, -77.04, 'Washington, DC · AAG 2019'),
        ('Cambridge', 42.37, -71.11, 'Cambridge, MA · Harvard CGA 2026'),
    ]
    globe_json = json.dumps([{'lat': la, 'lon': lo, 'label': lb} for _, la, lo, lb in cities], ensure_ascii=False)
    chips = ''.join(f'<button type="button" data-city="{i}"{" class=is-on" if i == 0 else ""}>{e(cities[i][0])}</button>'
                    for i in (0, 1, 2, 3, 4, 6, 7, 8, 13))
    words = ['historical cities', 'emergency response', 'transportation networks', 'campuses in 3D', 'spatial reasoning in AI']

    ld = {
        '@context': 'https://schema.org', '@type': 'Person', 'name': 'Yanan Wu', 'alternateName': '吴亚南',
        'jobTitle': 'Assistant Professor of Geography',
        'worksFor': {'@type': 'Organization', 'name': 'University of Central Arkansas', 'url': 'https://uca.edu'},
        'alumniOf': [{'@type': 'Organization', 'name': 'University of Texas at Dallas', 'url': 'https://epps.utdallas.edu'},
                     {'@type': 'Organization', 'name': 'Binghamton University (SUNY)', 'url': 'https://www.binghamton.edu'}],
        'email': EMAIL, 'url': SITE, 'image': f'{SITE}/Images/site/official.jpg',
        'sameAs': [u for _, u, _ in SOCIAL[:4]] + [UCA_PAGE],
        'knowsAbout': ['Geographic Information Systems', 'GeoAI', 'Spatial Analysis', 'Transportation Geography',
                       'Emergency Response Modeling', 'Historical Map Georeferencing', '3D Campus Mapping'],
    }
    out = head('Yanan Wu - Assistant Professor of Geography | University of Central Arkansas',
               'Yanan Wu (吴亚南) is an Assistant Professor of Geography at the University of Central Arkansas, '
               'working on GeoAI, spatial analysis, historical maps, transportation geography and emergency response modeling.',
               '', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')
    out += header('home')

    # Hero
    out += f'''<main id="top">
<section class="hero">
<img class="hero-bg" src="Images/site/earth.jpg" alt="" fetchpriority="high">
<div class="hero-shade"></div>
<div class="wrap hero-inner">
<div class="hero-text">
<p class="hero-kicker rise">Assistant Professor of Geography · University of Central Arkansas</p>
<h1 class="rise d1">Yanan Wu</h1>
<p class="hero-role rise d2">Geospatial scientist and GIS expert</p>
<p class="hero-typed rise d2">I use GIS and AI to understand <span data-typed="{e(json.dumps(words))}">{words[0]}</span><i class="caret" aria-hidden="true"></i></p>
<p class="hero-sub rise d3">Specializing in GeoAI, spatial analysis, transportation geography and emergency response modeling, from historical maps to measured 3D places.</p>
<div class="row rise d4" style="gap:12px"><a class="btn btn-light" href="#research">Explore my research</a><a class="btn btn-outline-light" href="3d-maps.html">Walk the 3D campus</a></div>
<div class="stats rise d5">{"".join(f'<div><b data-count="{n}">{n:,}</b><span>{l}</span></div>' for n, l in stats)}</div>
</div>
<div class="globe-box rise d3">
<canvas id="globe" role="img" aria-label="Globe with arcs from Conway, Arkansas to places Yanan Wu studied, worked and presented"></canvas>
<p class="globe-note">Drag to spin. Arcs link Conway to places I studied, worked and presented.</p>
<div class="cities">{chips}</div>
<script type="application/json" id="globe-data">{globe_json}</script>
</div>
</div>
</section>
'''

    # About
    edu = ''.join(f'<div class="dated"><b>{e(y)}</b><div><b>{e(t)}</b>{f"<br><span class=muted>{e(r)}</span>" if r else ""}</div></div>'
                  for y, t, r in map(dated, d['education']))
    apt = ''.join(f'<div class="dated"><b>{e(y)}</b><div>{e(t)}</div></div>' for y, t, _ in map(dated, d['appointments']))
    out += f'''<section id="about" class="band">
<div class="wrap about reveal">
<div class="about-intro">
<img class="portrait" src="Images/site/official.jpg" alt="Portrait of Yanan Wu" width="340" height="425" loading="lazy">
<h2 class="h2">Hi, I’m Yanan <span class="zh">吴亚南</span></h2>
<p class="lead">I am a geographer and GIScientist in the Department of Geography at the University of Central Arkansas. I build spatial methods and GeoAI tools that turn messy records, maps and sensor data into evidence about how places work, and I bring the same tools into GIS classrooms.</p>
<div class="row" style="gap:12px;align-items:center"><a class="btn btn-primary" href="cv.html">Curriculum vitae</a><a class="btn btn-ghost" href="{UCA_PAGE}" target="_blank" rel="noopener">UCA faculty page</a></div>
</div>
<div class="about-cv">
<div><h3 style="font-size:24px;margin-bottom:10px">Education</h3>{edu}</div>
<div><h3 style="font-size:24px;margin-bottom:10px">Appointments</h3>{apt}</div>
</div>
</div>
</section>
'''

    # Research: one panel visible at a time, crossfaded
    tabs = [('Historical maps and GeoAI', 'Georeferencing and reconstructing scanned maps'),
            ('Urban events and emergency response', 'Crashes, social events and 911 response in Dallas'),
            ('Spatial reasoning in AI', 'Teaching language models where things are')]
    panels = [
        (f'<a class="panel-media" href="{VIDEO}" target="_blank" rel="noopener" aria-label="Watch the IJGIS paper explained on YouTube">'
         '<img src="Images/site/cover.jpg" alt="Illustration: a photo of a vanished house held up over its empty lot, with a fire-insurance map" loading="lazy">'
         '<span class="play"><i></i><span><svg width="30" height="30" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="#4f2d7f"/></svg></span></span>'
         '<span class="video-label">Watch: the IJGIS paper explained</span></a>',
         'Historical maps as AI-ready data',
         'Scanned maps hold a century of urban change but cannot be queried. I develop spatially explicit AI that georeferences a sheet from a single point and reconstructs what it records, building by building.',
         ['IJGIS 2026: automated georeferencing with vision-language models', 'ArchiveLens: generative spatial knowledge from historical maps', 'NSF AIDatasets proposal: Sanborn maps as AI-ready data'],
         f'<a class="btn btn-primary" href="historical-maps.html">Read the case study</a><a class="btn btn-ghost" href="{VIDEO}" target="_blank" rel="noopener">Watch the video</a>'),
        ('<div class="panel-media"><img src="Images/site/traffic.jpg" alt="Map of traffic accident hot spots in Dallas" loading="lazy"></div>',
         'Where and when urban events recur',
         'From 250,000 Dallas traffic accidents to 911 vehicle GPS trajectories, I model the routines and local environments that shape crashes, social events and emergency response times.',
         ['LARO: location analytics of routine occurrences', 'Where matters: geographic influences on emergency response', 'Simulation-tested co-location pattern mining'],
         '<a class="btn btn-primary" href="#publications">See the papers</a>'),
        ('<div class="panel-media"><img src="Images/site/nlp.jpg" alt="Street names extracted from text for flood-affected streets" loading="lazy"></div>',
         'Spatial reasoning in language models',
         'Language models still struggle with where things are. I study how to give them spatial knowledge, from extracting flooded street names in text to programming spatial reasoning directly into model weights.',
         ['Writing weights or training them? Weight-space programming and LoRA (arXiv 2026)', 'Spatial entity recognition for flood-affected streets', 'Amazon Research Award proposal: agentic AI (pending)'],
         '<a class="btn btn-primary" href="#publications">See the papers</a>'),
    ]
    out += f'''<section id="research" class="band tint">
<div class="wrap">
<div class="reveal" style="margin-bottom:28px"><h2 class="h2">Research: reading places from maps, sensors and text</h2>
<p class="lead" style="margin-top:12px">Three connected directions. Pick one to see the question, the method and the key outputs.</p></div>
<div class="tabs reveal" role="tablist">{"".join(f'<button type="button" class="tab{" is-on" if i == 0 else ""}" role="tab" aria-selected="{str(i == 0).lower()}"><b>{t}</b><span>{s}</span></button>' for i, (t, s) in enumerate(tabs))}</div>
<div class="panels reveal">{"".join(
        f'<article class="panel{" is-on" if i == 0 else ""}" role="tabpanel" aria-hidden="{str(i != 0).lower()}">{media}'
        f'<div class="panel-body"><h3>{h}</h3><p class="lead">{body}</p><div class="facts">{"".join(f"<p>{e(f)}</p>" for f in facts)}</div>'
        f'<div class="row" style="gap:10px">{btns}</div></div></article>'
        for i, (media, h, body, facts, btns) in enumerate(panels))}</div>
</div>
</section>
'''

    # 3D maps teaser band
    slides = [('plaza', 'Harding Centennial Plaza, walkable in the browser'),
              ('hero', 'Whole campus over the 2023 Arkansas orthophoto'),
              ('thompson', 'Thompson Hall: photographed façade on LiDAR roof geometry'),
              ('atlas', 'Illustrated campus basemap with 175 building records'),
              ('aerial', 'Buildings in 3D over aerial imagery')]
    out += f'''<section id="maps3d" class="band dark">
<div class="wrap row" style="align-items:center">
<div class="reveal" style="flex:1 1 400px;display:flex;flex-direction:column;gap:18px">
<p class="pill" style="align-self:flex-start;background:rgba(255,255,255,.12);color:#fff">3D Maps</p>
<h2 class="h2">The UCA Campus Atlas: every building measured</h2>
<p class="lead">A searchable, walkable 3D model of the main campus built from public LiDAR, aerial imagery and dated photographs, used in my GIS courses.</p>
<div class="figs"><div><b>175</b><span>buildings with stable IDs</span></div><div><b>161</b><span>with a LiDAR roof height</span></div><div><b>1,878</b><span>tree crowns derived</span></div><div><b>2 m</b><span>ground elevation grid</span></div></div>
<div class="row" style="gap:12px"><a class="btn btn-light" href="3d-maps.html">How it was built</a><a class="btn btn-outline-light" href="{ATLAS}" target="_blank" rel="noopener">Launch the live atlas</a></div>
</div>
<div class="reveal" style="flex:1.3 1 480px">
<div class="gallery">{"".join(f'<img src="Images/site/{f}.jpg" alt="{e(c)}"{" class=is-on" if i == 0 else ""} loading="lazy">' for i, (f, c) in enumerate(slides))}
<button type="button" class="g-btn g-prev" aria-label="Previous image"><i class="fa-solid fa-chevron-left"></i></button><button type="button" class="g-btn g-next" aria-label="Next image"><i class="fa-solid fa-chevron-right"></i></button></div>
<div class="g-foot"><p class="g-cap swap" aria-live="polite">{e(slides[0][1])}</p><div class="dots">{"".join(f'<button type="button" aria-label="Show image {i + 1}"{" class=is-on" if i == 0 else ""}><span></span></button>' for i in range(len(slides)))}</div></div>
</div>
</div>
</section>
'''

    # Publications timeline
    kinds = [('all', 'All'), ('journal', 'Journal articles'), ('review', 'Under review'), ('preprint', 'Preprints'), ('conference', 'Conference')]
    by_year = {}
    for p in pubs:
        by_year.setdefault(p['year'], []).append(p)
    order = sorted(by_year.items(), key=lambda kv: kv[0], reverse=True)
    pub_html = year_groups(order, lambda p: (
        f'<div class="pub k-{pub_kind(p)}" data-k="{pub_kind(p)}" data-year="{e(p["year"])}">'
        f'<p class="cite">{p["content"]}</p></div>'))
    out += f'''<section id="publications" class="band">
<div class="wrap">
<div class="head-row reveal"><div><h2 class="h2">Publications</h2><p class="lead" id="pub-summary" style="margin-top:10px" aria-live="polite">{len(pubs)} publications.</p></div>
<label class="search"><span class="small muted">Search titles, authors and venues</span><input id="pub-search" type="search" placeholder="e.g. emergency, 2024, IJGIS"></label></div>
<div class="row reveal" style="gap:8px;margin-bottom:32px">{"".join(f'<button type="button" class="chip{" is-on" if k == "all" else ""}" data-kind="{k}">{l} <span class="n">{len(pubs) if k == "all" else sum(pub_kind(p) == k for p in pubs)}</span></button>' for k, l in kinds)}</div>
<div id="pub-list" class="swap reveal">{pub_html}</div>
<div id="pub-empty" class="empty" hidden><p>No publications match that search.</p><button type="button" class="chip" id="pub-clear">Clear search</button></div>
<p class="small muted" style="margin-top:12px">Full list with citations: <a href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar</a> · <a href="cv.html">CV</a></p>
</div>
</section>
'''

    # Grants
    def cards(items):
        return '<div class="grid">' + ''.join(f'<div class="card"><p class="yr">{e(y)}</p><p>{t}</p></div>' for y, t in items) + '</div>'
    out += f'''<section id="grants" class="band tint">
<div class="wrap">
<div class="head-row reveal"><div><h2 class="h2">Grants</h2><p class="lead" style="margin-top:10px">Federal, state, industry and university support for GeoAI, transportation and campus GIS work.</p></div>
<div class="seg" data-switch="grant-box"><button type="button" class="is-on" data-show="funded">Funded · {len(funded)}</button><button type="button" data-show="pending">Pending · {len(pending)}</button></div></div>
<div id="grant-box" class="swap reveal"><div data-pane="funded">{cards(funded)}</div><div data-pane="pending" hidden>{cards(pending)}</div></div>
</div>
</section>
'''

    # Awards
    out += f'''<section id="awards" class="band">
<div class="wrap">
<div class="reveal" style="margin-bottom:24px"><h2 class="h2">Awards and honors</h2><p class="lead" style="margin-top:10px">{n_awards} awards, scholarships and travel grants, {awards[-1][0]}–{awards[0][0]}</p></div>
<div class="years reveal" data-switch="award-box">{"".join(f'<button type="button"{" class=is-on" if i == 0 else ""} data-show="{e(y)}">{e(y)} <small>· {len(v)}</small></button>' for i, (y, v) in enumerate(awards))}</div>
<div id="award-box" class="swap reveal">{"".join(
        f'<div class="grid" data-pane="{e(y)}"{"" if i == 0 else " hidden"}>' + ''.join(
            f'<div class="award card"><i class="fa-solid fa-award" aria-hidden="true"></i><p>{e(a)}</p></div>' for a in v) + '</div>'
        for i, (y, v) in enumerate(awards))}</div>
</div>
</section>
'''

    # Students
    out += f'''<section id="students" class="band tint">
<div class="wrap row reveal" style="align-items:center">
<div style="flex:1 1 520px;display:flex;flex-direction:column;gap:16px">
<h2 class="h2">Students and collaborators</h2>
<p class="lead">UCA students interested in GeoAI, GIS programming, 3D mapping or historical maps can join a project for credit or research experience. I also welcome partners with spatial data problems in agencies and other universities.</p>
<div class="row" style="gap:8px">{"".join(f'<span class="pill">{t}</span>' for t in ["Python and GIS programming", "Historical map digitization", "3D campus mapping", "Transportation data"])}</div>
</div>
<div class="row" style="flex:0 1 auto;gap:12px"><a class="btn btn-primary" href="mailto:{EMAIL}">Get in touch</a><a class="btn btn-ghost" href="teaching.html">Courses, talks and service</a></div>
</div>
</section>
</main>
'''
    return out + footer()


# ---------------------------------------------------------------- 3D maps page

def maps3d():
    out = head('UCA Campus Atlas: a measured 3D model | Yanan Wu',
               'A measured, walkable 3D model of the University of Central Arkansas campus built from public LiDAR, aerial imagery and dated photographs, used in GIS teaching.',
               '3d-maps.html')
    out += header('3d-maps.html')
    stages = [('Sources', 'LiDAR point cloud, ADOP orthophoto, OpenStreetMap, dated photographs'),
              ('Footprints and IDs', 'Stable building IDs, UCA name crosswalk, use classes'),
              ('Heights and QA', 'Roof estimator on classified returns, quality flag per building'),
              ('Roofs and imagery', 'Flat, stepped and pitched roof meshes registered to aerial photos'),
              ('Release', 'Atlas, Cesium globe, first-person walk, Blender scenes, GeoJSON')]
    bars = [('Upper wing', 12.6), ('Main wing', 8.4), ('Projections', 4.4)]
    walk = [('Search and read a record', 'Search Geography, open Burdick Hall: its source, geometry and the 11.4 m roof estimate with its quality flag.'),
            ('Query by attribute', 'Filter academic buildings to 15 m and over: seven of 21 meet the threshold. Color by footprint rank from a joined table.'),
            ('Export and analyse', 'Export GIS downloads footprints with IDs, uses, heights and flags as GeoJSON for joins in ArcGIS or Python.')]
    out += f'''<main id="top">
<section class="hero">
<img class="hero-bg" src="Images/site/hero.jpg" alt="" style="object-position:50% 50%">
<div class="hero-shade" style="background:linear-gradient(90deg,rgba(5,8,22,.94) 0%,rgba(5,8,22,.82) 55%,rgba(5,8,22,.55) 100%)"></div>
<div class="wrap hero-inner" style="min-height:560px">
<div class="hero-text">
<p class="hero-kicker rise">3D Maps · 2025–2026</p>
<h1 class="rise d1" style="font-size:clamp(40px,5.6vw,68px);line-height:1.02">UCA Campus Atlas: a measured, walkable 3D model of the University of Central Arkansas</h1>
<p class="hero-sub rise d2">Built for GIS teaching and faculty demonstrations. Every building record links to its sources and a height quality flag.</p>
<div class="row rise d3" style="gap:12px"><a class="btn btn-light" href="{ATLAS}" target="_blank" rel="noopener">Open the atlas</a><a class="btn btn-outline-light" href="index.html#research">Back to research</a></div>
<div class="stats rise d4"><div><b data-count="175">175</b><span>buildings and structures, 22 in Bear Village</span></div><div><b data-count="161">161</b><span>with a LiDAR height (117 medium, 44 low quality)</span></div><div><b data-count="173">173</b><span>roofs textured from 2023 ADOP imagery</span></div><div><b>236 m</b><span>field-walk route with elevation profile</span></div></div>
</div>
</div>
</section>
<section class="band">
<div class="wrap">
<h2 class="h2 reveal" style="margin-bottom:24px">From public sources to a web scene in five stages</h2>
<div class="pipeline reveal">{"".join(f"<div><b>{i + 1}. {t}</b><span class=small>{s}</span></div>" for i, (t, s) in enumerate(stages))}</div>
<div class="step reveal" style="margin-top:40px">
<div class="txt"><h3>One number per roof hides real structure, so the model says when it does</h3>
<p class="lead">Torreyson Library’s LiDAR profile shows two roof bands. The atlas reports 8.6 m for the representative roof and notes the smaller upper surface near 13 m. The photographed roof study resolves three tiers.</p></div>
<figure><p class="small muted">Torreyson Library roof tiers, metres above local ground</p>
{"".join(f'<div class="bar"><span>{n}</span><i style="width:{v / 13 * 100:.0f}%"></i><span>{v}</span></div>' for n, v in bars)}
<figcaption>Atlas representative value: 8.6 m, flagged for multiple roof levels.</figcaption></figure>
</div>
<div class="step flip reveal">
<div class="txt"><h3>Photographs on measured geometry</h3><p class="lead">Façades come from dated photographs, draped on LiDAR roof geometry. Dimensions not visible in photos are estimates.</p></div>
<figure><button type="button" data-lightbox="Images/site/thompson.jpg" data-alt="Thompson Hall model"><img src="Images/site/thompson.jpg" alt="Thompson Hall: photographed façade on LiDAR roof geometry" loading="lazy"></button><figcaption>Thompson Hall: photographed façade on LiDAR roof geometry.</figcaption></figure>
</div>
<div class="step reveal">
<div class="txt"><h3>Walk the plaza, or see the whole campus</h3><p class="lead">The same records drive a first-person walk, an illustrated basemap and a whole-campus scene over the 2023 Arkansas orthophoto.</p></div>
<figure><div class="grid" style="grid-template-columns:repeat(2,minmax(0,1fr));gap:10px">{"".join(f'<button type="button" data-lightbox="Images/site/{f}.jpg" data-alt="{a}" style="padding:4px"><img src="Images/site/{f}.jpg" alt="{a}" loading="lazy"></button>' for f, a in [("plaza", "Harding Centennial Plaza"), ("atlas", "Illustrated campus basemap"), ("aerial", "Buildings over aerial imagery"), ("hero", "Whole campus scene")])}</div></figure>
</div>
</div>
</section>
<section class="band tint">
<div class="wrap">
<h2 class="h2 reveal" style="margin-bottom:24px">A three-minute classroom walkthrough</h2>
<div class="grid reveal">{"".join(f'<div class="card"><p class="pill" style="display:inline-block;margin-bottom:10px">Step {i + 1}</p><h3 style="font-size:22px;margin-bottom:8px">{t}</h3><p class="muted">{s}</p></div>' for i, (t, s) in enumerate(walk))}</div>
<p class="small muted reveal" style="margin-top:28px">Sources: 2023 Arkansas ADOP orthophoto, public LiDAR survey (Dec 2023 to Jan 2024), OpenStreetMap contributors, and Wikimedia Commons photographs credited per building. AI-generated views are labelled as appearance hypotheses.</p>
</div>
</section>
</main>
{LIGHTBOX}
'''
    return out + footer()


# ---------------------------------------------------------------- historical maps case page

def historical():
    out = head('Automated georeferencing of historical maps (IJGIS 2026) | Yanan Wu',
               'Case study: spatially explicit AI georeferences 328 Chicago Sanborn fire-insurance sheets from as little as one readable intersection. International Journal of Geographical Information Science, 2026.',
               'historical-maps.html')
    out += header('historical-maps.html')
    steps = [
        ('Find the streets first', 'A trained model separates street lines from building outlines and water-pipe symbols, joins the broken pieces, thins them and takes the crossings as candidate intersections.', 'fig5', 'Street-line extraction and intersections on Sanborn sheets (Wu et al. 2026, Fig. 5)'),
        ('Read the intersection, then find it on today’s map', 'A vision-language model reads the two street names at each crossing, here Fullerton Av. and N. Tripp Av. The pair is geocoded in OpenStreetMap, turning one pixel on the old sheet into a ground control point.', 'fig7', 'The model reads each intersection and returns both street names (Fig. 7)'),
        ('Let sheets from the same atlas help each other', 'One point fixes position but not rotation or scale. The projection-similarity prior borrows orientation and scale from a well-placed sheet of the same volume, then adjusts with the target’s own intersections.', 'fig15', 'With and without the projection-similarity prior (Fig. 15)'),
        ('Check against manual georeferencing', 'Each result is sampled across the sheet and compared with an independent manual reference. A sheet passes when its RMSE is under 100 m, enough to catch a sheet placed on the wrong block.', 'fig12', 'Automatic versus manual georeferencing on two sheets (Fig. 12)'),
        ('Where it still fails: streets that changed names', 'The model can read an old name correctly and still find nothing: Crawford Avenue is now Pulaski Road. Four such sheets are reported separately from the pass rates.', 'fig11', 'Street renaming breaks geocoding: Crawford Av is now Pulaski Rd (Fig. 11)'),
    ]
    out += f'''<main id="top">
<section class="case-hero">
<div class="wrap row">
<div style="flex:1 1 460px;display:flex;flex-direction:column;gap:16px">
<p class="rise" style="color:#c9d9cf">Case study · International Journal of Geographical Information Science, 2026</p>
<h1 class="rise d1" style="font-size:clamp(38px,5vw,62px);line-height:1.04">‘Give me a point and I will place the map’</h1>
<p class="rise d2" style="font-size:18px;color:#dfe9e3">Automated georeferencing of historical maps using spatially explicit AI. Tested on 328 Chicago Sanborn fire-insurance sheets, the method places a scanned map on today’s ground from as little as one readable intersection.</p>
<p class="rise d2 small" style="color:#c9d9cf">Wu, Y., Yang, Y., Deng, C., &amp; Maxwell, A. (2026). IJGIS, 1–35. <a href="https://doi.org/10.1080/13658816.2026.2717326" style="color:#fff">doi:10.1080/13658816.2026.2717326</a></p>
<div class="row rise d3" style="gap:12px"><a class="btn btn-light" href="#video">Watch the video</a><a class="btn btn-outline-light" href="index.html#publications">All publications</a></div>
</div>
<div class="rise d2" style="flex:1 1 460px"><img src="Images/site/cover.jpg" alt="Illustration: a photo of a vanished house held up over its empty lot, with a fire-insurance map" style="border-radius:12px"><p class="small" style="color:#c9d9cf;margin-top:8px">Cover art is an illustration, not an archival photograph.</p></div>
</div>
<div class="case-stats"><div class="wrap grid">
<div><b data-count="328">328</b><span>Chicago Sanborn sheets tested</span></div>
<div><b>84.3%</b><span>sheets placed within 100 m RMSE, GPT-5 mini</span></div>
<div><b>80.6%</b><span>with a locally run Qwen model</span></div>
<div><b>1</b><span>readable intersection can anchor a sheet</span></div>
</div></div>
</section>
<section class="band">
<div class="wrap">
<div class="reveal" style="max-width:820px;display:flex;flex-direction:column;gap:14px;margin-bottom:24px">
<h2 class="h2">Old maps record how every street changed, but only once they share today’s coordinates</h2>
<p class="lead">To follow a block over decades, each year’s sheet must first be georeferenced: find intersections, read their names, look up where they are now, and fit the sheet. Done by hand, that takes minutes per page across thousands of pages. The study asks two questions: can a machine recognise the same intersection automatically, and can a whole sheet be fitted when only a few intersections are readable?</p>
</div>
{"".join(f"""<div class="step{' flip' if i % 2 else ''} reveal">
<div class="txt"><p class="pill" style="align-self:flex-start">Step {i + 1}</p><h3>{t}</h3><p class="lead">{s}</p></div>
<figure><button type="button" data-lightbox="Images/site/{f}.jpg" data-alt="{e(c)}"><img src="Images/site/{f}.jpg" alt="{e(c)}" loading="lazy"></button><figcaption>{c}</figcaption></figure>
</div>""" for i, (t, s, f, c) in enumerate(steps))}
</div>
</section>
<section id="video" class="band dark">
<div class="wrap row" style="align-items:center">
<div class="reveal" style="flex:1 1 360px;display:flex;flex-direction:column;gap:14px">
<h2 class="h2">Once a whole atlas shares one coordinate system, the city can be compared year by year</h2>
<p class="lead">The next steps read what the placed sheets record. ArchiveLens reconstructs buildings and land use from historical maps, and a pending NSF AIDatasets proposal would turn Sanborn atlases into AI-ready data for historical urban science.</p>
<div class="row" style="gap:12px"><a class="btn btn-light" href="index.html#research">More research</a><a class="btn btn-outline-light" href="{VIDEO}" target="_blank" rel="noopener">Watch on YouTube</a></div>
</div>
<div class="reveal" style="flex:1.4 1 520px;aspect-ratio:16/9;border-radius:12px;overflow:hidden;background:#000">
<iframe src="https://www.youtube-nocookie.com/embed/qDBbBWzxtkI" title="The IJGIS paper explained" style="width:100%;height:100%;border:0" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>
</div>
</section>
<p class="wrap small muted" style="padding-top:20px;padding-bottom:20px">Figures from Wu et al. (2026), International Journal of Geographical Information Science. Video and cover illustration: BrainBites paper reading.</p>
</main>
{LIGHTBOX}
'''
    return out + footer()


# ---------------------------------------------------------------- teaching and outreach page

def teaching(d):
    out = head('Teaching, presentations and outreach | Yanan Wu',
               'Courses in cartography, GIS programming and field methods; presentations since 2019; web maps, tutorials and professional service by Yanan Wu.',
               'teaching.html')
    out += header('teaching.html')
    sites = {'GEOG 386': 'geog386', 'SSJ 30262': 'ssj-30262', 'SSJ 376': 'ssj-376', 'GEOG 247': 'geog-247'}
    talks = sum(len(v) for v in d['presentations'].values())

    def course(c):
        code = ' '.join(c.split()[:2]).rstrip(':')
        name = c[len(code):].lstrip(': ')
        link = f' <a href="{SITE}/{sites[code]}/" target="_blank" rel="noopener" class="small">Course site <i class="fa-solid fa-arrow-up-right-from-square" aria-hidden="true"></i></a>' if code in sites else ''
        if not re.match(r'[A-Z]{2,5} \d', code):  # e.g. "GIS Field Techniques" has no course code
            code, name = '', c
        return f'<div class="dated"><b>{e(code)}</b><div>{e(name)}{link}</div></div>'

    # Course groups without a role in the CV data get one from the appointments list.
    roles = {'University of Central Arkansas': 'Assistant Professor, 2025–present',
             'Clark University': 'Visiting Assistant Professor, 2024–2025'}
    courses = ''.join(
        f'<div class="card"><h3 style="font-size:22px">{e(g["institution"])}</h3><p class="small muted" style="margin:4px 0 10px">{e(g["role"] or roles.get(g["institution"], ""))}</p>{"".join(course(c) for c in g["courses"])}</div>'
        for g in d['teaching_courses'])
    quotes = [('Great professor. Always willing to answer questions and re-explain problems. Pre-made notes are extremely helpful especially as the topics began to build off of each other.', 'Student'),
              ('What I really appreciated was your dedication and level of care for all of your students. You were always willing to answer any questions and engage with us.', 'Student'),
              ('Functions like a co-teacher; well organized; extremely supportive of course educational goals; she was a pleasure to work with.', 'Supervising instructor')]
    evals = [('materials/UCA_Teachign_Evaluation.pdf', 'UCA evaluation, April 2026'),
             ('materials/Yanan Wu Observation 10-24.pdf', 'Clark evaluation, October 2024'),
             ('materials/TeachingReview.pdf', 'UTD peer observation, 2021')]
    # Photos pinned to globe cities; captions from the 2025 site. Index 0 (Conway) is the arc origin
    # and has no chip. Not placed: AAG 2020, held online (Images/presentation/aag2022.png).
    places = [
        ('Conway', 35.09, -92.44, 'Conway, AR', []),
        ('Honolulu', 21.31, -157.86, 'Honolulu · AAG 2024', [('talk_hawaii', 'AAG 2024, Honolulu')]),
        ('Cape Town', -33.92, 18.42, 'Cape Town · ICC 2023', [('talk_icc_africa', 'ICC 2023, Cape Town')]),
        ('Denver', 39.74, -104.99, 'Denver · AAG 2023, GEOINT 2022',
         [('talk_aag_denver', 'AAG 2023, Denver'), ('talk_usgif', 'USGIF at GEOINT 2022, Denver')]),
        ('Redlands', 34.06, -117.18, 'Redlands · AutoCarto 2022', [('talk_autocarto', 'AutoCarto 2022, Redlands')]),
        ('Syracuse', 43.05, -76.15, 'Syracuse · UCGIS 2022', [('talk_ucgis', 'UCGIS 2022, Syracuse')]),
        ('Laredo', 27.53, -99.49, 'Laredo · SWAAG 2022', [('talk_swaag', 'SWAAG 2022, Laredo')]),
        ('Florence', 43.77, 11.26, 'Florence · ICC 2021', [('talk_icc2021', 'ICC 2021, Florence')]),
        ('Washington', 38.90, -77.04, 'Washington, DC · AAG 2019', [('talk_aag2019', 'AAG 2019, Washington, DC')]),
        ('Dallas', 32.99, -96.75, 'Dallas · UT Dallas',
         [('talk_graduate', 'Becoming Dr. Wu, UT Dallas 2024'), ('talk_3mt', 'Three Minute Thesis, UT Dallas')]),
    ]
    globe_json = json.dumps([{'lat': la, 'lon': lo, 'label': lb} for _, la, lo, lb, _ in places], ensure_ascii=False)
    chips = ''.join(f'<button type="button" data-city="{i}"{" class=is-on" if i == 1 else ""}>{e(c[0])}</button>'
                    for i, c in enumerate(places) if i)
    city_photos = ''.join(
        f'<div class="city-photos{" is-on" if i == 1 else ""}" data-for="{i}">' + ''.join(
            f'<button type="button" data-lightbox="Images/site/{f}.jpg" data-alt="{e(c)}"><img src="Images/site/{f}.jpg" alt="Yanan Wu at {e(c)}" loading="lazy"><span>{e(c)}</span></button>'
            for f, c in pl[4]) + '</div>'
        for i, pl in enumerate(places) if i)
    projects = [('Ipyleaflet &amp; ipywidgets: interactive map in Python', 'https://ywu120766.medium.com/ipyleaflet-ipywidgets-interactive-map-in-jupyter-notebook-a6ba76586cb5', None, 'ipyleaflet'),
                ('ArcGIS Dashboard &amp; ArcGIS API for Python', 'https://www.arcgis.com/apps/dashboards/009d082a54e74019a1568b634869d773', 'https://ywu120766.medium.com/publish-a-web-map-on-arcgis-online-using-arcgis-api-for-python-a7b3dc639ed7', 'dashboard'),
                ('Leaflet in R: ban type of street in Worcester', f'{SITE}/leafletRMap/', 'https://github.com/gisynw/leafletRMap', 'leafletr'),
                ('Leaflet in R: designated shellfish growing areas in Boston', f'{SITE}/DSGA/', 'https://github.com/gisynw/DSGA', 'dsga'),
                ('Shiny in R: housing mortgages across the U.S.', f'{SITE}/shinylive/', 'https://github.com/gisynw/shinylive', 'shiny'),
                ('ArcGIS JavaScript API: mapping solar panels in Providence', f'{SITE}/SolarPanel_Providence/', 'https://github.com/gisynw/SolarPanel_Providence', 'solar'),
                ('How to divide linestring (sf) into equal segments with R', 'https://ywu120766.medium.com/how-to-divide-linestring-sf-into-equal-segments-with-r-935a9ebaec7a', None, 'linestring')]
    def project_card(title, url, extra, thumb):
        more = ''
        if extra:
            kind = 'Code' if 'github.com' in extra else 'Blog'
            more = f' · <a href="{e(extra)}" target="_blank" rel="noopener">{kind}</a>'
        return (f'<div class="card"><a href="{e(url)}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">'
                f'<img src="Images/site/proj_{thumb}.jpg" alt="" width="800" height="500" loading="lazy" '
                f'style="display:block;width:100%;height:auto;aspect-ratio:8/5;object-fit:cover;border-radius:8px;margin-bottom:14px;border:1px solid var(--line)"></a><h3 style="font-size:20px;margin-bottom:10px"><a href="{e(url)}" target="_blank" rel="noopener" '
                f'style="color:inherit">{title}</a></h3><p class="small"><a href="{e(url)}" target="_blank" rel="noopener">Open</a>{more}</p></div>')

    pres = sorted(d['presentations'].items(), key=lambda kv: kv[0], reverse=True)
    service = ''.join(f'<div class="card"><h3 style="font-size:20px;margin-bottom:8px">{e(h)}</h3>{"".join(f'<p class="small" style="padding:3px 0">{x}</p>' for x in items)}</div>'
                      for h, items in d['service'].items())

    out += f'''<main id="top">
<section class="band dark">
<div class="wrap">
<div style="max-width:860px;display:flex;flex-direction:column;gap:16px">
<p class="hero-kicker rise">Teaching &amp; Outreach</p>
<h1 class="rise d1" style="font-size:clamp(38px,5vw,62px);line-height:1.04">Teaching GIS by doing it, and sharing the work beyond the classroom</h1>
<p class="lead rise d2">Courses in cartography, GIS programming and field methods at UCA, after teaching at Clark University and UT Dallas. {talks} talks since 2019.</p>
</div>
<div class="places rise d3">
<div class="globe-box">
<canvas id="globe" role="img" aria-label="Globe with arcs from Conway, Arkansas to cities where Yanan Wu presented"></canvas>
<p class="globe-note">Drag to spin. Pick a city to see photos; click a photo to enlarge it.</p>
<div class="cities">{chips}</div>
<script type="application/json" id="globe-data">{globe_json}</script>
</div>
<div class="city-photo-box" aria-live="polite">{city_photos}</div>
</div>
</div>
</section>
<section id="courses" class="band">
<div class="wrap">
<h2 class="h2 reveal" style="margin-bottom:24px">Courses</h2>
<div class="course-grid reveal">{courses}</div>
</div>
</section>
<section id="evaluations" class="band tint">
<div class="wrap">
<div class="head-row reveal"><h2 class="h2">What students and supervisors say</h2><div class="row" style="gap:8px">{"".join(f'<a class="pill" href="{e(h)}" target="_blank" rel="noopener" style="text-decoration:none">{t} <i class="fa-solid fa-file-pdf" aria-hidden="true"></i></a>' for h, t in evals)}</div></div>
<div class="grid reveal">{"".join(f'<div class="quote"><p>“{q}”</p><p class="small muted">{w}</p></div>' for q, w in quotes)}</div>
</div>
</section>
<section id="presentations" class="band">
<div class="wrap">
<h2 class="h2 reveal" style="margin-bottom:28px">Presentations</h2>
<div class="reveal">{year_groups(pres, lambda t: f'<div class="pub"><p class="cite">{t}</p></div>')}</div>
</div>
</section>
<section id="projects" class="band tint">
<div class="wrap">
<h2 class="h2 reveal" style="margin-bottom:10px">Web maps and tutorials</h2>
<p class="lead reveal" style="margin-bottom:24px">Interactive maps and how-to posts written for students and the GIS community.</p>
<div class="grid reveal">{"".join(project_card(*x) for x in projects)}</div>
</div>
</section>
<section id="service" class="band">
<div class="wrap">
<h2 class="h2 reveal" style="margin-bottom:24px">Service and outreach</h2>
<div class="grid reveal" style="align-items:start">{service}</div>
<div class="row reveal" style="gap:12px;margin-top:32px"><a class="btn btn-primary" href="index.html">Back to home</a><a class="btn btn-ghost" href="mailto:{EMAIL}"><i class="fa-solid fa-envelope" aria-hidden="true"></i> Get in touch</a></div>
</div>
</section>
</main>
{LIGHTBOX}
'''
    return out + footer()


def main():
    data = load_info()
    pages = {'index.html': home(data), '3d-maps.html': maps3d(),
             'historical-maps.html': historical(), 'teaching.html': teaching(data)}
    for name, html in pages.items():
        (ROOT / name).write_text(html, encoding='utf-8')
    print('Built ' + ', '.join(pages))


if __name__ == '__main__':
    main()

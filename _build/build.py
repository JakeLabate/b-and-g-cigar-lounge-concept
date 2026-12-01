#!/usr/bin/env python3
"""Build the B&G's Cigar Lounge concept site (static HTML) into the repo root.

Run from anywhere:  python3 _build/build.py
Shared CSS and JS live in /assets. Photos and textures are prepared by _build/assets.py.
"""
import html, json, os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://b-and-g.jakelabate.com"
TODAY = date.today().isoformat()
V = "4"   # bump to refresh cached CSS and JS

NAME = "B&amp;G's Cigar Lounge"
PHONE = "(937) 388-8433"
TEL = "tel:+19373888433"
EMAIL = "Management@bgscigars.com"
ADDRESS_1 = "319 W Central Ave"
ADDRESS_2 = "West Carrollton, OH 45449"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&amp;destination=B%26G%27s+Cigar+Lounge%2C+319+W+Central+Ave%2C+West+Carrollton%2C+OH+45449"
GOOGLE = "https://www.google.com/maps/search/?api=1&amp;query=B%26G%27s+Cigar+Lounge+319+W+Central+Ave+West+Carrollton+OH"
MAP_EMBED = "https://www.google.com/maps?q=B%26G%27s%20Cigar%20Lounge%2C%20319%20W%20Central%20Ave%2C%20West%20Carrollton%2C%20OH%2045449&amp;output=embed"
YELP = "https://www.yelp.com/biz/b-and-gs-cigar-lounge-west-carrollton-city-2"
OFFICIAL = "https://bgscigars.com/"
SOCIAL = [
    ("Facebook", "https://www.facebook.com/289204588431156"),
    ("Instagram", "https://www.instagram.com/bgscigars"),
    ("YouTube", "https://www.youtube.com/@bgscigarlounge3177"),
    ("X", "https://www.x.com/bgscigars"),
    ("Bluesky", "https://bsky.app/profile/bgscigarlounge.bsky.social"),
]
SRC_DDN = "https://www.daytondailynews.com/places/retired-airmen-get-smoky-with-new-cigar-lounge-featuring-dayton-largest-walk-humidor/ImQHLzEF9Hhk8o4VetdSwM/"
SRC_937 = "https://dayton937.com/the-featured-articles/grand-opening-of-bgs-cigar-lounge.html"
SRC_ENV = "https://www.envisage-arch.com/projects-7-18"
SRC_DREW = "https://drewestate.com/in-store-events/b-gs-cigar-lounge/"
SRC_RP = "https://www.rockypatel.com/events/2026-10-09/"
VIDEO_ID = "gwVid_KVzSs"
FILM_WATCH = "https://vimeo.com/1073573504/6e662563e1"
FILM_EMBED = "https://player.vimeo.com/video/1073573504?h=6e662563e1"
VIDEOS = [   # YouTube id, label, date shown, upload time, thumbnail
    (VIDEO_ID, "Upcoming events", "Feb 27, 2026", "2026-02-27T15:12:06+00:00", "video-upcoming-events-feb-2026"),
    ("Z8LqC0U7NFc", "United Cigars event day", "Feb 6, 2026", "2026-02-06T15:59:00+00:00", "video-united-cigars-event"),
    ("yvUB0mmSp2A", "Upcoming events", "Jan 8, 2026", "2026-01-08T14:30:06+00:00", "video-upcoming-events-jan-2026"),
    ("UI9yPIr-KHY", "Twelve days of Christmas: the final drawing", "Dec 24, 2025", "2025-12-24T16:11:39+00:00", "video-christmas-final-drawing"),
]

MAKERS = ["Altadis", "Ashton", "Crowned Heads", "Curivari", "Drew Estate", "E.P. Carrillo", "Espinosa",
          "General Cigar", "H. Upmann", "Illusione", "Indian Head", "Kristoff", "My Father", "Nat Sherman",
          "Oliva", "Perdomo", "Pier 28", "Plasencia", "Tatuaje", "Tre J", "Ventura"]

NAV = [("/humidor/", "Humidor"), ("/lounge/", "Lounge"), ("/events/", "Events"), ("/story/", "Story"), ("/visit/", "Visit")]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

PHOTO = {   # name: (alt, width, height)
    "humidor-panorama": ("Panorama of the walk-in humidor at B&amp;G's: cedar shelves of open cigar boxes on every wall and an island of shelves in the middle.", 2400, 812),
    "humidor-shelves": ("Humidor shelves at B&amp;G's stacked floor to ceiling with open boxes of cigars.", 1600, 1200),
    "casa-de-coronas": ("Guests in leather chairs under string lights in the Casa de Coronas lounge, with TVs on amber walls.", 1800, 1008),
    "lounge-entry": ("Looking into the lounge: tables with wooden chairs, club chairs, retail shelves, and the glass humidor door at the back.", 1800, 1012),
    "lounge-leather-corner": ("A leather sofa and club chairs around a stone-top coffee table beside a large window.", 1800, 1012),
    "lounge-green-room": ("A room with green walls, a long light-wood table with red-cushioned chairs, and a wall-mounted TV.", 1800, 1012),
    "lounge-coffee-lockers": ("A table with red chairs beside a wall of wooden cigar lockers and a coffee station, under a TV that reads Upcoming Events.", 1800, 1012),
    "lounge-counter": ("The wood-fronted sales counter against navy walls, with drink coolers and club chairs nearby.", 1800, 1012),
    "lounge-floor": ("The open lounge floor with club chairs, a coffee table, retail shelving, and the entrance door.", 1800, 1012),
    "film-poster": ("Two bearded men in B&amp;G's Cigar Lounge polo shirts standing in the humidor. A caption on screen reads Bryan and Gonzo.", 1600, 900),
    "events-video-poster": ("Two men in B&amp;G's Cigar Lounge sweatshirts sitting in leather chairs with coffee mugs and cigars.", 1280, 720),
}


def pic(name, sizes="(min-width: 861px) 50vw, 100vw", lazy=True, cls=""):
    alt, w, h = PHOTO[name]
    sw = round(900 * h / w)
    attrs = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/img/{name}-900.webp" srcset="/img/{name}-900.webp 900w, /img/{name}.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{attrs}>')


def film(lazy=True):
    """The lounge's own one-minute film (Vimeo), as a click-to-play player."""
    return f"""<div class="video video--top">
{pic("film-poster", lazy=lazy)}
<button type="button" data-src="{FILM_EMBED}&amp;autoplay=1&amp;title=0&amp;byline=0&amp;portrait=0" data-title="B&amp;G's Cigar Lounge film"><i aria-hidden="true"></i><span>Play the lounge's own film<small>One minute, with sound</small></span></button>
</div>"""


def film_schema(path):
    return {"@type": "VideoObject", "@id": BASE + path + "#film", "name": "B&G's Cigar Lounge film",
            "description": "A one-minute film from B&G's Cigar Lounge in West Carrollton, Ohio, with co-owners Bryan and Gonzo in the humidor.",
            "thumbnailUrl": BASE + "/img/film-poster.webp", "uploadDate": "2025-04-08", "duration": "PT1M",
            "embedUrl": FILM_EMBED, "url": FILM_WATCH, "publisher": {"@id": BASE + "/#lounge"}}


def cigar_svg(length, ring, color, label):
    """A cigar drawn to scale: 100 units per inch, ring gauge in 64ths of an inch."""
    px, x0 = 100, 12
    L, D = length * px, ring / 64 * px
    y, cap = 40 - D / 2, D * 0.62
    path = (f"M{x0 + cap:.1f} {y:.1f} H{x0 + L:.1f} V{y + D:.1f} H{x0 + cap:.1f} "
            f"C{x0 + cap * .3:.1f} {y + D:.1f} {x0} {y + D * .78:.1f} {x0} {y + D / 2:.1f} "
            f"C{x0} {y + D * .22:.1f} {x0 + cap * .3:.1f} {y:.1f} {x0 + cap:.1f} {y:.1f} Z")
    bx = x0 + cap + 34
    return (f'<svg viewBox="0 0 740 80" role="img" aria-label="{label}">'
            f'<path d="{path}" fill="{color}"/><path d="{path}" fill="url(#sz-sh)"/>'
            f'<rect x="{bx:.1f}" y="{y - .5:.1f}" width="54" height="{D + 1:.1f}" fill="#0e47a1"/>'
            f'<rect x="{bx + 4:.1f}" y="{y - .5:.1f}" width="2.5" height="{D + 1:.1f}" fill="#e8cf9a"/>'
            f'<rect x="{bx + 47.5:.1f}" y="{y - .5:.1f}" width="2.5" height="{D + 1:.1f}" fill="#e8cf9a"/></svg>')


def status(text="Open daily, 10 AM to 10 PM"):
    return f'<span class="status" data-open="false"><span class="status__dot" aria-hidden="true"></span><span class="status__txt">{text}</span></span>'


def hours_table(ink=False):
    rows = "".join(f'<tr data-day="{d}"><th scope="row">{d}</th><td>10 AM to 10 PM</td></tr>' for d in DAYS)
    c = "hours hours--ink" if ink else "hours"
    return f'<table class="{c}"><caption>Hours, Eastern time</caption><tbody>{rows}</tbody></table>'


def graph(path, title, desc, crumb, extra):
    url = BASE + path
    store = {
        "@type": "Store", "@id": BASE + "/#lounge", "name": "B&G's Cigar Lounge",
        "description": "Veteran-owned cigar shop and BYOB cigar lounge in West Carrollton, Ohio, with a walk-in Spanish cedar humidor.",
        "url": BASE + "/", "telephone": "+1-937-388-8433", "email": EMAIL,
        "image": [BASE + "/img/humidor-panorama.webp", BASE + "/img/casa-de-coronas.webp", BASE + "/img/lounge-entry.webp"],
        "logo": BASE + "/img/bg-mark-360.png",
        "address": {"@type": "PostalAddress", "streetAddress": "319 W Central Ave", "addressLocality": "West Carrollton",
                    "addressRegion": "OH", "postalCode": "45449", "addressCountry": "US"},
        "hasMap": html.unescape(GOOGLE),
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": DAYS, "opens": "10:00", "closes": "22:00"}],
        "foundingDate": "2020-02-07",
        "founder": [{"@type": "Person", "name": "Bryan Emerson"}, {"@type": "Person", "name": "Gonzo Gonzales"}],
        "areaServed": ["West Carrollton, Ohio", "Dayton, Ohio", "Miamisburg, Ohio"],
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                           ["Walk-in humidor", "BYOB", "Free coffee", "Cigar lockers", "TVs", "Wi-Fi", "Wheelchair accessible"]],
        "sameAs": [OFFICIAL] + [u for _, u in SOCIAL] + [YELP],
    }
    g = [
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "B&G's Cigar Lounge (concept site)",
         "creator": {"@type": "Person", "name": "Jake Labate", "url": "https://www.jakelabate.com/"}},
        store,
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": html.unescape(title), "description": html.unescape(desc),
         "isPartOf": {"@id": BASE + "/#site"}, "about": {"@id": BASE + "/#lounge"}, "inLanguage": "en-US"},
    ]
    if crumb:
        g.append({"@type": "BreadcrumbList", "@id": url + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    g += extra or []
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":"))


def head(path, slug, title, desc, crumb, extra, preload=None):
    url = BASE + path
    og = f"{BASE}/img/og/{slug}.jpg"
    pre = f'<link rel="preload" as="image" href="{preload}" fetchpriority="high">\n' if preload else ""
    robots = '<meta name="robots" content="noindex">\n' if slug == "404" else ""
    canon = "" if slug == "404" else f'<link rel="canonical" href="{url}">\n'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{canon}{robots}<meta name="theme-color" content="#eedcc0">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="B&amp;G's Cigar Lounge">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og}">
<link rel="preload" as="font" type="font/woff2" href="/fonts/rozha-one-400.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="/fonts/libre-franklin-var.woff2" crossorigin>
{pre}<link rel="stylesheet" href="/assets/site.css?v={V}">
<script type="application/ld+json">{graph(path, title, desc, crumb, extra)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(path)}
<main id="main">
"""


def header(path):
    items = "".join(f'<a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == path else ""}>{t}</a>' for h, t in NAV)
    return f"""<header class="top">
<div class="wrap top__in">
<a class="brand" href="/" aria-label="B&amp;G's Cigar Lounge, home">
<img src="/img/bg-mark-360.png" width="290" height="360" alt="">
<span><span class="brand__name">B&amp;G's</span><span class="brand__kind">Cigar Lounge, West Carrollton</span></span>
</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{items}</nav>
{status()}
<a class="btn btn--small top__call" href="{TEL}">Call {PHONE}</a>
</div>
</header>"""


def footer():
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    soc = "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in SOCIAL)
    return f"""</main>
<footer class="foot">
<div class="wrap">
<div class="foot__grid">
<div class="foot__brand">
<img src="/img/bg-mark-pale-360.png" width="290" height="360" alt="" loading="lazy">
<div>
<p class="foot__name">B&amp;G's Cigar Lounge</p>
<p>A veteran-owned cigar shop and BYOB lounge in West Carrollton, Ohio, open since February 2020.</p>
</div>
</div>
<div>
<h2>Find the lounge</h2>
<ul>
<li>{ADDRESS_1}<br>{ADDRESS_2}</li>
<li><a href="{TEL}">{PHONE}</a></li>
<li><a href="{DIRECTIONS}" rel="noopener">Get directions</a></li>
</ul>
</div>
<div>
<h2>Hours</h2>
<ul>
<li>Every day, 10 AM to 10 PM</li>
<li>{status()}</li>
</ul>
<h2 style="margin-top:22px">Pages</h2>
<ul>{nav}</ul>
</div>
<div>
<h2>Follow B&amp;G's</h2>
<ul>{soc}</ul>
</div>
</div>
<div class="foot__fine">
<p>You must be 21 or older to buy tobacco products in the United States.</p>
<p>This is a concept website built by <a href="https://www.jakelabate.com/" rel="noopener">Jake Labate, SEO Consultant</a>, from publicly available information. It is not the lounge's official site, which is <a href="{OFFICIAL}" rel="noopener">bgscigars.com</a>.</p>
</div>
</div>
</footer>
<script src="/assets/site.js?v={V}" defer></script>
</body>
</html>
"""


def phead(crumb, h1, lead):
    return f"""<section class="phead">
<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span>{crumb}</span></nav>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
</div>
</section>"""


def pano(caption, lazy=True):
    alt, w, h = PHOTO["humidor-panorama"]
    attrs = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f"""<figure class="pano" tabindex="0" aria-label="Panorama of the walk-in humidor. Use the left and right arrow keys to look around.">
<img src="/img/humidor-panorama.webp" width="{w}" height="{h}" alt="{alt}" draggable="false"{attrs}>
<figcaption class="pano__cap"><b>{caption}</b><span class="pano__hint">Drag to look around</span></figcaption>
</figure>"""


def visit_block():
    return f"""<section class="sec sec--navy on-dark" id="visit">
<div class="wrap visit">
<div class="visit__col">
<h2>Come by</h2>
<address>{ADDRESS_1}<br>{ADDRESS_2}</address>
{status()}
<p>West Carrollton sits in the middle of the Greater Dayton area, minutes from downtown Dayton, the Dayton Mall, and Cox Arboretum. No reservation needed.</p>
<div class="btns">
<a class="btn" href="{DIRECTIONS}" rel="noopener">Get directions</a>
<a class="btn btn--line" href="{TEL}">Call {PHONE}</a>
</div>
</div>
<div>{hours_table()}</div>
</div>
</section>"""


# ------------------------------------------------------------------ pages

def page_home():
    title = "B&amp;G's Cigar Lounge | Cigar Shop &amp; BYOB Lounge, West Carrollton OH"
    desc = "Veteran-owned cigar shop and BYOB lounge near Dayton. Walk-in Spanish cedar humidor with more than 1,000 cigars. Open every day, 10 AM to 10 PM."
    stops = [
        ("lounge-entry", "#1b2947", "Start at the counter",
         "Navy walls, club chairs, and shelves of cutters and lighters. The glass door at the back is the humidor.",
         '<a class="more" href="/lounge/">See the whole lounge</a>'),
        ("humidor-shelves", "#c39a69", "Pick in the humidor",
         "A self-contained, 384 square foot room lined in Spanish cedar and kept climate and humidity controlled. The lounge says it holds more than 1,000 cigars.",
         '<a class="more" href="/humidor/">Step into the humidor</a>'),
        ("casa-de-coronas", "#8a531f", "Sit down in Casa de Coronas",
         "The first lounge, opened with the humidor in 2020. The name means house of crowns. Leather seating, big-screen TVs, and tables for dominoes and cards.",
         ""),
        ("lounge-coffee-lockers", "#1b2947", "Pour a coffee",
         "A coffee station sits next to a wall of wooden cigar lockers, under a screen that lists upcoming events. The coffee is free.",
         '<a class="more" href="/events/">How events work</a>'),
        ("lounge-green-room", "#2c5237", "Bring the group",
         "A room with green walls and one long table, for when everyone wants to sit together.",
         ""),
        ("lounge-leather-corner", "#5b3a24", "Or take the window seats",
         "A leather sofa and club chairs around a coffee table, with a TV overhead and daylight beside you.",
         '<a class="more" href="/visit/">Plan a visit</a>'),
    ]
    stage = "".join(pic(n, "(min-width: 861px) 52vw, 100vw") for n, *_ in stops)
    steps = "".join(f'<article class="walk__step" data-mat="{mat}">{pic(n, "100vw")}<h3>{h}</h3><p>{t}</p>{link}</article>'
                    for n, mat, h, t, link in stops)
    makers = "".join(f"<li>{m}</li>" for m in MAKERS)
    body = f"""<section class="hero">
<canvas class="hero__smoke" aria-hidden="true"></canvas>
<div class="wrap">
<h1>Bring a bottle. B&amp;G's has the cigars.</h1>
<div class="hero__row">
<p class="lead">B&amp;G's Cigar Lounge is a veteran-owned cigar shop and BYOB lounge at 319 W Central Ave in West Carrollton, minutes from downtown Dayton. Choose from more than 1,000 cigars in the walk-in humidor, then keep a leather chair as long as you like.</p>
<div class="hero__act">
{status()}
<div class="btns">
<a class="btn" href="{DIRECTIONS}" rel="noopener">Get directions</a>
<a class="btn btn--line" href="{TEL}">Call {PHONE}</a>
</div>
</div>
</div>
</div>
<div class="hero__cigar" aria-hidden="true">
<div class="cigar"><div class="cigar__body"><span class="cigar__band">B&amp;G's</span></div><div class="cigar__ember"></div><div class="cigar__ash"></div></div>
</div>
<div class="hero__pano">
{pano("The walk-in humidor: 384 square feet, lined in Spanish cedar.", lazy=False)}
</div>
</section>

<section class="sec sec--pale">
<div class="wrap">
<div class="sec__head"><h2>Good to know before your first visit</h2></div>
<dl class="ledger">
<div><dt>Bring your own bottle</dt><dd>B&amp;G's is BYOB. Bring whatever you like to drink with a cigar.</dd></div>
<div><dt>Coffee is on the house</dt><dd>There is a free coffee station, and non-alcoholic drinks are sold on site.</dd></div>
<div><dt>Walk right in</dt><dd>No reservation and no membership needed. Buy a cigar and take a seat.</dd></div>
<div><dt>Open late, every day</dt><dd>10 AM to 10 PM, seven days a week.</dd></div>
<div><dt>Room to spread out</dt><dd>Leather chairs, TVs for the game, and tables for dominoes and cards, in an 8,000 square foot building with its own parking.</dd></div>
<div><dt>Veteran owned</dt><dd>Opened in 2020 by Bryan Emerson and Gonzo Gonzales, both retired from the U.S. Air Force.</dd></div>
</dl>
</div>
</section>

<section class="sec sec--grain">
<div class="wrap split">
<div class="split__txt">
<h2>A minute inside B&amp;G's</h2>
<p>The lounge made its own one-minute film. That is Bryan and Gonzo on the cover, standing in the humidor.</p>
<a class="btn btn--line" href="/story/">Read their story</a>
</div>
{film()}
</div>
</section>

<section class="sec sec--navy on-dark">
<div class="wrap">
<div class="sec__head">
<h2>Walk the building</h2>
<p class="lead">From the front counter to the window seats. Scroll and the room changes.</p>
</div>
<div class="walk">
<div class="walk__pin"><div class="walk__stage" aria-hidden="true">{stage}</div></div>
<div class="walk__steps">{steps}</div>
</div>
</div>
</section>

<section class="sec sec--grain" id="pick">
<div class="wrap">
<div class="sec__head">
<h2>Not sure what to smoke?</h2>
<p class="lead">Answer three questions and walk in knowing what to ask for. The staff will take it from there.</p>
</div>
<div class="pick">
<form class="pick__form" onsubmit="return false">
<div>
<label class="pick__label" for="pick-time">How long can you stay?</label>
<div class="pick__time"><output id="pick-min" for="pick-time">50 min</output><small>in the chair</small></div>
<input type="range" id="pick-time" min="20" max="120" step="5" value="50">
</div>
<fieldset>
<legend>How strong do you like it?</legend>
<div class="chips">
<label><input type="radio" name="body" value="mild"><span>Go easy on me</span></label>
<label><input type="radio" name="body" value="medium" checked><span>Somewhere in the middle</span></label>
<label><input type="radio" name="body" value="full"><span>Bring it on</span></label>
</div>
</fieldset>
<fieldset>
<legend>What are you drinking?</legend>
<div class="chips">
<label><input type="radio" name="drink" value="coffee" checked><span>Coffee</span></label>
<label><input type="radio" name="drink" value="bourbon"><span>Bourbon or rye</span></label>
<label><input type="radio" name="drink" value="rum"><span>Rum</span></label>
<label><input type="radio" name="drink" value="beer"><span>Beer</span></label>
<label><input type="radio" name="drink" value="wine"><span>Wine</span></label>
<label><input type="radio" name="drink" value="water"><span>Water or soda</span></label>
</div>
</fieldset>
</form>
<div class="pick__out" aria-live="polite">
<p class="pick__say">At the counter, say:</p>
<p class="pick__ask" id="pick-ask">&ldquo;A medium-bodied robusto in a Habano or Cameroon wrapper, please.&rdquo;</p>
<div class="pick__viz" id="pick-viz"></div>
<p class="pick__spec" id="pick-spec">A robusto is typically 5 inches long with a 50 ring gauge, good for 45 minutes to an hour.</p>
<div class="pick__notes">
<p id="pick-n1">Habano and Cameroon wrappers usually bring more spice and a little sweetness without knocking you back.</p>
<p id="pick-n2">Coffee with a mild or medium cigar is the classic morning pairing, and the coffee at B&amp;G's is free.</p>
<p>Co-owner Gonzo Gonzales has said the right strength depends on your palate, which can shift with your last meal and how hydrated you are. Tell the counter what you have eaten.</p>
</div>
<p class="pick__fine">Sizes and smoking times are typical figures, and stock changes. The staff will tell you what is in the humidor today.</p>
</div>
</div>
</div>
</section>

<section class="sec sec--blue on-dark">
<div class="wrap">
<div class="sec__head">
<h2>On the shelves</h2>
<p class="lead">Makers the lounge lists on its own humidor page. Stock moves, so call if you are after one cigar in particular.</p>
</div>
<ul class="makers">{makers}</ul>
<p style="margin-top:32px"><a class="btn" href="/humidor/">Browse the humidor</a></p>
</div>
</section>

<section class="sec sec--pale">
<div class="wrap split">
<div class="split__txt">
<h2>Two retired airmen and a former sports bar</h2>
<p>Bryan Emerson and Gonzo Gonzales met in 2003 while stationed in Korea. After Air Force careers of 22 and 20 years, they turned the old Zippers Sports Bar on West Central Avenue into the lounge they wanted to sit in themselves.</p>
<a class="btn btn--line" href="/story/">Read how B&amp;G's got built</a>
</div>
<blockquote class="quote">
<p>&ldquo;We thought we would really enjoy sharing our passion with other people.&rdquo;</p>
<cite>Bryan Emerson, co-owner, to the <a href="{SRC_DDN}" rel="noopener">Dayton Daily News</a></cite>
</blockquote>
</div>
</section>

<section class="sec sec--grain">
<div class="wrap split split--top">
<div class="split__txt">
<h2>Brand nights and monthly events</h2>
<p>B&amp;G's describes its calendar as weekly deals and monthly cigar events. When a cigar maker sends a rep, expect event-only deals and a full lounge.</p>
<a class="btn btn--line" href="/events/">How events work at B&amp;G's</a>
</div>
<ul class="dated">
<li><time datetime="2026-10-09">Oct 9, 2026</time><div><h3>Rocky Patel night</h3><p>Friday, 5 PM to 9 PM, listed on Rocky Patel's event calendar.</p></div></li>
<li><time datetime="2026-03-06">Mar 6, 2026</time><div><h3>Drew Estate night</h3><p>Friday, 5 PM to 8 PM, hosted by Drew Estate's Rex Mercer.</p></div></li>
<li><time datetime="2026-02-06">Feb 6, 2026</time><div><h3>United Cigars event</h3><p>Friday, announced that morning on the lounge's YouTube channel.</p></div></li>
</ul>
</div>
</section>

<section class="sec sec--pale">
<div class="wrap">
<div class="sec__head">
<h2>4.9 stars on Google, from more than 390 reviews</h2>
<p class="lead">Yelp shows 5.0 from 17 reviews. Counts are as listed in late 2026. Read them on <a href="{GOOGLE}" rel="noopener">Google</a> or <a href="{YELP}" rel="noopener">Yelp</a>.</p>
</div>
<ul class="said">
<li><h3>Staff who know the stock</h3><p>Reviewers credit the people behind the counter with knowing their inventory and suggesting what to try.</p></li>
<li><h3>Shown around on a first visit</h3><p>New visitors describe being walked through the layout and the humidor in person.</p></li>
<li><h3>Plenty of seats</h3><p>Visitors mention a good-size lounge, lots of seating, and TVs all over.</p></li>
</ul>
</div>
</section>
{visit_block()}
"""
    return "/", "index", title, desc, None, [film_schema("/")], "/img/humidor-panorama.webp", body


def page_humidor():
    title = "Walk-In Humidor &amp; Cigar Selection | B&amp;G's Cigar Lounge"
    desc = "Inside the 384 square foot Spanish cedar humidor at B&amp;G's Cigar Lounge in West Carrollton, Ohio: more than 1,000 cigars, the makers on the shelves, and a size guide."
    shelf = "".join(f"<li>{m}</li>" for m in MAKERS)
    counts = [("Opening week, February 2020", "Reported by Dayton937", "700+", 70),
              ("February 2020", "Reported by the Dayton Daily News", "750", 75),
              ("During the phase two build", "The lounge's Yelp description", "800+", 80),
              ("Today", "The lounge's own website", "1,000+", 100)]
    bars = "".join(f'<li><div class="count__what"><b>{a}</b><span>{b}</span></div><div class="count__bar" style="--v:{v * .78:.0f}"><i></i><em>{n}</em></div></li>'
                   for a, b, n, v in counts)
    sizes = [("Petit corona", 4.5, 42, "4&frac12; inches, 42 ring gauge. About 30 minutes."),
             ("Corona", 5.5, 42, "5&frac12; inches, 42 ring gauge. About 45 minutes."),
             ("Robusto", 5, 50, "5 inches, 50 ring gauge. 45 minutes to an hour."),
             ("Toro", 6, 52, "6 inches, 52 ring gauge. An hour to an hour and a half."),
             ("Churchill", 7, 48, "7 inches, 48 ring gauge. An hour and a half to two hours.")]
    srows = "".join(f'<li><div><b>{n}</b><span>{t}</span></div>{cigar_svg(l, r, "#7a4a26", f"A {n.lower()} drawn to scale")}</li>' for n, l, r, t in sizes)
    body = f"""{phead("Humidor", "The walk-in humidor at B&amp;G's Cigar Lounge", "A self-contained, 384 square foot room lined in Spanish cedar, climate and humidity controlled, holding more than 1,000 cigars. When it opened in 2020, co-owner Bryan Emerson called it the largest walk-in humidor in Dayton.")}
{pano("Every wall is shelving. So is the island in the middle.", lazy=False)}

<section class="sec sec--pale">
<div class="wrap">
<div class="sec__head">
<h2>How the shelves have filled</h2>
<p class="lead">The count has climbed since opening week. These are the figures the lounge and local press have published along the way.</p>
</div>
<ul class="count">{bars}</ul>
</div>
</section>

<section class="sec sec--grain">
<div class="wrap">
<div class="sec__head">
<h2>Makers on the shelves</h2>
<p class="lead">These {len(MAKERS)} makers appear on the lounge's own humidor page. Stock changes, and the lounge also hosts brand nights for makers such as Rocky Patel, so call <a href="{TEL}">{PHONE}</a> to check on a specific cigar.</p>
</div>
<div class="filter">
<label for="maker-q">Find a maker</label>
<input id="maker-q" type="search" placeholder="Try Oliva or Tatuaje" autocomplete="off">
<span class="filter__n" id="maker-n" aria-live="polite">{len(MAKERS)} makers</span>
</div>
<ul class="shelf">{shelf}</ul>
<p class="empty" id="maker-none" hidden>No maker on this list matches that. Call the lounge at <a href="{TEL}">{PHONE}</a> to ask what is in stock.</p>
</div>
</section>

<section class="sec sec--pale">
<div class="wrap">
<div class="sec__head">
<h2>Sizes, drawn to scale</h2>
<p class="lead">A bigger cigar is a longer sit, not a stronger smoke. These five common sizes are drawn in proportion to each other.</p>
</div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="sz-sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdeb0" stop-opacity=".38"/><stop offset=".4" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#140800" stop-opacity=".45"/></linearGradient></defs></svg>
<ul class="sizes">{srows}</ul>
<p class="small" style="margin-top:22px">Dimensions and times are typical figures and vary by maker. Ring gauge is the diameter in 64ths of an inch.</p>
<p style="margin-top:22px"><a class="btn btn--line" href="/#pick">Find your size and strength</a></p>
</div>
</section>

<section class="sec sec--grain">
<div class="wrap">
<div class="sec__head">
<h2>Mild, medium, or full</h2>
<p class="lead">You do not need to arrive knowing what you want. Co-owner Gonzo Gonzales has said the right strength depends on your palate, which can shift with your last meal and even how hydrated you are. Tell the counter what you have eaten and what you are drinking.</p>
</div>
<div class="strength">
<div><h3>Mild</h3><p>Lighter and smoother. A common place to start, and an easy match for a morning coffee.</p></div>
<div><h3>Medium</h3><p>More spice and depth without the punch. Where a lot of regular smokers settle.</p></div>
<div><h3>Full</h3><p>Rich and heavy. Smoke it slowly, after a meal, with something that can stand next to it.</p></div>
</div>
</div>
</section>

<section class="sec sec--navy on-dark">
<div class="wrap split">
<figure>{pic("humidor-shelves")}<figcaption>Shelves in the humidor, boxes open so you can see what you are buying.</figcaption></figure>
<div class="split__txt">
<h2>More than cigars</h2>
<p>The shop side of B&amp;G's also sells cutters, lighters, and home humidors, and offers gift certificates.</p>
<p>Buy a cigar to take home, or carry it a few steps into the lounge and light it there.</p>
<div class="btns"><a class="btn" href="/lounge/">See the lounge</a><a class="btn btn--line" href="/visit/">Hours and directions</a></div>
</div>
</div>
</section>
"""
    return "/humidor/", "humidor", title, desc, "Humidor", None, "/img/humidor-panorama.webp", body


def page_lounge():
    title = "Inside the Lounge: Rooms &amp; Amenities | B&amp;G's Cigar Lounge"
    desc = "Tour B&amp;G's Cigar Lounge in West Carrollton, Ohio: Casa de Coronas, the phase two rooms, cigar lockers, free coffee, TVs, and a BYOB policy."
    shots = [("lounge-entry", "w4", "Looking in from the entry, with the humidor door at the back"),
             ("lounge-counter", "", "The sales counter"),
             ("lounge-floor", "w3", "Club chairs on the main floor"),
             ("lounge-coffee-lockers", "w3", "Coffee station, lockers, and the events screen"),
             ("lounge-green-room", "", "The long table in the green room"),
             ("lounge-leather-corner", "w4", "Leather seating by the window")]
    gal = "".join(f'<button type="button" class="{c}" data-full="/img/{n}.webp">{pic(n, "(min-width: 861px) 60vw, 100vw")}<span>{cap}</span></button>' for n, c, cap in shots)
    body = f"""{phead("Lounge", "Inside the lounge at B&amp;G's Cigar Lounge", "B&amp;G's calls itself a warm home away from home, a place to enjoy a cigar without having to endure the weather. Here is what that looks like, room by room.")}

<section class="sec sec--navy on-dark">
<div class="wrap split">
<figure>{pic("casa-de-coronas", lazy=False)}<figcaption>Casa de Coronas on a busy night.</figcaption></figure>
<div class="split__txt">
<h2>Casa de Coronas</h2>
<p>The first lounge, opened alongside the humidor in February 2020. The name translates to house of crowns.</p>
<p>At opening it measured 1,200 square feet, with big-screen TVs, lounge-style leather seating, and tables set up for dominoes and card games.</p>
</div>
</div>
</section>

<section class="sec sec--pale">
<div class="wrap">
<div class="sec__head">
<h2>Phase two</h2>
<p class="lead">The building is 8,000 square feet, and the owners planned from day one to grow into it. The phase two rooms added navy walls, a wood-fronted counter, a coffee station, cigar lockers, and more places to sit. Select a photo to enlarge it.</p>
</div>
<div class="gal">{gal}</div>
</div>
</section>

<section class="sec sec--grain">
<div class="wrap">
<div class="sec__head"><h2>What is here</h2></div>
<dl class="ledger">
<div><dt>BYOB</dt><dd>Bring your own bottle to pair with your cigar.</dd></div>
<div><dt>Free coffee</dt><dd>A coffee station in the phase two room, plus non-alcoholic drinks on site.</dd></div>
<div><dt>TVs throughout</dt><dd>Big screens for the game in more than one room.</dd></div>
<div><dt>Leather seating</dt><dd>Sofas and club chairs, along with tables and chairs for groups.</dd></div>
<div><dt>Dominoes and cards</dt><dd>Tables set up for a game while you smoke.</dd></div>
<div><dt>Cigar lockers</dt><dd>Wooden lockers on site. Ask at the counter about terms.</dd></div>
<div><dt>Indoor and outdoor seating</dt><dd>The lounge lists both indoor and outdoor areas.</dd></div>
<div><dt>Parking and access</dt><dd>On-site parking, and listed as wheelchair accessible.</dd></div>
<div><dt>Wi-Fi</dt><dd>Listed among the lounge's amenities.</dd></div>
</dl>
</div>
</section>

<section class="sec sec--pale">
<div class="wrap cols2">
<div class="stack">
<h2>Built to move smoke</h2>
<p>A cigar lounge needs far more exhaust and fresh air than an ordinary shop. During the build, <a href="{SRC_ENV}" rel="noopener">Envisage Architecture</a> coordinated mechanical and structural engineers to handle the ventilation and to open up the floor by removing columns.</p>
<p>The rooftop equipment that does the work sits behind a screen, added so it would not be an eyesore from the street. You can see the exposed ductwork overhead in the phase two rooms.</p>
</div>
<div class="stack">
<h2>Lockers and membership</h2>
<p>When B&amp;G's opened, the owners said they planned to offer memberships that come with a locker and 24-hour access to the lounge. The lockers are in place today, and cigar directories list memberships with 24-hour member access.</p>
<p>Membership terms are not published online. Ask at the counter or call <a href="{TEL}">{PHONE}</a>.</p>
</div>
</div>
</section>

<section class="sec sec--navy on-dark sec--tight">
<div class="wrap stack">
<h2>Pick a cigar first, then pick a chair</h2>
<div class="btns"><a class="btn" href="/humidor/">Browse the humidor</a><a class="btn btn--line" href="/visit/">Plan a visit</a></div>
</div>
</section>

<dialog class="box" aria-label="Photo viewer">
<div class="box__in">
<div class="box__bar"><div class="btns"><button type="button" data-prev>Back</button><button type="button" data-next>Next</button></div><button type="button" data-close>Close</button></div>
<div class="box__img"><img src="" alt=""></div>
<p class="box__cap"></p>
</div>
</dialog>
"""
    return "/lounge/", "lounge", title, desc, "Lounge", None, None, body


def page_events():
    title = "Cigar Events &amp; Brand Nights | B&amp;G's Cigar Lounge"
    desc = "How events work at B&amp;G's Cigar Lounge in West Carrollton, Ohio: monthly cigar events, weekly deals, and brand nights with makers like Drew Estate and Rocky Patel."
    alt = PHOTO["events-video-poster"][0]
    soc = dict(SOCIAL)
    reel = "".join(
        f'<button type="button" data-id="{v}" data-title="{lab}, {day}" aria-pressed="{"true" if i == 0 else "false"}">'
        f'<img src="/img/{th}.webp" width="640" height="360" alt="" loading="lazy" decoding="async"><b>{lab}</b><span>{day}</span></button>'
        for i, (v, lab, day, ts, th) in enumerate(VIDEOS))
    extra = [{"@type": "VideoObject", "@id": BASE + "/events/#video", "name": "Upcoming events at B&G's Cigar Lounge",
              "description": "B&G's Cigar Lounge in West Carrollton, Ohio, announces its upcoming events in this video from the lounge's YouTube channel.",
              "thumbnailUrl": BASE + "/img/events-video-poster.webp", "uploadDate": VIDEOS[0][3],
              "embedUrl": "https://www.youtube-nocookie.com/embed/" + VIDEO_ID, "url": "https://www.youtube.com/watch?v=" + VIDEO_ID,
              "publisher": {"@id": BASE + "/#lounge"}}]
    body = f"""{phead("Events", "Events at B&amp;G's Cigar Lounge", "B&amp;G's runs weekly deals and monthly cigar events. The biggest nights are brand nights, when a cigar maker sends a rep to the lounge.")}

<section class="sec sec--pale">
<div class="wrap cols2">
<div class="stack">
<h2>What a brand night is</h2>
<p>A rep from the maker sets up in the lounge for the evening. Drew Estate's listing for its March 2026 night at B&amp;G's promised event-only deals and exclusive swag, plus time in the lounge with other smokers.</p>
<p>The brand nights on record at B&amp;G's have all fallen on Fridays, and the ones with published times started at 5 PM. The lounge is BYOB on event nights like any other.</p>
</div>
<div class="video" id="evp">
<img src="/img/events-video-poster-900.webp" srcset="/img/events-video-poster-900.webp 900w, /img/events-video-poster.webp 1280w" sizes="(min-width: 861px) 50vw, 100vw" width="1280" height="720" alt="{alt}" loading="lazy" decoding="async">
<button type="button" data-id="{VIDEO_ID}" data-title="Upcoming events at B&amp;G's Cigar Lounge"><i aria-hidden="true"></i><span>Play &ldquo;Upcoming events&rdquo; from the lounge's YouTube channel<small>Posted {VIDEOS[0][2]}</small></span></button>
</div>
</div>
<div class="wrap film">
<h3>More from the lounge's YouTube channel</h3>
<p>B&amp;G's announces its events on video. Pick one and it plays in the player above.</p>
<div class="reel" data-for="evp">{reel}</div>
</div>
</section>

<section class="sec sec--grain">
<div class="wrap">
<div class="sec__head"><h2>On record</h2></div>
<ul class="dated">
<li><time datetime="2026-10-09">Oct 9, 2026</time><div><h3>Rocky Patel night</h3><p>Friday, 5 PM to 9 PM. Listed on <a href="{SRC_RP}" rel="noopener">Rocky Patel's event calendar</a>.</p></div></li>
<li><time datetime="2026-03-06">Mar 6, 2026</time><div><h3>Drew Estate night</h3><p>Friday, 5 PM to 8 PM, hosted by Drew Estate's Rex Mercer. Listed by <a href="{SRC_DREW}" rel="noopener">Drew Estate</a>.</p></div></li>
<li><time datetime="2026-02-06">Feb 6, 2026</time><div><h3>United Cigars event</h3><p>Friday. Announced that morning on the lounge's <a href="https://www.youtube.com/watch?v=Z8LqC0U7NFc" rel="noopener">YouTube channel</a>.</p></div></li>
<li><time datetime="2025-12">Dec 2025</time><div><h3>Twelve days of Christmas</h3><p>A daily reveal and prize drawing, with winners named on video each day through the final drawing on December 24.</p></div></li>
<li><time datetime="2020-02-07">Feb 7, 2020</time><div><h3>Grand opening</h3><p>Friday, 5 PM to 9 PM on Super Bowl weekend, marking the opening of the humidor and Casa de Coronas.</p></div></li>
</ul>
</div>
</section>

<section class="sec sec--navy on-dark">
<div class="wrap">
<div class="sec__head">
<h2>Where to find the next one</h2>
<p class="lead">B&amp;G's announces events on its own channels, and on a screen inside the lounge.</p>
</div>
<dl class="ledger">
<div><dt><a href="{soc['Facebook']}" rel="noopener">Facebook</a></dt><dd>The lounge's main page for announcements.</dd></div>
<div><dt><a href="{soc['Instagram']}" rel="noopener">Instagram</a></dt><dd>Posts from the lounge at @bgscigars.</dd></div>
<div><dt><a href="{soc['YouTube']}" rel="noopener">YouTube</a></dt><dd>Home of the Upcoming events videos.</dd></div>
<div><dt><a href="https://bgscigars.com/calendar" rel="noopener">The lounge's calendar</a></dt><dd>On its official site, bgscigars.com.</dd></div>
<div><dt>The events screen</dt><dd>Next to the coffee station, if you are already in a chair.</dd></div>
<div><dt>The phone</dt><dd>Call <a href="{TEL}">{PHONE}</a> and ask what is coming up.</dd></div>
</dl>
</div>
</section>

<section class="sec sec--pale">
<div class="wrap stack">
<h2>Tastings and pairings</h2>
<p>Cigar tastings and bourbon pairings were part of the plan from opening week, and the lounge has kept a regular calendar since. To ask about hosting something of your own, call <a href="{TEL}">{PHONE}</a>.</p>
<a class="btn btn--line" href="/visit/">Hours and directions</a>
</div>
</section>
"""
    return "/events/", "events", title, desc, "Events", extra, None, body


def page_story():
    title = "Our Story: Two Retired Airmen | B&amp;G's Cigar Lounge"
    desc = "How Air Force retirees Bryan Emerson and Gonzo Gonzales turned a former West Carrollton sports bar into B&amp;G's Cigar Lounge, opened February 2020."
    line = [("2003", "Two airmen meet in Korea", "Emerson and Gonzales are both stationed there with the Air Force.", ""),
            ("Mid-2018", "The idea takes shape", "The pair begin planning an upscale lounge. They look at locations around Ohio and in neighboring states.", ""),
            ("The site", "319 W Central Ave", "They settle on the former Zippers Sports Bar in West Carrollton. Emerson cited the parking, the square footage, and how close it sits to the interstate, downtown Dayton, and Miamisburg.", ""),
            ("The build", "Engineering for smoke", "Envisage Architecture helps secure the building permit, coordinating engineers on exhaust and fresh air and on removing columns to open the floor.", ""),
            ("July 2019", "Cleared to occupy", "The occupancy permit comes through.", ""),
            ("Feb 7, 2020", "Grand opening", "On Super Bowl weekend, phase one opens: the walk-in humidor and the first lounge, Casa de Coronas.", ""),
            ("Phase two", "Growing into the building", "The lounge expands into more of its 8,000 square feet, adding seating areas, a coffee station, and cigar lockers. The humidor passes 800 cigars, then 1,000.", ""),
            ("2026", "A regular stop for cigar makers", "Drew Estate and Rocky Patel both list brand nights at B&amp;G's.", " is-now")]
    rows = "".join(f'<li class="{c.strip()}"><div class="when">{w}</div><div class="what"><h3>{h}</h3><p>{t}</p></div></li>' for w, h, t, c in line)
    body = f"""{phead("Story", "The story of B&amp;G's Cigar Lounge", "Two retired airmen, a former sports bar, and a plan to build the Dayton area a proper place to sit down with a cigar.")}

<section class="sec sec--pale">
<div class="wrap split split--top">
<div class="split__txt">
<h2>Bryan and Gonzo</h2>
<p>B&amp;G's is owned by Bryan Emerson and Gonzo Gonzales. Emerson, a Michigan native, retired from the U.S. Air Force as a master sergeant after 22 years. Gonzales, a Texas native, retired as a tech sergeant after 20. They met in 2003 while both were stationed in Korea.</p>
<p>They started on cigars the way plenty of people do, with inexpensive gas-station brands, and worked their way up to premium ones. Emerson went on to spend three years behind the counter at The Stogie Smoke Stop in Huber Heights before opening a place of his own.</p>
<p>Their stated goal for the lounge is simple: a home away from home for people who love cigars, where a newcomer never has to feel intimidated.</p>
</div>
<blockquote class="quote">
<p>&ldquo;We thought we would really enjoy sharing our passion with other people.&rdquo;</p>
<cite>Bryan Emerson, to the <a href="{SRC_DDN}" rel="noopener">Dayton Daily News</a></cite>
</blockquote>
</div>
<div class="wrap film">
<figure>{film()}<figcaption>The lounge's own one-minute film. The caption on the cover names the two men in the humidor: Bryan and Gonzo.</figcaption></figure>
</div>
</section>

<section class="sec sec--grain">
<div class="wrap">
<div class="sec__head"><h2>How it got built</h2></div>
<ol class="line">{rows}</ol>
</div>
</section>

<section class="sec sec--navy on-dark">
<div class="wrap split">
<figure>{pic("lounge-floor")}<figcaption>The main floor today.</figcaption></figure>
<div class="split__txt">
<h2>Supporters on the wall</h2>
<p>B&amp;G's opened with a contributor program for people who wanted to back the build. Depending on the level, supporters received smoking jackets or vests, special tumblers, and their names on the lounge's wall of heroes.</p>
<p>The lounge is listed as veteran owned, and its own description of the place has stayed the same since day one: a home away from home.</p>
<div class="btns"><a class="btn" href="/lounge/">Tour the lounge</a><a class="btn btn--line" href="/visit/">Plan a visit</a></div>
</div>
</div>
</section>

<section class="sec sec--pale sec--tight">
<div class="wrap stack">
<h2>Where this account comes from</h2>
<p>The history on this page is drawn from local reporting and project records.</p>
<ul class="sources">
<li><a href="{SRC_DDN}" rel="noopener">Dayton Daily News: Retired airmen open cigar lounge with Dayton's largest walk-in humidor</a></li>
<li><a href="{SRC_937}" rel="noopener">Dayton937: Grand Opening of B&amp;G's Cigar Lounge</a></li>
<li><a href="{SRC_ENV}" rel="noopener">Envisage Architecture: B&amp;G's Cigar Lounge project</a></li>
<li><a href="{OFFICIAL}" rel="noopener">B&amp;G's Cigar Lounge official site</a></li>
</ul>
</div>
</section>
"""
    return "/story/", "story", title, desc, "Story", [film_schema("/story/")], None, body


FAQ = [
    ("What are the hours at B&amp;G's Cigar Lounge?", "B&amp;G's is open every day from 10 AM to 10 PM."),
    ("Do I need a membership or a reservation?", "No. The lounge is walk-in friendly. Buy a cigar from the humidor and take a seat."),
    ("Can I bring my own drinks?", "Yes. B&amp;G's is BYOB, so you can bring a bottle to pair with your cigar. Free coffee and non-alcoholic drinks are available on site."),
    ("Is there food?", "B&amp;G's does not run a kitchen. Some reviews mention guests bringing food along with their drinks, so call ahead if you are planning a meal around your visit."),
    ("I am new to cigars. Will someone help me choose?", "Yes. Visitors regularly describe being shown around the humidor, and the staff will ask what you like and suggest where to start."),
    ("Can I buy cigars to take home?", "Yes. B&amp;G's is a retail cigar shop as well as a lounge, and it also sells cutters, lighters, home humidors, and gift certificates."),
    ("Is there parking?", "Yes. The building has its own parking, and the lounge is listed as wheelchair accessible."),
    ("How old do I have to be?", "You must be 21 or older to buy tobacco products in the United States."),
    ("Are there lockers?", "Yes, there are cigar lockers on site. Membership terms are not published online, so ask at the counter or call (937) 388-8433."),
]


def page_visit():
    title = "Hours, Directions &amp; FAQ | B&amp;G's Cigar Lounge"
    desc = "Visit B&amp;G's Cigar Lounge at 319 W Central Ave, West Carrollton, OH 45449. Open daily 10 AM to 10 PM. On-site parking, BYOB, walk-ins welcome."
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    extra = [{"@type": "FAQPage", "@id": BASE + "/visit/#faq", "mainEntity": [
        {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in FAQ]}]
    soc = "".join(f'<a class="btn btn--line btn--small" href="{u}" rel="noopener">{n}</a>' for n, u in SOCIAL)
    body = f"""{phead("Visit", "Visit B&amp;G's Cigar Lounge", "319 W Central Ave in West Carrollton, Ohio. Open every day from 10 AM to 10 PM, with parking on site.")}

<section class="sec sec--pale">
<div class="wrap cols2">
<div class="stack">
<h2>Hours and contact</h2>
{status()}
{hours_table(ink=True)}
<ul class="plain" style="width:100%">
<li><b>Address</b>{ADDRESS_1}, {ADDRESS_2}</li>
<li><b>Phone</b><a href="{TEL}">{PHONE}</a></li>
<li><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
</ul>
<div class="btns"><a class="btn" href="{DIRECTIONS}" rel="noopener">Get directions</a><a class="btn btn--line" href="{TEL}">Call {PHONE}</a></div>
</div>
<div class="map"><iframe src="{MAP_EMBED}" title="Map showing B&amp;G's Cigar Lounge at 319 W Central Ave, West Carrollton, Ohio" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div>
</section>

<section class="sec sec--grain">
<div class="wrap cols2">
<div class="stack">
<h2>Getting here</h2>
<p>West Carrollton is centrally located in the Greater Dayton area. The lounge is close to the interstate and to Miamisburg, and minutes from downtown Dayton, the Dayton Mall, and Cox Arboretum.</p>
<p>Park on site and walk in. No reservation is needed.</p>
</div>
<div class="stack">
<h2>After a round</h2>
<p>Three golf courses sit within a 10 mile drive, which makes B&amp;G's an easy stop on the way home.</p>
<ul class="plain" style="width:100%">
<li><b>Mound Golf Course</b>Miamisburg</li>
<li><b>PipeStone Golf Club</b>Miamisburg</li>
<li><b>Yankee Trace Golf Club</b>Centerville</li>
</ul>
</div>
</div>
</section>

<section class="sec sec--pale" id="faq">
<div class="wrap">
<div class="sec__head">
<h2>Questions before a first visit</h2>
<p class="lead">Anything else, call <a href="{TEL}">{PHONE}</a>.</p>
</div>
<div class="faq">{faq}</div>
</div>
</section>

<section class="sec sec--grain sec--tight">
<div class="wrap stack">
<h2>Keep up with the lounge</h2>
<div class="social">{soc}</div>
</div>
</section>
"""
    return "/visit/", "visit", title, desc, "Visit", extra, None, body


def page_404():
    title = "Page Not Found | B&amp;G's Cigar Lounge"
    desc = "That page is not here. Head back to the B&amp;G's Cigar Lounge home page for hours, directions, the humidor, and the lounge."
    body = f"""<section class="sec sec--grain">
<div class="wrap lost">
<h1 style="color:var(--blue)">That page went up in smoke</h1>
<p class="lead">The address you followed does not match a page on this site. The lounge is still right where it was: 319 W Central Ave, West Carrollton.</p>
<div class="btns"><a class="btn" href="/">Go to the home page</a><a class="btn btn--line" href="/visit/">Hours and directions</a></div>
</div>
</section>
"""
    return "/404.html", "404", title, desc, None, None, None, body


def main():
    pages = [page_home(), page_humidor(), page_lounge(), page_events(), page_story(), page_visit(), page_404()]
    for path, slug, title, desc, crumb, extra, preload, body in pages:
        out = head(path, slug, title, desc, crumb, extra, preload) + body + footer()
        assert chr(8212) not in out and chr(8211) not in out, f"dash found in {slug}"
        target = os.path.join(ROOT, "404.html") if slug == "404" else os.path.join(ROOT, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(out)
        print("wrote", os.path.relpath(target, ROOT), len(out))
    urls = "".join(f"  <url>\n    <loc>{BASE}{p[0]}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n" for p in pages if p[1] != "404")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")


if __name__ == "__main__":
    main()

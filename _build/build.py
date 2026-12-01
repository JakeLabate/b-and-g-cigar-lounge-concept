#!/usr/bin/env python3
"""Build the B&G's Cigar Lounge concept site into ./site (static HTML, inline CSS and JS)."""
import json, os, html

BASE = "https://b-and-g.jakelabate.com/"
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "B&amp;G's Cigar Lounge"
PHONE_DISPLAY = "(937) 388-8433"
PHONE_TEL = "+19373888433"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&amp;destination=B%26G%27s+Cigar+Lounge%2C+319+W+Central+Ave%2C+West+Carrollton%2C+OH+45449"
GOOGLE_LISTING = "https://www.google.com/maps/search/?api=1&amp;query=B%26G%27s+Cigar+Lounge+West+Carrollton+OH"
MAP_EMBED = "https://www.google.com/maps?q=B%26G%27s%20Cigar%20Lounge%2C%20319%20W%20Central%20Ave%2C%20West%20Carrollton%2C%20OH%2045449&amp;output=embed"
SOCIAL = {
    "Facebook": "https://www.facebook.com/289204588431156",
    "Instagram": "https://www.instagram.com/bgscigars",
    "YouTube": "https://www.youtube.com/@bgscigarlounge3177",
    "X": "https://www.x.com/bgscigars",
    "Bluesky": "https://bsky.app/profile/bgscigarlounge.bsky.social",
}
YELP = "https://www.yelp.com/biz/b-and-gs-cigar-lounge-west-carrollton-city-2"
SRC_DDN = "https://www.daytondailynews.com/places/retired-airmen-get-smoky-with-new-cigar-lounge-featuring-dayton-largest-walk-humidor/ImQHLzEF9Hhk8o4VetdSwM/"
SRC_937 = "https://dayton937.com/the-featured-articles/grand-opening-of-bgs-cigar-lounge.html"
SRC_ENV = "https://www.envisage-arch.com/projects-7-18"
SRC_DREW = "https://drewestate.com/in-store-events/b-gs-cigar-lounge/"
SRC_RP = "https://www.rockypatel.com/events/2026-10-09/"
VIDEO = "https://www.youtube.com/watch?v=gwVid_KVzSs"

PAL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "palette.json")))["tokens"]

BRANDS = ["Altadis", "Ashton", "Crowned Heads", "Curivari", "Drew Estate", "E.P. Carrillo",
          "Espinosa", "General Cigar", "H. Upmann", "Illusione", "Indian Head", "Kristoff",
          "My Father", "Nat Sherman", "Oliva", "Perdomo", "Pier 28", "Plasencia", "Tatuaje",
          "Tre J", "Ventura"]

NAV = [("humidor.html", "Humidor"), ("lounge.html", "Lounge"), ("events.html", "Events"),
       ("story.html", "Story"), ("visit.html", "Visit")]

# ---------------------------------------------------------------- CSS
ROOT = ":root{" + "".join(f"--{k}:{v};" for k, v in PAL.items()) + \
    "--scrim:color-mix(in srgb,var(--navy-deep) 78%,transparent);" \
    "--veil:color-mix(in srgb,var(--navy-deep) 55%,transparent);" \
    "--hair:color-mix(in srgb,var(--chalk) 22%,transparent);" \
    "--hair-ink:color-mix(in srgb,var(--ink) 16%,transparent);" \
    "--display:'Besley','Besley Fallback',Georgia,serif;" \
    "--body:'Quicksand','Quicksand Fallback',Arial,sans-serif;" \
    "--sign:'Michroma','Michroma Fallback',Arial,sans-serif;" \
    "--wrap:1180px;--pad:clamp(20px,5vw,56px);}"

CSS = ROOT + r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:90px}
body{margin:0;font-family:var(--body);font-weight:500;font-size:1.0625rem;line-height:1.65;color:var(--chalk);background:var(--navy)}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--display);font-weight:700;line-height:1.08;margin:0;letter-spacing:-.012em;text-wrap:balance}
h2{font-size:clamp(1.9rem,3.6vw,3rem)}
h3{font-size:clamp(1.25rem,2vw,1.6rem);line-height:1.2}
p{margin:0 0 1.1em;max-width:66ch}
ul,ol,dl{margin:0;padding:0}
button{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:4px}
.on-light :focus-visible{outline-color:var(--brand)}
.wrap{max-width:var(--wrap);margin-inline:auto;padding-inline:var(--pad)}
.skip{position:absolute;left:-999px;top:8px;background:var(--paper);color:var(--ink);padding:10px 16px;border-radius:6px;z-index:100}
.skip:focus{left:12px}
.sign{font-family:var(--sign);font-size:.72rem;letter-spacing:.06em;font-weight:400}
.lede{font-family:var(--display);font-weight:400;font-size:clamp(1.15rem,1.7vw,1.4rem);line-height:1.5;max-width:44ch}
.double{border:0;border-top:4px double var(--cedar);margin:0}

/* header */
.top{position:sticky;top:0;z-index:50;background:var(--navy-deep);border-bottom:1px solid var(--hair)}
.top-in{display:flex;align-items:center;gap:clamp(12px,2vw,28px);min-height:72px}
.brandmark{display:flex;align-items:center;gap:12px;text-decoration:none;margin-right:auto}
.plate{background:var(--paper);border-radius:10px;padding:4px;display:block;line-height:0;flex:none}
.plate img{width:48px;height:48px}
.brandmark b{font-family:var(--display);font-size:1.08rem;line-height:1.05;color:var(--chalk)}
.brandmark small{display:block;font-family:var(--sign);font-size:.6rem;letter-spacing:.08em;color:var(--gold);font-weight:400;margin-top:4px}
.nav{display:flex;gap:clamp(10px,1.6vw,26px);list-style:none}
.nav a{font-family:var(--sign);font-size:.74rem;letter-spacing:.05em;text-decoration:none;color:var(--chalk-dim);padding:10px 2px;border-bottom:2px solid transparent;display:block}
.nav a:hover{color:var(--chalk)}
.nav a[aria-current=page]{color:var(--gold);border-bottom-color:var(--gold)}
.status{display:inline-flex;align-items:center;gap:8px;font-family:var(--sign);font-size:.68rem;letter-spacing:.05em;color:var(--chalk-dim);white-space:nowrap}
.status i{width:9px;height:9px;border-radius:50%;background:var(--rule);flex:none}
.status[data-state=open]{color:var(--open)}
.status[data-state=open] i{background:var(--open);box-shadow:0 0 0 4px color-mix(in srgb,var(--open) 25%,transparent)}
.status[data-state=closed]{color:var(--closed)}
.status[data-state=closed] i{background:var(--closed)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;font-family:var(--body);font-weight:700;font-size:1rem;text-decoration:none;padding:13px 22px;border-radius:999px;border:2px solid transparent;cursor:pointer;line-height:1.2;transition:transform .15s ease}
.btn:hover{transform:translateY(-1px)}
.btn-gold{background:var(--gold);color:var(--ink)}
.btn-blue{background:var(--brand);color:var(--brand-ink)}
.btn-line{border-color:var(--rule);color:var(--chalk)}
.btn-line-ink{border-color:var(--cedar);color:var(--ink)}
.btn-sm{padding:9px 16px;font-size:.92rem}
.burger{display:none;background:none;border:2px solid var(--rule);border-radius:10px;width:46px;height:46px;cursor:pointer;align-items:center;justify-content:center}
.burger span,.burger span::before,.burger span::after{display:block;width:20px;height:2px;background:var(--chalk);position:relative;content:""}
.burger span::before{position:absolute;top:-6px}.burger span::after{position:absolute;top:6px}
@media (max-width:980px){
 .top .status{display:none}
 .burger{display:inline-flex}
 .nav{display:none;position:absolute;left:0;right:0;top:100%;background:var(--navy-deep);flex-direction:column;gap:0;padding:8px var(--pad) 18px;border-bottom:1px solid var(--hair)}
 .nav.open{display:flex}
 .nav a{font-size:.86rem;padding:14px 0;border-bottom:1px solid var(--hair)}
 .top .btn span{display:none}
 .top .btn{padding:11px 13px}
}
@media (max-width:420px){.brandmark small{display:none}}

/* hero */
.hero{padding:clamp(36px,6vw,84px) 0 clamp(28px,4vw,56px)}
.hero-grid{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(280px,.8fr);gap:clamp(28px,5vw,72px);align-items:end}
.hero h1 .who{display:block;font-family:var(--sign);font-weight:400;font-size:.8rem;letter-spacing:.08em;color:var(--gold);margin-bottom:22px;line-height:1.4}
.hero h1 .say{display:block;font-size:clamp(2.3rem,5.6vw,4.9rem);line-height:1.02;letter-spacing:-.022em;color:var(--paper)}
.hero .lede{margin-top:26px;color:var(--chalk)}
.doorcard{background:var(--paper);color:var(--ink);border-radius:18px;padding:22px 24px 24px;box-shadow:0 30px 60px -30px var(--navy-deep)}
.doorcard img{width:132px;margin:0 auto 6px}
.doorcard dl{border-top:4px double var(--cedar);margin-top:10px;padding-top:14px;display:grid;gap:10px}
.doorcard dt{font-family:var(--sign);font-size:.64rem;letter-spacing:.07em;color:var(--cedar-deep);font-weight:400}
.doorcard dd{margin:0;font-weight:700;line-height:1.35}
.doorcard .acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.doorcard .acts .btn{flex:1 1 auto}
@media (max-width:860px){.hero-grid{grid-template-columns:1fr}.doorcard{max-width:420px}}
.hero-in{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}
@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}

/* panorama */
.pano{margin:0}
.pano-track{overflow-x:auto;overflow-y:hidden;height:clamp(240px,48vh,540px);cursor:grab;scrollbar-width:none;background:var(--navy-deep);touch-action:pan-x pan-y}
.pano-track::-webkit-scrollbar{display:none}
.pano-track.grab{cursor:grabbing}
.pano-track img{height:100%;width:auto;max-width:none;min-width:132vw;object-fit:cover;user-select:none;-webkit-user-drag:none}
.pano figcaption{display:flex;gap:18px;justify-content:space-between;align-items:baseline;flex-wrap:wrap;padding-top:14px;padding-bottom:6px;color:var(--chalk-dim);font-size:.95rem}
.pano figcaption span:last-child{font-family:var(--sign);font-size:.66rem;letter-spacing:.06em;color:var(--gold)}

/* sections */
.sec{padding:clamp(56px,8vw,112px) 0}
.sec-head{display:grid;gap:18px;margin-bottom:clamp(28px,4vw,48px);max-width:60ch}
.sec-head p{color:var(--chalk-dim);margin:0}
.on-light{background:var(--paper);color:var(--ink)}
.on-ash{background:var(--ash);color:var(--ink)}
.on-light .sec-head p,.on-ash .sec-head p,.on-light .dim,.on-ash .dim{color:var(--muted)}
.on-light a.tlink,.on-ash a.tlink{color:var(--brand)}
.on-deep{background:var(--navy-deep)}
.on-slate{background:var(--slate)}
.on-green{background:var(--green)}
.on-cedar{background:var(--cedar-deep)}
.dim{color:var(--chalk-dim)}
a.tlink{color:var(--gold);font-weight:700;text-underline-offset:4px;text-decoration-thickness:2px}
.on-cedar a.tlink,.on-green a.tlink,.rooms a.tlink{color:var(--paper)}

/* know list */
.know{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:4px double var(--cedar)}
.know div{padding:26px 28px 26px 0;border-bottom:1px solid var(--hair-ink)}
.know div:not(:nth-child(3n+1)){padding-left:28px;border-left:1px solid var(--hair-ink)}
.know dt{font-family:var(--display);font-weight:700;font-size:1.3rem;line-height:1.2;margin-bottom:8px}
.know dd{margin:0;color:var(--muted)}
@media (max-width:860px){.know{grid-template-columns:1fr 1fr}.know div,.know div:not(:nth-child(3n+1)){padding:22px 22px 22px 0;border-left:0}.know div:nth-child(even){padding-left:22px;border-left:1px solid var(--hair-ink)}}
@media (max-width:560px){.know{grid-template-columns:1fr}.know div,.know div:nth-child(even){padding:20px 0;border-left:0}}

/* rooms */
.rooms{background:var(--cedar-deep);transition:background-color .6s ease;color:var(--chalk)}
.rooms[data-wall=amber]{background:var(--amber)}
.rooms[data-wall=slate]{background:var(--slate)}
.rooms[data-wall=green]{background:var(--green)}
.rooms h2{color:var(--paper)}
.rooms .sec-head p{color:var(--chalk)}
.room-tabs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:26px}
.room-tabs button{font-family:var(--sign);font-size:.7rem;letter-spacing:.05em;background:transparent;border:1.5px solid var(--chalk);color:var(--chalk);padding:10px 16px;border-radius:999px;cursor:pointer}
.room-tabs button[aria-selected=true]{background:var(--chalk);color:var(--ink)}
.room{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:clamp(22px,4vw,56px);align-items:center}
.room[hidden]{display:none}
.room img{border-radius:14px;width:100%;aspect-ratio:16/9;object-fit:cover;box-shadow:0 30px 50px -30px var(--navy-deep)}
.room h3{font-size:clamp(1.6rem,2.8vw,2.3rem);color:var(--paper);margin-bottom:14px}
.room p{color:var(--chalk)}
.room .step{font-family:var(--sign);font-size:.66rem;letter-spacing:.06em;margin-bottom:12px;display:block}
.room-nav{display:flex;gap:10px;margin-top:18px}
.room-nav button{background:transparent;border:1.5px solid var(--chalk);color:var(--chalk);border-radius:999px;padding:9px 18px;font-weight:700;cursor:pointer}
@media (max-width:860px){.room{grid-template-columns:1fr}}

/* marquee */
.shelf{overflow:hidden;padding:6px 0}
.shelf-row{display:flex;width:max-content;animation:slide 60s linear infinite}
.shelf-row.rev{animation-direction:reverse;animation-duration:74s}
.shelf:hover .shelf-row{animation-play-state:paused}
.shelf-row span{font-family:var(--display);font-weight:700;font-size:clamp(1.7rem,3.6vw,3rem);line-height:1.25;white-space:nowrap;padding-right:.9em;display:inline-flex;align-items:center;gap:.9em}
.shelf-row span::after{content:"";width:.32em;height:.32em;background:var(--cedar);transform:rotate(45deg);flex:none}
.shelf-row.rev span{color:var(--muted);font-weight:400}
@keyframes slide{to{transform:translateX(-50%)}}

/* split */
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,80px);align-items:center}
.split.top-align{align-items:start}
.split img{border-radius:14px}
@media (max-width:860px){.split{grid-template-columns:1fr}}
.pull{font-family:var(--display);font-weight:400;font-size:clamp(1.5rem,2.6vw,2.2rem);line-height:1.25;margin:0;padding-left:22px;border-left:4px double var(--cedar)}
.pull footer{font-family:var(--body);font-size:.95rem;font-weight:500;margin-top:14px}

/* lists */
.rows{list-style:none;border-top:1px solid var(--hair)}
.rows li{display:grid;grid-template-columns:minmax(0,11rem) minmax(0,1fr);gap:8px 28px;padding:20px 0;border-bottom:1px solid var(--hair)}
.rows .when{font-family:var(--sign);font-size:.7rem;letter-spacing:.05em;color:var(--gold);padding-top:6px}
.rows b{font-family:var(--display);font-size:1.25rem;display:block;margin-bottom:4px;line-height:1.2}
.rows p{margin:0;color:var(--chalk-dim)}
.on-light .rows,.on-light .rows li,.on-ash .rows,.on-ash .rows li{border-color:var(--hair-ink)}
.on-light .rows .when,.on-ash .rows .when{color:var(--cedar-deep)}
.on-light .rows p,.on-ash .rows p{color:var(--muted)}
@media (max-width:640px){.rows li{grid-template-columns:1fr}}
.ticks{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 36px}
.ticks li{padding:14px 0 14px 30px;border-bottom:1px solid var(--hair);position:relative}
.ticks li::before{content:"";position:absolute;left:4px;top:1.45em;width:10px;height:10px;background:var(--cedar);transform:rotate(45deg)}
.ticks b{display:block;font-family:var(--display);font-size:1.12rem}
.ticks span{color:var(--chalk-dim);font-size:.98rem}
.on-light .ticks li,.on-ash .ticks li{border-color:var(--hair-ink)}
.on-light .ticks span,.on-ash .ticks span{color:var(--muted)}
@media (max-width:700px){.ticks{grid-template-columns:1fr}}

/* voices */
.voices{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.4fr);gap:clamp(28px,5vw,72px)}
.score{font-family:var(--display);font-weight:700;font-size:clamp(4rem,9vw,7rem);line-height:.9;color:var(--paper)}
.score small{font-size:.3em;font-weight:400;display:block;line-height:1.3;margin-top:14px;color:var(--chalk)}
@media (max-width:860px){.voices{grid-template-columns:1fr}}

/* visit */
.hours{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
.hours th,.hours td{text-align:left;padding:11px 0;border-bottom:1px solid var(--hair);font-weight:500}
.hours td{text-align:right}
.hours tr.today th,.hours tr.today td{color:var(--gold);font-weight:700}
.hours tr.today th::after{content:"Today";font-family:var(--sign);font-size:.6rem;letter-spacing:.06em;margin-left:12px;border:1px solid var(--gold);border-radius:999px;padding:3px 8px;font-weight:400;vertical-align:middle}
.map{border:0;display:block;width:100%;height:460px;border-radius:14px;background:var(--slate)}
.nap{font-style:normal;font-size:1.15rem;line-height:1.5}
.nap b{font-family:var(--display);font-size:1.4rem;display:block;margin-bottom:6px}
.acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}

/* page hero */
.phero{padding:clamp(40px,6vw,88px) 0 clamp(36px,5vw,64px)}
.phero h1{font-size:clamp(2.2rem,5vw,4.2rem);line-height:1.04;letter-spacing:-.02em;color:var(--paper);max-width:18ch}
.phero .lede{margin-top:22px}
.crumbs{font-family:var(--sign);font-size:.66rem;letter-spacing:.06em;color:var(--chalk-dim);margin-bottom:22px;list-style:none;display:flex;gap:10px}
.crumbs a{color:var(--gold);text-decoration:none}
.crumbs li+li::before{content:"/";margin-right:10px;color:var(--rule)}

/* brand wall */
.find{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin-bottom:22px}
.find label{font-weight:700}
.find input{font:inherit;font-weight:500;padding:12px 16px;border-radius:999px;border:2px solid var(--cedar);background:var(--paper);color:var(--ink);min-width:min(320px,100%)}
.wall{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
.wall li{background:var(--paper);color:var(--ink);border-radius:999px;padding:14px 22px;font-family:var(--display);font-weight:700;font-size:1.12rem;border:1px solid var(--hair-ink);display:flex;align-items:center;gap:12px}
.wall li::before{content:"";width:12px;height:12px;border-radius:50%;border:3px double var(--cedar);flex:none}
.wall li[hidden]{display:none}
.none{margin-top:16px;font-weight:700}

/* bars */
.bars{display:grid;gap:18px;list-style:none}
.bars li{display:grid;grid-template-columns:minmax(0,15rem) minmax(0,1fr) 5.5rem;gap:16px;align-items:center}
.bars .bar{height:16px;border-radius:999px;background:var(--hair-ink);overflow:hidden}
.bars .bar i{display:block;height:100%;width:0;background:var(--cedar);border-radius:999px;transition:width 1.1s cubic-bezier(.2,.7,.2,1)}
.bars.go .bar i{width:var(--w)}
.bars b{font-family:var(--display);font-size:1.3rem;text-align:right}
.bars small{display:block;color:var(--muted);font-size:.86rem;line-height:1.35}
@media (max-width:640px){.bars li{grid-template-columns:1fr 4.5rem}.bars li>div:first-child{grid-column:1/-1}}

/* strength */
.seg{display:inline-flex;border:2px solid var(--chalk);border-radius:999px;padding:4px;gap:4px;margin-bottom:22px}
.seg button{background:transparent;border:0;border-radius:999px;padding:10px 22px;font-weight:700;cursor:pointer;color:var(--chalk)}
.seg button[aria-pressed=true]{background:var(--chalk);color:var(--ink)}
.strength{min-height:7.5em}
.strength b{font-family:var(--display);font-size:1.5rem;display:block;margin-bottom:8px;color:var(--paper)}

/* gallery + lightbox */
.grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;list-style:none}
.grid li{grid-column:span 2}
.grid li.wide{grid-column:span 4}
.grid li.half{grid-column:span 3}
.grid button{display:block;width:100%;height:100%;padding:0;border:0;background:none;cursor:zoom-in;border-radius:12px;overflow:hidden;position:relative}
.grid img{width:100%;height:100%;object-fit:cover;aspect-ratio:16/10;transition:transform .5s ease}
.grid button:hover img{transform:scale(1.03)}
.grid figcaption,.grid .cap{position:absolute;left:0;right:0;bottom:0;padding:26px 14px 12px;background:linear-gradient(transparent,var(--scrim));color:var(--chalk);font-size:.9rem;text-align:left;font-weight:700}
@media (max-width:760px){.grid li,.grid li.wide,.grid li.half{grid-column:span 6}}
dialog.lb{border:0;padding:0;background:var(--navy-deep);color:var(--chalk);max-width:min(1200px,94vw);width:94vw;border-radius:14px;overflow:hidden}
dialog.lb::backdrop{background:var(--scrim)}
.lb img{width:100%;max-height:78vh;object-fit:contain;background:var(--navy-deep)}
.lb-bar{display:flex;gap:12px;align-items:center;padding:12px 16px}
.lb-bar p{margin:0;flex:1;font-size:.95rem;max-width:none}
.lb-bar button{background:transparent;border:1.5px solid var(--rule);color:var(--chalk);border-radius:999px;padding:8px 16px;font-weight:700;cursor:pointer}

/* timeline */
.line{list-style:none;position:relative;display:grid;gap:0}
.line li{display:grid;grid-template-columns:minmax(0,9.5rem) minmax(0,1fr);gap:0 clamp(20px,4vw,48px);padding:0 0 38px;position:relative}
.line li>div{border-left:2px solid var(--cedar);padding-left:clamp(20px,3vw,36px);padding-bottom:4px;position:relative}
.line li>div::before{content:"";position:absolute;left:-8px;top:.5em;width:14px;height:14px;background:var(--gold);transform:rotate(45deg)}
.line .yr{font-family:var(--display);font-weight:700;font-size:1.5rem;color:var(--gold);line-height:1.2}
.line b{font-family:var(--display);font-size:1.3rem;display:block;margin-bottom:6px;line-height:1.2}
.line p{margin:0;color:var(--chalk-dim)}
@media (max-width:640px){.line li{grid-template-columns:1fr}.line .yr{margin-bottom:8px}}

/* faq */
.faq details{border-bottom:1px solid var(--hair-ink);padding:6px 0}
.faq summary{cursor:pointer;font-family:var(--display);font-weight:700;font-size:1.2rem;padding:16px 36px 16px 0;list-style:none;position:relative;line-height:1.3}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"";position:absolute;right:6px;top:1.5em;width:10px;height:10px;border-right:2px solid var(--cedar-deep);border-bottom:2px solid var(--cedar-deep);transform:rotate(45deg);transition:transform .2s ease}
.faq details[open] summary::after{transform:rotate(-135deg)}
.faq details p{color:var(--muted);padding-bottom:12px}

/* video */
.video{display:block;position:relative;border-radius:14px;overflow:hidden;text-decoration:none}
.video img{width:100%;aspect-ratio:16/9;object-fit:cover}
.video .veil{position:absolute;inset:0;background:linear-gradient(transparent 40%,var(--scrim));display:flex;align-items:flex-end;gap:16px;padding:22px;color:var(--chalk);font-weight:700}
.video .play{width:58px;height:58px;border-radius:50%;background:var(--navy-deep);border:2px solid var(--paper);display:grid;place-items:center;flex:none}
.video .play::before{content:"";border-left:16px solid var(--paper);border-top:10px solid transparent;border-bottom:10px solid transparent;margin-left:5px}

/* sources */
.sources{list-style:none;display:grid;gap:10px;font-size:.98rem}
.sources a{color:var(--brand);font-weight:700}

/* footer */
.foot{background:var(--navy-deep);border-top:4px double var(--cedar);padding:clamp(40px,6vw,72px) 0 28px;color:var(--chalk-dim);font-size:.98rem}
.foot-grid{display:grid;grid-template-columns:minmax(0,1.3fr) repeat(3,minmax(0,1fr));gap:clamp(24px,4vw,56px)}
.foot .plate{display:inline-block;padding:10px;border-radius:14px}
.foot .plate img{width:120px;height:auto}
.foot h2{font-family:var(--sign);font-weight:400;font-size:.68rem;letter-spacing:.07em;color:var(--gold);margin-bottom:14px}
.foot ul{list-style:none;display:grid;gap:8px}
.foot a{color:var(--chalk);text-underline-offset:3px}
.foot address{font-style:normal;color:var(--chalk)}
.fine{margin-top:clamp(28px,4vw,48px);padding-top:20px;border-top:1px solid var(--hair);display:grid;gap:8px;font-size:.88rem}
.fine p{max-width:none;margin:0}
@media (max-width:860px){.foot-grid{grid-template-columns:1fr 1fr}}
@media (max-width:520px){.foot-grid{grid-template-columns:1fr}}

.cta{display:flex;flex-wrap:wrap;gap:20px 40px;align-items:center;justify-content:space-between}
.cta h2{max-width:20ch}
@media (prefers-reduced-motion:reduce){
 html{scroll-behavior:auto}
 .hero-in{animation:none}
 .shelf-row{animation:none;flex-wrap:wrap;width:auto}
 .shelf-row [aria-hidden=true]{display:none}
 .bars .bar i{transition:none}
 .rooms{transition:none}
 .btn,.grid img{transition:none}
}
"""

# ---------------------------------------------------------------- JS
JS = r"""
(function(){
var d=document,$=function(s,c){return (c||d).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
/* nav */
var bg=$('.burger'),nav=$('.nav');
if(bg){bg.addEventListener('click',function(){var o=nav.classList.toggle('open');bg.setAttribute('aria-expanded',o?'true':'false')})}
/* open sign: the lounge is open 10 AM to 10 PM every day, Eastern time */
function eastern(){try{var p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'numeric',weekday:'long',hour12:false}).formatToParts(new Date()),o={};p.forEach(function(x){o[x.type]=x.value});return{h:(+o.hour)%24,m:+o.minute,day:o.weekday}}catch(e){return null}}
function sign(){var t=eastern();if(!t)return;var mins=t.h*60+t.m,open=mins>=600&&mins<1320,msg;
 if(open){var left=1320-mins;msg=left<=60?'Open now, closes in '+left+' min':'Open now until 10 PM'}
 else{msg=mins<600?'Closed now, opens 10 AM':'Closed now, opens 10 AM tomorrow'}
 $$('[data-sign]').forEach(function(el){el.setAttribute('data-state',open?'open':'closed');$('b',el).textContent=msg});
 $$('.hours tr').forEach(function(r){r.classList.toggle('today',r.getAttribute('data-day')===t.day)})}
sign();setInterval(sign,30000);
/* panorama: drag with a mouse, swipe on touch, arrow keys when focused */
$$('.pano-track').forEach(function(tr){var down=false,sx=0,sl=0,touched=false;
 tr.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse')return;down=true;touched=true;sx=e.clientX;sl=tr.scrollLeft;tr.classList.add('grab');tr.setPointerCapture(e.pointerId)});
 tr.addEventListener('pointermove',function(e){if(down){tr.scrollLeft=sl-(e.clientX-sx)}});
 ['pointerup','pointercancel'].forEach(function(n){tr.addEventListener(n,function(){down=false;tr.classList.remove('grab')})});
 ['wheel','touchstart','keydown'].forEach(function(n){tr.addEventListener(n,function(){touched=true},{passive:true})});
 function intro(){var max=tr.scrollWidth-tr.clientWidth;if(max<=0)return;if(reduce){tr.scrollLeft=max/2;return}
  var t0=null,dur=2600,to=max*.5;function step(ts){if(touched)return;if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/dur);k=1-Math.pow(1-k,3);tr.scrollLeft=to*k;if(k<1)requestAnimationFrame(step)}requestAnimationFrame(step)}
 var im=$('img',tr);if(im.complete)intro();else im.addEventListener('load',intro)});
/* rooms */
$$('[data-rooms]').forEach(function(sec){var tabs=$$('[role=tab]',sec),panels=$$('[role=tabpanel]',sec),i=0;
 function show(n,focus){i=(n+tabs.length)%tabs.length;tabs.forEach(function(t,k){var on=k===i;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;panels[k].hidden=!on});sec.setAttribute('data-wall',tabs[i].getAttribute('data-wall'));if(focus)tabs[i].focus()}
 tabs.forEach(function(t,k){t.addEventListener('click',function(){show(k)});t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();show(i+1,true)}if(e.key==='ArrowLeft'){e.preventDefault();show(i-1,true)}})});
 $$('[data-step]',sec).forEach(function(b){b.addEventListener('click',function(){show(i+(+b.getAttribute('data-step')))})});show(0)});
/* brand finder */
var f=$('#find');if(f){var items=$$('.wall li'),none=$('.none');f.addEventListener('input',function(){var q=f.value.trim().toLowerCase(),n=0;items.forEach(function(li){var hit=li.textContent.toLowerCase().indexOf(q)>-1;li.hidden=!hit;if(hit)n++});none.hidden=n>0;if(!n)$('span',none).textContent=f.value.trim()})}
/* strength picker */
$$('[data-seg]').forEach(function(seg){var out=$('#'+seg.getAttribute('data-seg')),bs=$$('button',seg);bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});$('b',out).textContent=b.getAttribute('data-title');$('span',out).textContent=b.getAttribute('data-text')})})});
/* bars */
var bars=$('.bars');if(bars){if(!('IntersectionObserver' in window)){bars.classList.add('go')}else{new IntersectionObserver(function(es,ob){es.forEach(function(e){if(e.isIntersecting){bars.classList.add('go');ob.disconnect()}})},{threshold:.35}).observe(bars)}}
/* lightbox */
var lb=$('dialog.lb');if(lb&&lb.showModal){var shots=$$('[data-full]'),cur=0,img=$('img',lb),cap=$('p',lb);
 function open(n){cur=(n+shots.length)%shots.length;var s=shots[cur];img.src=s.getAttribute('data-full');img.alt=$('img',s).alt;cap.textContent=s.getAttribute('data-cap');if(!lb.open)lb.showModal()}
 shots.forEach(function(s,k){s.addEventListener('click',function(){open(k)})});
 $('[data-lb=prev]',lb).addEventListener('click',function(){open(cur-1)});
 $('[data-lb=next]',lb).addEventListener('click',function(){open(cur+1)});
 $('[data-lb=close]',lb).addEventListener('click',function(){lb.close()});
 lb.addEventListener('click',function(e){if(e.target===lb)lb.close()});
 lb.addEventListener('keydown',function(e){if(e.key==='ArrowRight')open(cur+1);if(e.key==='ArrowLeft')open(cur-1)})}
})();
"""

# ---------------------------------------------------------------- schema
def store_node():
    return {
        "@type": "Store",
        "@id": BASE + "#lounge",
        "name": "B&G's Cigar Lounge",
        "alternateName": "B&Gs Cigar Lounge",
        "description": "Veteran-owned cigar shop and BYOB cigar lounge in West Carrollton, Ohio, with a walk-in Spanish cedar humidor and indoor lounge seating.",
        "url": BASE,
        "telephone": "+1-937-388-8433",
        "image": [BASE + "img/humidor-panorama.jpg", BASE + "img/lounge-entry.jpg", BASE + "img/casa-de-coronas.jpg"],
        "logo": BASE + "img/logo.png",
        "address": {"@type": "PostalAddress", "streetAddress": "319 W Central Ave", "addressLocality": "West Carrollton",
                    "addressRegion": "OH", "postalCode": "45449", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": 39.6699252, "longitude": -84.2572985},
        "hasMap": "https://www.google.com/maps/search/?api=1&query=B%26G%27s+Cigar+Lounge+West+Carrollton+OH",
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "10:00", "closes": "22:00"}],
        "founder": [{"@type": "Person", "name": "Bryan Emerson"}, {"@type": "Person", "name": "Gonzo Gonzales"}],
        "areaServed": {"@type": "City", "name": "Dayton", "containedInPlace": {"@type": "State", "name": "Ohio"}},
        "smokingAllowed": True,
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                           ["Walk-in humidor", "BYOB", "Free coffee", "Cigar lockers", "TVs", "Free parking", "Wheelchair accessible"]],
        "sameAs": ["https://bgscigars.com/"] + list(SOCIAL.values()) + [YELP],
    }

def graph(slug, title, desc, crumbs=None, extra=None):
    url = BASE + ("" if slug == "index" else slug + ".html")
    g = [
        {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "B&G's Cigar Lounge",
         "publisher": {"@id": BASE + "#lounge"}, "inLanguage": "en-US"},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": html.unescape(title),
         "description": html.unescape(desc), "isPartOf": {"@id": BASE + "#website"},
         "about": {"@id": BASE + "#lounge"}, "inLanguage": "en-US",
         "primaryImageOfPage": BASE + "img/og/" + ("index" if slug == "404" else slug) + ".png"},
        store_node(),
    ]
    if crumbs:
        g[1]["breadcrumb"] = {"@id": url + "#breadcrumb"}
        g.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": crumbs, "item": url}]})
    if extra:
        g += extra
    return json.dumps({"@context": "https://schema.org", "@graph": g}, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- shell
def head(slug, title, desc, crumbs=None, extra=None, preload_img=None, og_alt=None):
    url = BASE + ("" if slug == "index" else slug + ".html")
    title_attr, desc = title.replace("'", "&#39;"), desc.replace("'", "&#39;")
    og_alt = (og_alt or title).replace("'", "&#39;")
    og = BASE + "img/og/" + ("index" if slug == "404" else slug) + ".png"
    pre = f'<link rel="preload" as="image" href="{preload_img}" fetchpriority="high">\n' if preload_img else ""
    robots = '<meta name="robots" content="noindex">\n' if False else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="{PAL['navy-deep']}">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="B&amp;G&#39;s Cigar Lounge">
<meta property="og:title" content="{title_attr}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og}">
<link rel="stylesheet" href="fonts/fonts.css">
<link rel="preload" as="font" type="font/woff2" href="fonts/besley-latin-700-normal.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="fonts/quicksand-latin-500-normal.woff2" crossorigin>
{pre}<style>{CSS}</style>
<script type="application/ld+json">
{graph(slug, title, desc, crumbs, extra)}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(slug)}
<main id="main">
"""

def header(slug):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == slug + ".html" else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<header class="top">
<div class="wrap top-in">
<a class="brandmark" href="./" aria-label="{NAME}, home">
<span class="plate"><img src="img/logo-mark.png" alt="" width="48" height="48"></span>
<span><b>{NAME}</b><small>West Carrollton, Ohio</small></span>
</a>
<nav aria-label="Main"><ul class="nav" id="nav">{items}</ul></nav>
<span class="status" data-sign><i></i><b>Open daily, 10 AM to 10 PM</b></span>
<a class="btn btn-gold btn-sm" href="tel:{PHONE_TEL}" aria-label="Call {PHONE_DISPLAY}">{ICON_PHONE}<span>{PHONE_DISPLAY}</span></a>
<button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span></button>
</div>
</header>"""

ICON_PHONE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7A2 2 0 0 1 22 16.9z"/></svg>'

def footer():
    soc = "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in SOCIAL.items())
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f"""</main>
<footer class="foot">
<div class="wrap">
<div class="foot-grid">
<div>
<span class="plate"><img src="img/logo.png" alt="{NAME}" width="661" height="775" loading="lazy"></span>
</div>
<div>
<h2>Find us</h2>
<address>319 W Central Ave<br>West Carrollton, OH 45449<br><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></address>
<p style="margin-top:12px"><a href="{DIRECTIONS}" rel="noopener">Get directions</a></p>
</div>
<div>
<h2>Hours</h2>
<p>Open every day<br>10 AM to 10 PM</p>
<p class="status" data-sign><i></i><b>Open daily, 10 AM to 10 PM</b></p>
</div>
<div>
<h2>Explore</h2>
<ul>{nav}</ul>
<h2 style="margin-top:22px">Follow</h2>
<ul>{soc}</ul>
</div>
</div>
<div class="fine">
<p>You must be 21 or older to buy tobacco products in the United States.</p>
<p>This is a concept website built by <a href="https://www.jakelabate.com/" rel="noopener">Jake Labate, SEO Consultant</a>, from publicly available information. It is not the lounge's official site. The official site is <a href="https://bgscigars.com/" rel="noopener">bgscigars.com</a>.</p>
</div>
</div>
</footer>
<script>{JS}</script>
</body>
</html>
"""

def crumbs(name):
    return f'<ol class="crumbs" aria-label="Breadcrumb"><li><a href="./">Home</a></li><li aria-current="page">{name}</li></ol>'

def pano(caption, eager=True):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f"""<figure class="pano">
<div class="pano-track" tabindex="0" role="group" aria-label="Panorama of the walk-in humidor. Drag or scroll sideways to look around.">
<img src="img/humidor-panorama.jpg" alt="Panoramic view inside the walk-in humidor at B&amp;G's Cigar Lounge: cedar shelves of open cigar boxes line every wall around a center island." width="2400" height="812" {load}>
</div>
<figcaption class="wrap"><span>{caption}</span><span>Drag to look around</span></figcaption>
</figure>"""

def visit_block(h="h2"):
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    rows = "".join(f'<tr data-day="{d}"><th scope="row">{d}</th><td>10 AM to 10 PM</td></tr>' for d in days)
    return f"""<div class="split top-align">
<div>
<address class="nap"><b>{NAME}</b>319 W Central Ave<br>West Carrollton, OH 45449<br><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></address>
<p class="status" data-sign style="margin-top:18px"><i></i><b>Open daily, 10 AM to 10 PM</b></p>
<table class="hours" style="margin-top:14px"><caption class="sign" style="text-align:left;padding-bottom:8px;color:var(--gold)">Hours, Eastern time</caption><tbody>{rows}</tbody></table>
<div class="acts"><a class="btn btn-gold" href="{DIRECTIONS}" rel="noopener">Get directions</a><a class="btn btn-line" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div>
<div><iframe class="map" width="600" height="460" title="Map showing B&amp;G's Cigar Lounge at 319 W Central Ave, West Carrollton, Ohio" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div>"""

def img(name, alt, w=1800, h=1012, lazy=True, cls=""):
    l = ' loading="lazy"' if lazy else ""
    c = f' class="{cls}"' if cls else ""
    return f'<img src="img/{name}-900.jpg" srcset="img/{name}-900.jpg 900w, img/{name}.jpg {w}w" sizes="(max-width: 860px) 100vw, 60vw" alt="{alt}" width="{w}" height="{h}"{l}{c}>'

ALT = {
    "humidor-shelves": ("Humidor shelves at B&amp;G's stacked floor to ceiling with open boxes of cigars.", 1600, 1200),
    "casa-de-coronas": ("Casa de Coronas lounge at B&amp;G's: guests in leather chairs under string lights, with TVs on amber walls.", 1800, 1008),
    "lounge-entry": ("View into the phase two lounge: tables with wooden chairs, club chairs, retail shelves, and the humidor door at the back.", 1800, 1012),
    "lounge-leather-corner": ("Leather sofa and club chairs around a stone-top coffee table beside a large window.", 1800, 1012),
    "lounge-green-room": ("Room with green walls, a long light-wood table with red-cushioned chairs, and a wall-mounted TV.", 1800, 1012),
    "lounge-coffee-lockers": ("Table with red chairs beside a wall of wooden cigar lockers and a coffee station; a TV above reads Upcoming Events, B &amp; G Cigar Lounge.", 1800, 1012),
    "lounge-counter": ("Wood-fronted sales counter against navy walls, with drink coolers and club chairs nearby.", 1800, 1012),
    "lounge-floor": ("Open lounge floor with club chairs, a coffee table, retail shelving, and the entrance door.", 1800, 1012),
}
def pic(name, lazy=True):
    a, w, h = ALT[name]
    return img(name, a, w, h, lazy)

# ---------------------------------------------------------------- pages
def page_index():
    title = "B&amp;G's Cigar Lounge | Cigar Shop &amp; Lounge, West Carrollton OH"
    desc = "Veteran-owned cigar shop and BYOB lounge in West Carrollton, near Dayton. Walk-in Spanish cedar humidor with 1,000+ cigars. Open daily, 10 AM to 10 PM."
    rooms = [
        ("cedar", "Humidor", "humidor-shelves", "The humidor",
         "A self-contained, 384 square foot room lined in Spanish cedar and kept climate and humidity controlled. The lounge says it now holds more than 1,000 cigars.",
         '<a class="tlink" href="humidor.html">See what\'s on the shelves</a>'),
        ("amber", "Casa de Coronas", "casa-de-coronas", "Casa de Coronas",
         "The first lounge, opened with the humidor in 2020. The name translates to house of crowns. Leather seating, big-screen TVs, and tables for dominoes and cards.",
         '<a class="tlink" href="lounge.html">Tour the lounge</a>'),
        ("slate", "Main floor", "lounge-floor", "The main floor",
         "Part of the phase two expansion: navy walls, club chairs, the sales counter, and shelves of accessories, with the humidor door a few steps away.",
         '<a class="tlink" href="lounge.html">Tour the lounge</a>'),
        ("slate", "Coffee and lockers", "lounge-coffee-lockers", "Coffee and lockers",
         "A coffee station, a wall of wooden cigar lockers, and a screen that lists upcoming events. Coffee is free.",
         '<a class="tlink" href="events.html">See how events work</a>'),
        ("green", "Long table", "lounge-green-room", "The long table",
         "A room with green walls and one long table, built for a group that wants to sit together.",
         '<a class="tlink" href="lounge.html">Tour the lounge</a>'),
        ("amber", "Window seats", "lounge-leather-corner", "The window seats",
         "A leather sofa and club chairs around a coffee table, next to a window and under a TV.",
         '<a class="tlink" href="visit.html">Plan a visit</a>'),
    ]
    tabs = "".join(f'<button role="tab" id="rt{i}" aria-controls="rp{i}" data-wall="{w}" aria-selected="{"true" if i==0 else "false"}">{t}</button>'
                   for i, (w, t, *_ ) in enumerate(rooms))
    panels = "".join(f"""<article class="room" role="tabpanel" id="rp{i}" aria-labelledby="rt{i}"{"" if i==0 else " hidden"}>
{pic(p)}
<div><span class="step sign">Stop {i+1} of {len(rooms)}</span><h3>{h}</h3><p>{txt}</p><p>{link}</p>
<div class="room-nav"><button data-step="-1">Back</button><button data-step="1">Next stop</button></div></div>
</article>""" for i, (w, t, p, h, txt, link) in enumerate(rooms))
    row1 = "".join(f"<span>{b}</span>" for b in BRANDS[:11])
    row2 = "".join(f"<span>{b}</span>" for b in BRANDS[11:])
    def dup(r): return r + r.replace("<span>", '<span aria-hidden="true">')
    body = f"""
<section class="hero">
<div class="wrap hero-grid hero-in">
<div>
<h1><span class="who">{NAME}, West Carrollton, Ohio</span><span class="say">A home away from home, with a thousand cigars in the next room.</span></h1>
<p class="lede">B&amp;G's Cigar Lounge is a veteran-owned cigar shop and lounge at 319 W Central Ave in West Carrollton, minutes from downtown Dayton. Pick a cigar from the walk-in humidor, bring your own bottle, and take a leather chair for as long as you like.</p>
</div>
<aside class="doorcard" aria-label="Hours and location">
<img src="img/logo.png" alt="{NAME}" width="661" height="775">
<dl>
<div><dt>Hours</dt><dd>Open every day, 10 AM to 10 PM</dd></div>
<div><dt>Address</dt><dd>319 W Central Ave, West Carrollton, OH 45449</dd></div>
</dl>
<div class="acts"><a class="btn btn-blue" href="{DIRECTIONS}" rel="noopener">Get directions</a><a class="btn btn-line-ink" href="tel:{PHONE_TEL}">Call</a></div>
</aside>
</div>
</section>
{pano("The walk-in humidor: 384 square feet, lined in Spanish cedar.")}

<section class="sec on-ash">
<div class="wrap">
<div class="sec-head"><h2>Good to know before you come</h2></div>
<dl class="know">
<div><dt>Bring your own bottle</dt><dd>B&amp;G's is BYOB. Bring the drink you want to pair with your cigar.</dd></div>
<div><dt>Coffee is on the house</dt><dd>There is a free coffee station, and non-alcoholic drinks are available on site.</dd></div>
<div><dt>Walk right in</dt><dd>No reservation needed. The doors are open 10 AM to 10 PM, seven days a week.</dd></div>
<div><dt>Room to settle in</dt><dd>Leather chairs, TVs for the game, and tables for dominoes and cards in an 8,000 square foot building.</dd></div>
<div><dt>Easy to reach</dt><dd>Free lot and street parking, everything on one floor, and wheelchair accessible.</dd></div>
<div><dt>Veteran owned</dt><dd>Opened in 2020 by Bryan Emerson and Gonzo Gonzales, both retired from the U.S. Air Force.</dd></div>
</dl>
</div>
</section>

<section class="sec rooms" data-rooms data-wall="cedar" aria-labelledby="walk">
<div class="wrap">
<div class="sec-head"><h2 id="walk">Walk the building</h2><p>Six stops, from the humidor to the window seats. The wall color changes when the room does.</p></div>
<div class="room-tabs" role="tablist" aria-label="Rooms">{tabs}</div>
{panels}
</div>
</section>

<section class="sec on-light" aria-labelledby="makers">
<div class="wrap"><div class="sec-head"><h2 id="makers">On the shelves</h2><p>Makers the lounge features on its own humidor page. Stock moves, so call if you are after one cigar in particular.</p></div></div>
<div class="shelf"><div class="shelf-row">{dup(row1)}</div></div>
<div class="shelf"><div class="shelf-row rev">{dup(row2)}</div></div>
<div class="wrap" style="margin-top:28px"><a class="btn btn-blue" href="humidor.html">Browse the humidor</a></div>
</section>

<section class="sec" aria-labelledby="story">
<div class="wrap split">
<div>
<h2 id="story">Two retired airmen and a former sports bar</h2>
<p style="margin-top:20px">Bryan Emerson and Gonzo Gonzales met in 2003 while stationed in Korea. After Air Force careers of 22 and 20 years, they turned the old Zippers Sports Bar on West Central Avenue into the lounge they wanted to sit in themselves.</p>
<p><a class="tlink" href="story.html">Read how B&amp;G's got built</a></p>
</div>
<blockquote class="pull"><p style="margin:0">&ldquo;In a lot of ways, it is an equalizer.&rdquo;</p><footer class="dim">Bryan Emerson, co-owner, on cigars, to the <a href="{SRC_DDN}" rel="noopener">Dayton Daily News</a></footer></blockquote>
</div>
</section>

<section class="sec on-slate" aria-labelledby="ev">
<div class="wrap split top-align">
<div>
<h2 id="ev">Brand nights and monthly events</h2>
<p style="margin-top:20px">B&amp;G's describes its calendar as weekly deals and monthly cigar events. When a cigar maker sends a rep, expect event-only deals and a full lounge.</p>
<p><a class="tlink" href="events.html">How events work at B&amp;G's</a></p>
</div>
<ul class="rows">
<li><span class="when">Fri, Oct 9, 2026</span><div><b>Rocky Patel night</b><p>5 PM to 9 PM, listed on Rocky Patel's event calendar.</p></div></li>
<li><span class="when">Fri, Mar 6, 2026</span><div><b>Drew Estate night</b><p>5 PM to 8 PM, hosted by Drew Estate territory manager Rex Mercer.</p></div></li>
</ul>
</div>
</section>

<section class="sec" aria-labelledby="say">
<div class="wrap voices">
<div>
<h2 id="say" class="sign" style="color:var(--gold);margin-bottom:18px">What visitors report</h2>
<p class="score">4.9<small>stars on Google, from more than 390 reviews</small></p>
<p class="dim" style="margin-top:18px">Yelp shows 5.0 from 17 reviews. Counts as listed in December 2026. Read them on <a class="tlink" href="{GOOGLE_LISTING}" rel="noopener">Google</a> or <a class="tlink" href="{YELP}" rel="noopener">Yelp</a>.</p>
</div>
<ul class="ticks" style="grid-template-columns:1fr;align-content:start">
<li><b>Greeted at the door</b><span>Yelp reviewers describe being welcomed by name and walked through the humidor in person.</span></li>
<li><b>Staff who know the stock</b><span>Reviews credit the people behind the counter with knowing their inventory and suggesting what to try.</span></li>
<li><b>Regulars set the tone</b><span>Visitors say the patrons are as welcoming as the staff, with plenty of seats and TVs throughout.</span></li>
</ul>
</div>
</section>

<section class="sec on-deep" aria-labelledby="visit">
<div class="wrap">
<div class="sec-head"><h2 id="visit">Come by</h2><p>West Carrollton sits in the middle of the Greater Dayton area: minutes from downtown Dayton, the Dayton Mall, and Cox Arboretum.</p></div>
{visit_block()}
</div>
</section>
"""
    return "index", title, desc, None, None, "img/humidor-panorama.jpg", body

def page_humidor():
    title = "Walk-In Humidor &amp; Cigar Selection | B&amp;G's Cigar Lounge"
    desc = "Inside the 384 square foot Spanish cedar humidor at B&amp;G's Cigar Lounge in West Carrollton, Ohio: more than 1,000 cigars and the makers on the shelves."
    wall = "".join(f"<li>{b}</li>" for b in BRANDS)
    body = f"""
<section class="phero">
<div class="wrap hero-in">
{crumbs("Humidor")}
<h1>The walk-in humidor at B&amp;G's Cigar Lounge</h1>
<p class="lede">A self-contained, 384 square foot room lined in Spanish cedar, climate and humidity controlled, holding more than 1,000 cigars. When it opened in 2020, co-owner Bryan Emerson called it the largest walk-in humidor in Dayton.</p>
</div>
</section>
{pano("Every wall is shelving. So is the island in the middle.")}

<section class="sec on-light" aria-labelledby="grow">
<div class="wrap split top-align">
<div>
<h2 id="grow">How the shelves have filled</h2>
<p class="dim" style="margin-top:18px">The count has climbed since opening week. These are the figures the lounge and local press have published along the way.</p>
</div>
<ol class="bars">
<li><div>Opening week, February 2020<small>Reported by Dayton937</small></div><span class="bar"><i style="--w:66%"></i></span><b>700+</b></li>
<li><div>February 2020<small>Reported by the Dayton Daily News</small></div><span class="bar"><i style="--w:71%"></i></span><b>750</b></li>
<li><div>During the phase two build<small>The lounge's Yelp description</small></div><span class="bar"><i style="--w:76%"></i></span><b>800+</b></li>
<li><div>Today<small>The lounge's own website</small></div><span class="bar"><i style="--w:95%"></i></span><b>1,000+</b></li>
</ol>
</div>
</section>

<section class="sec on-ash" aria-labelledby="makers">
<div class="wrap">
<div class="sec-head"><h2 id="makers">Makers on the shelves</h2><p>These {len(BRANDS)} makers appear on the lounge's own humidor page. Stock changes, and the lounge also hosts brand nights for makers such as Rocky Patel, so call <a class="tlink" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> to check on a specific cigar.</p></div>
<div class="find"><label for="find">Find a maker</label><input id="find" type="search" placeholder="Try Oliva or Perdomo" autocomplete="off"></div>
<ul class="wall">{wall}</ul>
<p class="none" hidden role="status">No maker matching &ldquo;<span></span>&rdquo; is on this list. Call the lounge to ask what's in stock.</p>
</div>
</section>

<section class="sec on-cedar" aria-labelledby="pick">
<div class="wrap split top-align">
<div>
<h2 id="pick" style="color:var(--paper)">Not sure what to pick?</h2>
<p style="margin-top:18px">You don't need to arrive knowing what you want. The staff will walk you through the room. Gonzo Gonzales has said the right cigar depends on your palate, which can shift with your last meal and even how hydrated you are, so tell them what you've eaten and what you're drinking.</p>
<p>Start with how strong you want it:</p>
</div>
<div>
<div class="seg" data-seg="strength" role="group" aria-label="Cigar strength">
<button aria-pressed="true" data-title="Mild" data-text="Lighter and smoother. A common place to start, and an easy match for a morning coffee.">Mild</button>
<button aria-pressed="false" data-title="Medium" data-text="More body and a little spice without the punch. The middle ground many regulars settle into.">Medium</button>
<button aria-pressed="false" data-title="Full" data-text="Rich, heavy, and strong. Best after a meal, and worth taking slowly.">Full</button>
</div>
<p class="strength" id="strength" aria-live="polite"><b>Mild</b><span>Lighter and smoother. A common place to start, and an easy match for a morning coffee.</span></p>
</div>
</div>
</section>

<section class="sec" aria-labelledby="more">
<div class="wrap split">
{pic("humidor-shelves")}
<div>
<h2 id="more">More than cigars</h2>
<p style="margin-top:18px">The shop side of B&amp;G's also sells cutters, lighters, and home humidors, and offers gift certificates.</p>
<p>Buy a cigar to take home, or carry it a few steps into the lounge and light it there.</p>
<div class="acts"><a class="btn btn-gold" href="lounge.html">See the lounge</a><a class="btn btn-line" href="visit.html">Hours and directions</a></div>
</div>
</div>
</section>
"""
    return "humidor", title, desc, "Humidor", None, "img/humidor-panorama.jpg", body

def page_lounge():
    title = "Inside the Lounge: Rooms &amp; Amenities | B&amp;G's Cigar Lounge"
    desc = "Tour B&amp;G's Cigar Lounge in West Carrollton, Ohio: Casa de Coronas, the phase two rooms, lockers, free coffee, TVs, and a BYOB policy."
    shots = [
        ("lounge-entry", "wide", "Looking in from the entry, with the humidor door at the back"),
        ("lounge-counter", "", "The sales counter"),
        ("lounge-floor", "half", "Club chairs on the main floor"),
        ("lounge-coffee-lockers", "half", "Coffee station, lockers, and the events screen"),
        ("lounge-green-room", "", "The long table in the green-walled room"),
        ("lounge-leather-corner", "wide", "Leather seating by the window"),
    ]
    grid = "".join(f'<li class="{c}"><button data-full="img/{n}.jpg" data-cap="{cap}" aria-label="Enlarge photo: {cap}">{pic(n)}<span class="cap">{cap}</span></button></li>'
                   for n, c, cap in shots)
    body = f"""
<section class="phero">
<div class="wrap hero-in">
{crumbs("Lounge")}
<h1>Inside the lounge at B&amp;G's Cigar Lounge</h1>
<p class="lede">B&amp;G's calls itself a warm home away from home where you can enjoy a cigar without having to endure the weather. Here is what that looks like, room by room.</p>
</div>
</section>

<section class="sec on-cedar" style="background:var(--amber)" aria-labelledby="casa">
<div class="wrap split">
{pic("casa-de-coronas", lazy=False)}
<div>
<h2 id="casa" style="color:var(--paper)">Casa de Coronas</h2>
<p style="margin-top:18px">The first lounge, opened alongside the humidor in February 2020. The name translates to house of crowns.</p>
<p>At opening it measured 1,200 square feet, with big-screen TVs, lounge-style leather seating, and tables set up for dominoes and card games.</p>
</div>
</div>
</section>

<section class="sec" aria-labelledby="two">
<div class="wrap">
<div class="sec-head"><h2 id="two">Phase two</h2><p>The building is 8,000 square feet, and the owners planned from day one to grow into it. The phase two rooms added navy walls, a wood-fronted counter, a coffee station, cigar lockers, and more places to sit. Select a photo to enlarge it.</p></div>
<ul class="grid">{grid}</ul>
</div>
</section>

<section class="sec on-light" aria-labelledby="am">
<div class="wrap">
<div class="sec-head"><h2 id="am">What's here</h2></div>
<ul class="ticks">
<li><b>BYOB</b><span>Bring your own bottle to pair with your cigar.</span></li>
<li><b>Free coffee</b><span>A coffee station in the phase two room, plus non-alcoholic drinks on site.</span></li>
<li><b>TVs throughout</b><span>Big screens for the game in more than one room.</span></li>
<li><b>Leather seating</b><span>Sofas and club chairs, along with tables and chairs for groups.</span></li>
<li><b>Dominoes and cards</b><span>Tables set up for a game while you smoke.</span></li>
<li><b>Cigar lockers</b><span>Wooden lockers on site. Ask at the counter about terms.</span></li>
<li><b>Indoor and outdoor seating</b><span>The lounge lists both indoor and outdoor areas.</span></li>
<li><b>Free parking</b><span>A free lot and free street parking.</span></li>
<li><b>One floor</b><span>Everything is on a single level and wheelchair accessible.</span></li>
<li><b>Wi-Fi</b><span>Listed among the lounge's amenities.</span></li>
</ul>
</div>
</section>

<section class="sec on-slate" aria-labelledby="air">
<div class="wrap split top-align">
<div>
<h2 id="air">Built to move smoke</h2>
<p style="margin-top:18px">A cigar lounge needs far more exhaust and fresh air than an ordinary shop. During the build, Envisage Architecture coordinated mechanical and structural engineers to handle the ventilation and to open up the floor by removing columns.</p>
<p>The rooftop equipment that does the work sits behind a screen, added so it would not be an eyesore from the street. You can see the exposed ductwork overhead in the phase two rooms.</p>
</div>
<div>
<h2>Lockers and membership</h2>
<p style="margin-top:18px">When B&amp;G's opened, the owners said they planned to offer memberships that come with a locker and 24-hour access to the lounge. The lockers are in place today.</p>
<p>Membership terms are not published online. Ask at the counter or call <a class="tlink" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
</div>
</div>
</section>

<section class="sec on-deep">
<div class="wrap cta"><h2>Pick a cigar first, then pick a chair.</h2><div class="acts" style="margin:0"><a class="btn btn-gold" href="humidor.html">Browse the humidor</a><a class="btn btn-line" href="visit.html">Plan a visit</a></div></div>
</section>

<dialog class="lb" aria-label="Photo viewer"><img src="img/lounge-entry-900.jpg" alt="" width="1800" height="1012"><div class="lb-bar"><p></p><button data-lb="prev">Back</button><button data-lb="next">Next</button><button data-lb="close">Close</button></div></dialog>
"""
    return "lounge", title, desc, "Lounge", None, None, body

def page_events():
    title = "Cigar Events &amp; Brand Nights | B&amp;G's Cigar Lounge"
    desc = "How events work at B&amp;G's Cigar Lounge in West Carrollton, Ohio: monthly cigar events, weekly deals, and brand nights with makers like Drew Estate."
    body = f"""
<section class="phero">
<div class="wrap hero-in">
{crumbs("Events")}
<h1>Events at B&amp;G's Cigar Lounge</h1>
<p class="lede">B&amp;G's runs weekly deals and monthly cigar events. The biggest nights are brand nights, when a cigar maker sends a rep to the lounge.</p>
</div>
</section>

<section class="sec on-light" aria-labelledby="bn">
<div class="wrap split top-align">
<div>
<h2 id="bn">What a brand night is</h2>
<p style="margin-top:18px">A rep from the maker sets up in the lounge for the evening. Drew Estate's listing for its March 2026 night at B&amp;G's promised event-only deals and exclusive swag, plus time in the lounge with other smokers.</p>
<p>The brand nights on record at B&amp;G's have all been Friday evenings starting at 5 PM. The lounge is BYOB on event nights like any other.</p>
</div>
<div>
<h2>On record</h2>
<ul class="rows" style="margin-top:18px">
<li><span class="when">Fri, Oct 9, 2026</span><div><b>Rocky Patel night</b><p>5 PM to 9 PM. Listed on <a class="tlink" href="{SRC_RP}" rel="noopener">Rocky Patel's event calendar</a>.</p></div></li>
<li><span class="when">Fri, Mar 6, 2026</span><div><b>Drew Estate night</b><p>5 PM to 8 PM, hosted by territory manager Rex Mercer. Listed by <a class="tlink" href="{SRC_DREW}" rel="noopener">Drew Estate</a>.</p></div></li>
<li><span class="when">Fri, Feb 7, 2020</span><div><b>Grand opening</b><p>5 PM to 9 PM on Super Bowl weekend, marking the opening of the humidor and Casa de Coronas.</p></div></li>
</ul>
</div>
</div>
</section>

<section class="sec" aria-labelledby="next">
<div class="wrap split">
<a class="video" href="{VIDEO}" rel="noopener" aria-label="Watch the Upcoming events video from B&amp;G's Cigar Lounge on YouTube">
<img src="img/events-video-poster.jpg" alt="Two bearded men in B&amp;G's Cigar Lounge shirts sit in club chairs holding mugs, from the lounge's Upcoming events video." width="1280" height="720" loading="lazy">
<span class="veil"><span class="play"></span><span>Watch &ldquo;Upcoming events&rdquo; on the lounge's YouTube channel</span></span>
</a>
<div>
<h2 id="next">Where to find the next one</h2>
<p style="margin-top:18px">B&amp;G's announces events on its own channels, and on a screen inside the lounge.</p>
<ul class="ticks" style="grid-template-columns:1fr">
<li><b><a class="tlink" href="{SOCIAL['Facebook']}" rel="noopener">Facebook</a></b><span>The lounge's main page for announcements.</span></li>
<li><b><a class="tlink" href="{SOCIAL['Instagram']}" rel="noopener">Instagram</a></b><span>@bgscigars</span></li>
<li><b><a class="tlink" href="{SOCIAL['YouTube']}" rel="noopener">YouTube</a></b><span>Home of the Upcoming events video.</span></li>
<li><b><a class="tlink" href="https://bgscigars.com/calendar" rel="noopener">The lounge's calendar</a></b><span>On its official site, bgscigars.com.</span></li>
<li><b>The events screen</b><span>Next to the coffee station, if you are already in a chair.</span></li>
</ul>
</div>
</div>
</section>

<section class="sec on-green" aria-labelledby="plans">
<div class="wrap split top-align">
<div><h2 id="plans" style="color:var(--paper)">Tastings and pairings</h2></div>
<div><p>Cigar tastings and bourbon pairings were part of the plan from opening week, and the lounge has kept a regular calendar since. To ask about hosting something of your own, call <a class="tlink" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
<div class="acts"><a class="btn btn-gold" href="visit.html">Hours and directions</a></div></div>
</div>
</section>
"""
    return "events", title, desc, "Events", None, None, body

def page_story():
    title = "Our Story: Two Retired Airmen | B&amp;G's Cigar Lounge"
    desc = "How Air Force retirees Bryan Emerson and Gonzo Gonzales turned a former West Carrollton sports bar into B&amp;G's Cigar Lounge, opened February 2020."
    body = f"""
<section class="phero">
<div class="wrap hero-in">
{crumbs("Story")}
<h1>The story of B&amp;G's Cigar Lounge</h1>
<p class="lede">Two retired airmen, a former sports bar, and a plan to build the Dayton area a proper place to sit down with a cigar.</p>
</div>
</section>

<section class="sec on-light" aria-labelledby="bg">
<div class="wrap split top-align">
<div>
<h2 id="bg">Bryan and Gonzo</h2>
<p style="margin-top:18px">B&amp;G's is owned by Bryan Emerson and Gonzo Gonzales. Emerson, a Michigan native, retired from the U.S. Air Force as a master sergeant after 22 years. Gonzales, a Texas native, retired as a tech sergeant after 20. They met in 2003 while both were stationed in Korea.</p>
<p>They started on cigars the way plenty of people do, with inexpensive gas-station brands, and worked their way up to premium ones. Emerson went on to spend three years behind the counter at The Stogie Smoke Stop in Huber Heights before opening a place of his own.</p>
</div>
<div>
<blockquote class="pull"><p style="margin:0">&ldquo;grab a quality stick and enjoy it in the lounge&rdquo;</p><footer class="dim">Gonzo Gonzales, on what the business is for, to <a class="tlink" href="{SRC_937}" rel="noopener">Dayton937</a></footer></blockquote>
<p style="margin-top:28px">Emerson's view is that a cigar levels a room. Job titles and backgrounds stop mattering once everyone is sitting down with one.</p>
</div>
</div>
</section>

<section class="sec" aria-labelledby="tl">
<div class="wrap">
<div class="sec-head"><h2 id="tl">How it got built</h2></div>
<ol class="line">
<li><span class="yr">2003</span><div><b>Two airmen meet in Korea</b><p>Emerson and Gonzales are both stationed there with the Air Force.</p></div></li>
<li><span class="yr">Mid-2018</span><div><b>The idea takes shape</b><p>The pair begin planning an upscale lounge. They look at locations around Ohio and in neighboring states.</p></div></li>
<li><span class="yr">The site</span><div><b>319 W Central Ave</b><p>They settle on the former Zippers Sports Bar in West Carrollton. Emerson cited the parking, the square footage, and how close it sits to the interstate, downtown Dayton, and Miamisburg.</p></div></li>
<li><span class="yr">The build</span><div><b>Engineering for smoke</b><p>Envisage Architecture helps secure the building permit, coordinating engineers on exhaust and fresh air and on removing columns to open the floor.</p></div></li>
<li><span class="yr">July 2019</span><div><b>Cleared to occupy</b><p>The occupancy permit comes through.</p></div></li>
<li><span class="yr">Feb 7, 2020</span><div><b>Grand opening</b><p>On Super Bowl weekend, phase one opens: the walk-in humidor and the first lounge, Casa de Coronas.</p></div></li>
<li><span class="yr">Phase two</span><div><b>Growing into the building</b><p>The lounge expands into more of its 8,000 square feet, adding seating areas, a coffee station, and cigar lockers. The humidor passes 800 cigars, then 1,000.</p></div></li>
<li><span class="yr">2026</span><div><b>A regular stop for cigar makers</b><p>Drew Estate and Rocky Patel both list brand nights at B&amp;G's.</p></div></li>
</ol>
</div>
</section>

<section class="sec on-slate" aria-labelledby="why">
<div class="wrap split">
{pic("lounge-floor")}
<div>
<h2 id="why">Supporters on the wall</h2>
<p style="margin-top:18px">B&amp;G's opened with a contributor program for people who wanted to back the build. Depending on the level, supporters received smoking jackets or vests, special tumblers, and their names on the lounge's wall of heroes.</p>
<p>The lounge is listed as veteran owned, and its own description of the place has stayed the same since day one: a home away from home.</p>
<div class="acts"><a class="btn btn-gold" href="lounge.html">Tour the lounge</a><a class="btn btn-line" href="visit.html">Plan a visit</a></div>
</div>
</div>
</section>

<section class="sec on-ash" aria-labelledby="src">
<div class="wrap">
<div class="sec-head"><h2 id="src" style="font-size:1.6rem">Where this account comes from</h2><p>The history on this page is drawn from local reporting and project records.</p></div>
<ul class="sources">
<li><a href="{SRC_DDN}" rel="noopener">Dayton Daily News: Retired airmen open cigar lounge with Dayton's largest walk-in humidor</a></li>
<li><a href="{SRC_937}" rel="noopener">Dayton937: Grand Opening of B&amp;G's Cigar Lounge</a></li>
<li><a href="{SRC_ENV}" rel="noopener">Envisage Architecture: B&amp;G's Cigar Lounge project</a></li>
<li><a href="https://bgscigars.com/" rel="noopener">B&amp;G's Cigar Lounge official site</a></li>
</ul>
</div>
</section>
"""
    return "story", title, desc, "Story", None, None, body

FAQ = [
    ("What are the hours at B&amp;G's Cigar Lounge?", "B&amp;G's is open every day from 10 AM to 10 PM."),
    ("Do I need a membership or a reservation?", "No. The lounge is walk-in friendly. Buy a cigar from the humidor and take a seat."),
    ("Can I bring my own drinks?", "Yes. B&amp;G's is BYOB, so you can bring a bottle to pair with your cigar. Free coffee and non-alcoholic drinks are available on site."),
    ("Is there food?", "B&amp;G's does not run a kitchen. Some listings mention light snacks, so call ahead if you are planning a meal around your visit."),
    ("I'm new to cigars. Will someone help me choose?", "Yes. Visitors regularly describe getting a personal tour of the humidor, and the staff will ask what you like and suggest where to start."),
    ("Is there parking?", "Yes. There is a free lot and free street parking, and the lounge is on a single floor with wheelchair access."),
    ("How old do I have to be?", "You must be 21 or older to buy tobacco products in the United States."),
    ("Are there lockers?", "Yes, there are cigar lockers on site. Membership terms are not published online, so ask at the counter or call (937) 388-8433."),
]

def page_visit():
    title = "Hours, Directions &amp; FAQ | B&amp;G's Cigar Lounge"
    desc = "Visit B&amp;G's Cigar Lounge at 319 W Central Ave, West Carrollton, OH 45449. Open daily 10 AM to 10 PM. Free parking, BYOB, walk-ins welcome."
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    extra = [{"@type": "FAQPage", "@id": BASE + "visit.html#faq", "mainEntity": [
        {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in FAQ]}]
    body = f"""
<section class="phero">
<div class="wrap hero-in">
{crumbs("Visit")}
<h1>Visit B&amp;G's Cigar Lounge</h1>
<p class="lede">319 W Central Ave in West Carrollton, Ohio. Open every day from 10 AM to 10 PM, with free parking out front.</p>
</div>
</section>

<section class="sec on-deep">
<div class="wrap">{visit_block()}</div>
</section>

<section class="sec on-slate" aria-labelledby="near">
<div class="wrap split top-align">
<div>
<h2 id="near">Getting here</h2>
<p style="margin-top:18px">West Carrollton is centrally located in the Greater Dayton area. The lounge is close to the interstate and to Miamisburg, and minutes from downtown Dayton, the Dayton Mall, and Cox Arboretum.</p>
<p>Park in the free lot or on the street. The entrance and every room are on one level.</p>
</div>
<div>
<h2>After a round</h2>
<p style="margin-top:18px">Three golf courses sit within a 10 mile drive, which makes B&amp;G's an easy stop on the way home.</p>
<ul class="ticks" style="grid-template-columns:1fr">
<li><b>Mound Golf Course</b><span>Miamisburg</span></li>
<li><b>PipeStone Golf Club</b><span>Miamisburg</span></li>
<li><b>Yankee Trace Golf Club</b><span>Centerville</span></li>
</ul>
</div>
</div>
</section>

<section class="sec on-light" aria-labelledby="faq">
<div class="wrap split top-align">
<div><h2 id="faq">Questions before a first visit</h2><p class="dim" style="margin-top:18px">Anything else, call <a class="tlink" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p></div>
<div class="faq">{faq}</div>
</div>
</section>

<section class="sec" aria-labelledby="soc">
<div class="wrap cta"><h2 id="soc">Keep up with the lounge</h2>
<div class="acts" style="margin:0">{"".join(f'<a class="btn btn-line" href="{u}" rel="noopener">{n}</a>' for n,u in SOCIAL.items())}</div></div>
</section>
"""
    return "visit", title, desc, "Visit", extra, None, body

def page_404():
    title = "Page Not Found | B&amp;G's Cigar Lounge"
    desc = "That page is not here. Head back to the B&amp;G's Cigar Lounge home page for hours, directions, the humidor, and the lounge."
    body = f"""
<section class="phero" style="min-height:52vh">
<div class="wrap">
<h1>That page has gone up in smoke</h1>
<p class="lede">The address you followed doesn't match a page on this site. The lounge is still right where it was: 319 W Central Ave, West Carrollton.</p>
<div class="acts"><a class="btn btn-gold" href="./">Go to the home page</a><a class="btn btn-line" href="visit.html">Hours and directions</a></div>
</div>
</section>
"""
    return "404", title, desc, None, None, None, body

OG_ALT = {
    "index": "B&amp;G's Cigar Lounge: cigar shop and lounge in West Carrollton, Ohio",
    "humidor": "The walk-in humidor and cigar selection at B&amp;G's Cigar Lounge",
    "lounge": "Rooms and amenities inside B&amp;G's Cigar Lounge",
    "events": "Cigar events and brand nights at B&amp;G's Cigar Lounge",
    "story": "The story of B&amp;G's Cigar Lounge and its two retired airmen",
    "visit": "Hours, directions, and FAQ for B&amp;G's Cigar Lounge",
    "404": "Page not found on the B&amp;G's Cigar Lounge site",
}

def main():
    for fn in (page_index, page_humidor, page_lounge, page_events, page_story, page_visit, page_404):
        slug, title, desc, cr, extra, pre, body = fn()
        doc = head(slug, title, desc, cr, extra, pre, OG_ALT[slug]) + body + footer()
        assert "—" not in doc and "–" not in doc, f"dash in {slug}"
        with open(os.path.join(SITE, slug + ".html"), "w", encoding="utf-8") as f:
            f.write(doc)
        print(f"{slug}.html  title {len(html.unescape(title))}  desc {len(html.unescape(desc))}  {len(doc)//1024} KB")
    open(os.path.join(SITE, "CNAME"), "w").write("b-and-g.jakelabate.com\n")
    open(os.path.join(SITE, ".nojekyll"), "w").write("")

if __name__ == "__main__":
    main()

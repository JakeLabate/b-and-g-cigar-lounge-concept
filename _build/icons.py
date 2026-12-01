#!/usr/bin/env python3
"""Favicon, touch icon, and Open Graph images for the B&G's Cigar Lounge concept site."""
import os, sys
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mark = Image.open(os.path.join(ROOT, "img", "bg-mark-360.png")).convert("RGBA")

def icon(size):
    bg = Image.new("RGBA", (size, size), (238, 220, 192, 255))
    m = mark.copy(); m.thumbnail((int(size * .8), int(size * .8)), Image.LANCZOS)
    bg.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2))
    return bg.convert("RGB")

icon(180).save(os.path.join(ROOT, "apple-touch-icon.png"), optimize=True)
icon(192).save(os.path.join(ROOT, "img", "icon-192.png"), optimize=True)
icon(96).save(os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])

OG = {
    "index": "Bring a bottle. B&amp;G's has the cigars.",
    "humidor": "The walk-in humidor: 1,000+ cigars in Spanish cedar",
    "lounge": "Inside the lounge, room by room",
    "events": "Brand nights and monthly cigar events",
    "story": "Two retired airmen and a former sports bar",
    "visit": "Open every day, 10 AM to 10 PM",
    "404": "That page went up in smoke",
}
TPL = """<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="/assets/site.css">
<style>html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}
body{{background:#dfc097 url(/img/cedar-grain.webp);background-size:512px;display:grid;grid-template-rows:1fr auto;font-family:"Libre Franklin"}}
.t{{padding:64px 72px 0;display:grid;grid-template-columns:150px 1fr;gap:44px;align-items:start}}
.t img{{width:150px}} .t div{{min-width:0}}
h1{{font-family:"Rozha One";font-size:{fs}px;line-height:.98;color:#0e47a1;margin:0 0 26px;letter-spacing:-.012em;text-wrap:balance}}
p{{font-size:28px;font-weight:600;color:#121b33;margin:0;max-width:none}}
.c{{padding:0 0 70px 72px}} .cigar{{--h:74px}} .cigar__ember{{animation:none}}</style></head><body>
<div class="t"><img src="/img/bg-mark-360.png"><div><h1>{title}</h1><p>B&amp;G's Cigar Lounge, 319 W Central Ave, West Carrollton, Ohio</p></div></div>
<div class="c"><div class="cigar"><div class="cigar__body" style="width:80%"><span class="cigar__band">B&amp;G's</span></div><div class="cigar__ember"></div><div class="cigar__ash" style="width:5%"></div></div></div>
</body></html>"""

port = sys.argv[1] if len(sys.argv) > 1 else "8765"
os.makedirs(os.path.join(ROOT, "img", "og"), exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    for slug, title in OG.items():
        fs = 92 if len(title) < 34 else 78
        tmp = os.path.join(ROOT, "_og.html")
        open(tmp, "w").write(TPL.format(title=title, fs=fs))
        pg.goto(f"http://127.0.0.1:{port}/_og.html", wait_until="networkidle")
        os.remove(tmp)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(250)
        pg.screenshot(path=os.path.join(ROOT, "img", "og", slug + ".jpg"), type="jpeg", quality=86)
        print("og", slug)
    b.close()

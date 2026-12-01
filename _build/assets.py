#!/usr/bin/env python3
"""Prepare images for the B&G's Cigar Lounge concept site: WebP photo sizes, a transparent logo mark, a cedar grain tile."""
import os, sys
import numpy as np
from PIL import Image

SRC = sys.argv[1]            # folder holding the original photos
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "img")
os.makedirs(OUT, exist_ok=True)

PHOTOS = ["casa-de-coronas", "humidor-panorama", "humidor-shelves", "lounge-coffee-lockers", "lounge-counter",
          "lounge-entry", "lounge-floor", "lounge-green-room", "lounge-leather-corner", "events-video-poster",
          "film-poster"]   # film-poster: the cover frame of the lounge's Vimeo film, saved at 1600 x 900
for n in PHOTOS:
    im = Image.open(os.path.join(SRC, n + ".jpg")).convert("RGB")
    im.save(os.path.join(OUT, n + ".jpg"), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(OUT, n + ".webp"), quality=80, method=6)
    small = im.copy(); small.thumbnail((900, 900), Image.LANCZOS)
    small.save(os.path.join(OUT, n + "-900.webp"), quality=78, method=6)
    print(n, im.size, small.size)

# small thumbnails for the events video reel (the lounge's own YouTube thumbnails, saved by video name)
for n in ["video-upcoming-events-feb-2026", "video-united-cigars-event", "video-upcoming-events-jan-2026", "video-christmas-final-drawing"]:
    src = os.path.join(SRC, n + ".jpg")
    if os.path.exists(src):
        Image.open(src).convert("RGB").resize((640, 360), Image.LANCZOS).save(os.path.join(OUT, n + ".webp"), quality=76, method=6)

# logo mark: white background to alpha, keep the blue
logo = Image.open(os.path.join(SRC, "logo-mark.png")).convert("RGB")
a = np.asarray(logo).astype(np.float32)
blue = np.array([14, 71, 161], np.float32)
white = np.array([255, 255, 255], np.float32)
t = np.clip(((white - a) * (white - blue)).sum(-1) / ((white - blue) ** 2).sum(), 0, 1)   # 0 = white, 1 = blue
rgba = np.zeros(a.shape[:2] + (4,), np.uint8)
rgba[..., :3] = blue.astype(np.uint8)
rgba[..., 3] = (t * 255).astype(np.uint8)
mark = Image.fromarray(rgba, "RGBA")
bbox = mark.getbbox(); mark = mark.crop(bbox)
mark.save(os.path.join(OUT, "bg-mark.png"), optimize=True)
m2 = mark.copy(); m2.thumbnail((360, 360), Image.LANCZOS); m2.save(os.path.join(OUT, "bg-mark-360.png"), optimize=True)
# pale version for dark backgrounds
pale = rgba.copy(); pale[..., :3] = (243, 230, 207)
p = Image.fromarray(pale, "RGBA").crop(bbox); p.thumbnail((360, 360), Image.LANCZOS)
p.save(os.path.join(OUT, "bg-mark-pale-360.png"), optimize=True)
print("mark", mark.size)

# cedar grain: periodic anisotropic noise, saved as a dark alpha tile
rng = np.random.default_rng(7)
N = 512
f = np.fft.fft2(rng.standard_normal((N, N)))
fy = np.fft.fftfreq(N)[:, None]; fx = np.fft.fftfreq(N)[None, :]
env = np.exp(-((fx * 260) ** 2)) * np.exp(-((fy * 3.2) ** 2)) + 0.5 * np.exp(-((fx * 90) ** 2)) * np.exp(-((fy * 1.6) ** 2))
g = np.real(np.fft.ifft2(f * env)); g = (g - g.min()) / (g.max() - g.min())
g = np.clip((g - 0.5) * 2.4, 0, 1) ** 1.2
tile = np.zeros((N, N, 4), np.uint8)
tile[..., :3] = (92, 52, 20)
tile[..., 3] = (g * 46).astype(np.uint8)
Image.fromarray(tile, "RGBA").save(os.path.join(OUT, "cedar-grain.webp"), quality=55, method=6)
print("grain", os.path.getsize(os.path.join(OUT, "cedar-grain.webp")))

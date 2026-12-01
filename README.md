# B&G's Cigar Lounge concept site

Concept website for B&G's Cigar Lounge, 319 W Central Ave, West Carrollton, OH 45449.
Built by Jake Labate, SEO Consultant, from publicly available information. Not the lounge's official site (that is bgscigars.com).

Live at https://b-and-g.jakelabate.com/

## How it is put together

Static HTML, one shared stylesheet and one shared script, no framework.

- `_build/build.py` writes every page, `sitemap.xml`, and `robots.txt` from one template. All copy and facts live here.
- `_build/assets.py <folder of original photos>` makes the WebP photo sizes, the transparent logo mark, and the cedar grain tile. The original JPGs and logo are in git history (commit f27df54, `img/`).
- `_build/icons.py <port>` makes the favicon, touch icon, and share images. It needs the site served locally on that port.
- `assets/site.css` and `assets/site.js` hold the design and the interactive parts: live open status, the burning cigar and smoke in the hero, the humidor panorama, the room walk-through, the cigar picker, the maker filter, the photo viewer, and the click-to-play videos (the lounge's Vimeo film on the home and story pages, and a reel of its YouTube uploads on the events page; the players load only when someone presses play).

Rebuild the pages:

```
cd b-and-g-cigar-lounge-concept && python3 _build/build.py
```

Fonts are Rozha One and Libre Franklin, self-hosted under the SIL Open Font License (licenses in `fonts/`).

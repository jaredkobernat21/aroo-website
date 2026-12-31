"""Write the featured Google reviews into the page HTML.

Run from the website folder:  python3 -B tools/seo/static_reviews.py

The reviews come from the FEATURED list in the aroo-google-reviews function
(real Google reviews, copied word for word). Search engines and AI crawlers
that don't run JavaScript read these cards; for visitors, reviews.js swaps in
the live list with the same markup, so the page looks the same either way.
Rerun this after editing FEATURED.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "supabase/functions/aroo-google-reviews/index.ts"
JS = ROOT / "assets/reviews.js"
PAGES = ["index.html", "topeka/index.html", "lawrence/index.html", "emporia/index.html", "community/index.html",
         "manhattan/index.html", "wamego/index.html", "ottawa/index.html", "tonganoxie/index.html", "de-soto/index.html", "lebo/index.html",
         "baldwin-city/index.html", "eudora/index.html", "st-george/index.html"]
START, END = "<!-- reviews:start -->", "<!-- reviews:end -->"


def featured():
    src = SOURCE.read_text()
    block = src[src.index("const FEATURED"):]
    block = block[:block.index("\n];")]
    out = []
    for m in re.finditer(r'author:\s*"((?:[^"\\]|\\.)*)".*?text:\s*"((?:[^"\\]|\\.)*)"', block, re.S):
        out.append((json.loads('"' + m.group(1) + '"'), json.loads('"' + m.group(2) + '"')))
    if not out:
        raise SystemExit("no reviews found in FEATURED")
    return out


def js_value(name):
    """Copy a string constant or object map out of reviews.js so the markup matches."""
    js = JS.read_text()
    return re.search(r"var " + name + r" = '([^']*)';", js).group(1)


def photos():
    js = JS.read_text()
    block = re.search(r"var PHOTOS = \{(.*?)\};", js, re.S).group(1)
    return dict(re.findall(r"'([^']+)':\s*'([^']+)'", block))


def row_card(author, text, star, g, photo_map):
    parts = author.split()
    short = parts[0] + " " + parts[-1][0].upper() + "." if len(parts) > 1 else parts[0]
    esc = lambda s: html.escape(s, quote=True)
    photo = photo_map.get(author)
    if photo:
        avatar = '<span class="rv-avatar"><img src="%s" alt="" referrerpolicy="no-referrer" loading="lazy" width="44" height="44"></span>' % esc(photo)
    else:
        avatar = '<span class="rv-avatar" aria-hidden="true" style="background:#15B5B0">%s</span>' % esc(author[0].upper())
    stars = '<span class="rv-stars" role="img" aria-label="5 out of 5 stars">' + star * 5 + "</span>"
    return ('<figure class="rv-gcard rv-rcard">' + g +
            "<blockquote>" + stars + " " + esc(text) + "</blockquote>" +
            '<button type="button" class="rv-more" aria-expanded="false" hidden>Read more</button>' +
            "<figcaption>" + avatar + '<span><span class="rv-name">' + esc(short) +
            '</span><span class="rv-src">Google review</span></span></figcaption></figure>')


def main():
    star, g, photo_map = js_value("STAR"), js_value("G"), photos()
    cards = "\n".join("          " + row_card(a, t, star, g, photo_map) for a, t in featured())
    block = START + "\n" + cards + "\n          " + END
    for rel in PAGES:
        path = ROOT / rel
        s = path.read_text()
        if START in s:
            s2 = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: block, s, flags=re.S)
        else:
            empty = '<div class="rv-track" aria-live="polite"></div>'
            if s.count(empty) != 1:
                raise SystemExit("review track not found in " + rel)
            s2 = s.replace(empty, '<div class="rv-track" aria-live="polite">\n          ' + block + "\n        </div>")
        if s2 != s:
            path.write_text(s2)
            print("updated", rel)
        else:
            print("unchanged", rel)


if __name__ == "__main__":
    main()

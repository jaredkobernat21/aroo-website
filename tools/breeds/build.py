#!/usr/bin/env python3
"""Build the Understand Your Dog pages from the breed data files in this folder.

Add a breed: copy border_collie.py to <breed>.py, fill it in, put its photo at
assets/breeds/<slug>-480.jpg / -960.jpg / -og.jpg, then run:

    python3 tools/breeds/build.py

Writes understand-your-dog/index.html and understand-your-dog/<slug>/index.html.
"""
import importlib.util
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent.parent
OUT = SITE / "understand-your-dog"
CSS = "/assets/pages.css?v=35"
BASE = "https://aroodog.com"
DISCLAIMER = "Breed characteristics describe general tendencies, not guaranteed individual behaviors. This guide is for educational purposes and does not replace individualized veterinary or professional behavioral advice."


def load_breeds():
    breeds = []
    for f in sorted(HERE.glob("*.py")):
        if f.name == "build.py":
            continue
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        breeds.append(mod.BREED)
    return sorted(breeds, key=lambda b: (b.get("order", 99), b["name"]))


def plain(html):
    """Strip tags and decode the few entities we use, for meta/JSON text."""
    text = re.sub(r"<[^>]+>", "", html)
    for a, b in (("&rsquo;", "’"), ("&lsquo;", "‘"), ("&ldquo;", "“"), ("&rdquo;", "”"),
                 ("&ndash;", "–"), ("&mdash;", "—"), ("&amp;", "&")):
        text = text.replace(a, b)
    return text


def head(title, desc, url, image, ld):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Aroo Pet Waste Removal">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#174B50">
  <link rel="icon" type="image/png" sizes="48x48" href="/assets/brand/aroo-cyan-48.png">
  <link rel="icon" type="image/png" sizes="96x96" href="/assets/brand/aroo-cyan-96.png">
  <link rel="icon" type="image/png" sizes="192x192" href="/assets/brand/aroo-cyan-192.png">
  <link rel="apple-touch-icon" href="/assets/brand/aroo-cyan-apple-180.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;600&family=Archivo:wdth,wght@125,900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{CSS}">
  <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
  </script>
</head>
"""


NAV = """    <nav class="page-nav" aria-label="Main">
      <a href="/" aria-label="aroo home"><img src="/assets/brand/aroo-wordmark-teal.png" width="1354" height="348" alt="aroo"></a>
      <ul>
        <li><a href="/#services">Services</a></li>
        <li><a href="/pricing/">Pricing</a></li>
        <li><a href="/commercial/">Commercial</a></li>
        <li><a href="/community/">Community</a></li>
        <li><a href="/guides/">Guides</a></li>
      </ul>
      <a class="nav-cta" href="/#request">Quote</a>
    </nav>
"""

FOOTER = """  <footer class="site-footer">
    <div class="inner">
      <span>&copy; 2026 Aroo Pet Waste Removal &middot; Operated by ROQ Innovation LLC</span>
      <span class="footer-links"><a href="/topeka/">Topeka</a> <a href="/lawrence/">Lawrence</a> <a href="/emporia/">Emporia</a> <a href="/manhattan/">Manhattan</a> <a href="/wamego/">Wamego</a> <a href="/ottawa/">Ottawa</a> <a href="/tonganoxie/">Tonganoxie</a> <a href="/de-soto/">De Soto</a> <a href="/lebo/">Lebo</a> <a href="/baldwin-city/">Baldwin City</a> <a href="/eudora/">Eudora</a> <a href="/st-george/">St. George</a> <a href="/service-area/">Service area</a> <a href="/how-it-works/">How it works</a> <a href="/one-time-cleanup/">One-time cleanup</a> <a href="/pricing/">Pricing</a> <a href="/commercial/">Commercial</a> <a href="/community/">Community</a> <a href="/guides/">Guides</a> <a href="/understand-your-dog/"{cur}>Understand your dog</a> <a href="/dogs/">Our dogs</a> <a href="/about/">About</a> <a href="/terms/">Terms of Service</a> <a href="/privacy/">Privacy Policy</a></span>
    </div>
  </footer>
</body>
</html>
"""

OPEN_HASH = """  <script>
    // Open a card when the page is linked to it (e.g. #stare).
    (function () {
      function openHash() {
        var el = location.hash && document.getElementById(location.hash.slice(1));
        if (el && el.tagName === 'DETAILS') { el.open = true; el.scrollIntoView(); }
      }
      openHash();
      window.addEventListener('hashchange', openHash);
    })();
  </script>
"""


def dots(level):
    out = []
    for i in range(1, 5):
        cls = "on" if level >= i else ("half" if level > i - 1 else "")
        out.append(f'<i class="{cls}"></i>' if cls else "<i></i>")
    return f'<span class="glance-dots" aria-hidden="true">{"".join(out)}</span>'


def item_link(it):
    # Optional: "link": ("Label", "https://...") on an item, e.g. a product recommendation.
    if not it.get("link"):
        return ""
    label, href = it["link"]
    rel = "sponsored noopener" if it.get("sponsored") else "noopener"
    return f'\n<p><a href="{href}" rel="{rel}">{label}</a></p>'


def defs_box(defs, label=""):
    # Optional always-visible list of terms, e.g. alertness vs. fear vs. aggression.
    rows = "".join(f'\n              <div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in defs)
    lab = f'\n            <p class="sci-label">{label}</p>' if label else ""
    return f'''          <div class="term-box">{lab}
            <dl class="term-list">{rows}
            </dl>
          </div>
'''


def swatch_box(sw, label=""):
    # Optional visual list of coat colors: [(css_key, name, description), ...]
    rows = "".join(
        f'\n              <li><span class="swatch swatch--{k}" aria-hidden="true"></span><div><strong>{n}</strong><p>{d}</p></div></li>'
        for k, n, d in sw)
    lab = f'\n            <p class="sci-label">{label}</p>' if label else ""
    return f'''          <div class="term-box swatch-box">{lab}
            <ul class="swatch-list">{rows}
            </ul>
          </div>
'''


def figure_box(fig):
    # Optional labeled diagram: {"label", "svg" (inline SVG markup), "caption"}
    lab = f'\n            <p class="sci-label">{fig["label"]}</p>' if fig.get("label") else ""
    cap = f'\n            <figcaption>{fig["caption"]}</figcaption>' if fig.get("caption") else ""
    return f'''          <figure class="term-box fig-box">{lab}
            {fig["svg"]}{cap}
          </figure>
'''


def compare_table(t):
    # Optional comparison table: {"label", "cols": [...], "rows": [[row label, ...], ...], "note", "link": (text, href)}
    head = "".join(f'<th scope="col">{c}</th>' for c in t["cols"])
    body = "".join(
        "\n                <tr><th scope=\"row\">" + r[0] + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>"
        for r in t["rows"])
    lab = f'\n            <p class="sci-label">{t["label"]}</p>' if t.get("label") else ""
    note = f'\n            <p class="cmp-note">{t["note"]}</p>' if t.get("note") else ""
    link = f'\n            <p class="cmp-link"><a href="{t["link"][1]}">{t["link"][0]} &rarr;</a></p>' if t.get("link") else ""
    return f'''          <div class="term-box cmp-box">{lab}
            <div class="cmp-scroll">
              <table class="cmp-table">
                <thead><tr>{head}</tr></thead>
                <tbody>{body}
                </tbody>
              </table>
            </div>{note}{link}
          </div>
'''


def science_box(sc):
    # Optional research callout on a section: {"label", "body" (HTML), "refs": [(label, url), ...]}
    refs = "".join(f'\n              <li><a href="{u}" rel="noopener">{l}</a></li>' for l, u in sc.get("refs", []))
    refs_html = f'\n            <p class="sci-refs-title">Research</p>\n            <ol class="sci-refs">{refs}\n            </ol>' if refs else ""
    return f'''          <aside class="sci-box" aria-label="{sc.get("label", "The science")}">
            <p class="sci-label">{sc.get("label", "The science")}</p>
{sc["body"].strip()}{refs_html}
          </aside>
'''


def more_breeds(b, breeds):
    others = [o for o in breeds if o["slug"] != b["slug"]]
    others.sort(key=lambda o: o["group"] != b["group"])  # same group first
    if not others:
        return ""
    lis = "".join(
        f'\n            <li><a href="/understand-your-dog/{o["slug"]}/"><img src="/assets/breeds/{o["photo"]}-480.jpg" width="480" height="480" alt="" loading="lazy"><span>{o["name"]}</span></a></li>'
        for o in others)
    return f'''        <nav class="price-card breed-more" aria-label="More breeds">
          <h2>More breeds</h2>
          <ul>{lis}
          </ul>
          <p><a href="/understand-your-dog/">See all breeds</a></p>
        </nav>

'''


def breed_page(b, breeds):
    url = f"{BASE}/understand-your-dog/{b['slug']}/"
    img = f"/assets/breeds/{b['photo']}"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": url + "#article",
                "headline": f"Understanding your {b['name']}: instincts, behavior and care",
                "description": plain(b["meta_description"]),
                "image": f"{BASE}{img}-og.jpg",
                "datePublished": b["updated"],
                "dateModified": b["updated"],
                "mainEntityOfPage": url,
                "about": {"@type": "Thing", "name": f"{b['name']} (dog breed)"},
                "author": {"@type": "Organization", "name": "Aroo Pet Waste Removal", "url": BASE + "/"},
                "publisher": {"@id": BASE + "/#business"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Understand Your Dog", "item": BASE + "/understand-your-dog/"},
                    {"@type": "ListItem", "position": 3, "name": b["name"], "item": url},
                ],
            },
        ],
    }
    h = [head(b["title"], b["meta_description"], url, f"{BASE}{img}-og.jpg", ld)]
    h.append('<body class="page-light">\n  <header class="page-hero page-hero--light breed-hero">\n')
    h.append(NAV)
    h.append(f"""    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/understand-your-dog/">Understand Your Dog</a> <span aria-hidden="true">/</span> <span aria-current="page">{b['name']}</span></nav>
    <img class="breed-photo" src="{img}-960.jpg" srcset="{img}-480.jpg 480w, {img}-960.jpg 960w" sizes="(max-width: 640px) 72vw, 340px" width="960" height="960" alt="{b['photo_alt']}" fetchpriority="high">
    <p class="breed-eyebrow">Understand your dog &middot; {b['group']}</p>
    <h1>{b['name']}.</h1>
    <p class="breed-sub">{b['subheadline']}</p>
    <p class="lede">{b['intro']}</p>
    <a class="breed-jump" href="#{b['sections'][0]['id']}">Discover their nature <span aria-hidden="true">&darr;</span></a>
  </header>

  <main class="price-main">
    <div class="price-layout">
      <aside class="price-side">
        <section class="price-card" id="at-a-glance" aria-labelledby="glance-title">
          <h2 id="glance-title">At a glance</h2>
          <dl class="glance">
""")
    for label, value, level in b["glance"]:
        h.append(f"            <div><dt>{label}</dt><dd>{dots(level) if level else ''}{value}</dd></div>\n")
    h.append("""          </dl>
          <p class="glance-note">Dots are a plain-language summary of breed descriptions, not measured scores.</p>
        </section>
        <nav class="price-card price-card--toc" aria-label="On this page">
          <h2>On this page</h2>
          <ul>
""")
    for s in b["sections"]:
        h.append(f'            <li><a href="#{s["id"]}">{s["title"]}</a></li>\n')
    h.append("""            <li><a href="#sources">Sources</a></li>
          </ul>
        </nav>
      </aside>

      <div class="price-cards">
""")
    for s in b["sections"]:
        h.append(f'        <section class="price-card" id="{s["id"]}">\n          <h2>{s["title"]}</h2>\n')
        if s.get("intro"):
            h.append(f'          <p class="breed-intro">{s["intro"]}</p>\n')
        if s.get("science"):
            h.append(science_box(s["science"]))
        if s.get("defs"):
            h.append(defs_box(s["defs"], s.get("defs_label", "")))
        if s.get("figure"):
            h.append(figure_box(s["figure"]))
        if s.get("swatches"):
            h.append(swatch_box(s["swatches"], s.get("swatches_label", "")))
        for t in s.get("tables", []):
            h.append(compare_table(t))
        if s.get("feature"):
            h.append(f'          <p class="breed-feature">{s["feature"]}</p>\n')
        for it in s["items"]:
            h.append(f"""        <details class="pq" id="{it['id']}">
          <summary><h3>{it['q']}</h3></summary>
          <div class="pq-body">
{it['body'].strip()}{item_link(it)}
          </div>
        </details>
""")
        h.append("        </section>\n\n")
    h.append(f"""        <section class="price-card breed-closing">
          <h2>{b['closing_title']}</h2>
""")
    for p in b["closing"]:
        h.append(f"          <p>{p}</p>\n")
    h.append("""          <p class="breed-sign"><strong>aroo.</strong> For dogs &amp; their people.</p>
        </section>

""")
    h.append(more_breeds(b, breeds))
    h.append("""        <section class="price-card price-card--sources" id="sources">
          <h2>Sources</h2>
          <ul>
""")
    for name, link in b["sources"]:
        h.append(f'            <li><a href="{link}" rel="noopener">{name}</a></li>\n')
    h.append(f"""          </ul>
          <p class="guide-note">{b.get('disclaimer', DISCLAIMER)}</p>
          <p class="guide-note">Updated {b['updated_label']}. <a href="/understand-your-dog/">More breeds</a></p>
        </section>
      </div>
    </div>
  </main>
""")
    h.append(OPEN_HASH)
    h.append(FOOTER.format(cur=""))
    return "".join(h)


def directory(breeds):
    url = f"{BASE}/understand-your-dog/"
    title = "Understand Your Dog: Breed Instincts, Behavior &amp; Needs | Aroo"
    desc = "Breed-by-breed guides to your dog&rsquo;s natural instincts, behavior, favorite activities, and physical, mental, and emotional needs, from aroo."
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": url + "#page",
                "name": "Understand Your Dog",
                "url": url,
                "description": plain(desc),
                "mainEntity": {
                    "@type": "ItemList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": i + 1, "name": b["name"],
                         "url": f"{BASE}/understand-your-dog/{b['slug']}/"}
                        for i, b in enumerate(breeds)
                    ],
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Understand Your Dog", "item": url},
                ],
            },
        ],
    }
    first_img = f"{BASE}/assets/breeds/{breeds[0]['photo']}-og.jpg"
    h = [head(title, desc, url, first_img, ld)]
    h.append('<body class="page-light">\n  <header class="page-hero page-hero--light">\n')
    h.append(NAV)
    h.append("""    <h1>Understand your dog</h1>
    <p class="lede">Every breed was shaped for something. Learn your dog&rsquo;s natural instincts, what makes them happy, and how to meet their physical, mental, and emotional needs.</p>
  </header>

  <main class="breed-dir">
    <ul class="breed-grid">
""")
    for i, b in enumerate(breeds):
        img = f"/assets/breeds/{b['photo']}"
        lazy = "" if i < 3 else ' loading="lazy"'
        aliases = ", ".join([b["name"]] + b.get("aliases", []))
        h.append(f"""      <li data-names="{aliases}">
        <a href="/understand-your-dog/{b['slug']}/">
          <img src="{img}-480.jpg" srcset="{img}-480.jpg 480w, {img}-960.jpg 960w" sizes="(max-width: 640px) 78vw, 300px" width="480" height="480" alt="{b['photo_alt']}"{lazy}>
          <em>{b['group']}</em>
          <strong>{b['name']}</strong>
          <span>{b['one_liner']}</span>
        </a>
      </li>
""")
    h.append("""    </ul>
    <p class="breed-dir-note">More breeds coming soon. Breed traits are general tendencies; every dog is an individual.</p>
  </main>
""")
    h.append(FOOTER.format(cur=' aria-current="page"'))
    return "".join(h)


def home_cards(breeds):
    """Fill the Understand Your Dog preview on the home page (between the breeds markers)."""
    home = SITE / "index.html"
    html = home.read_text()
    start, end = "<!-- breeds:start -->", "<!-- breeds:end -->"
    if start not in html or end not in html:
        print("home page markers missing, skipped")
        return
    cards = "".join(f"""
      <li><a href="/understand-your-dog/{b['slug']}/"><img src="/assets/breeds/{b['photo']}-480.jpg" width="480" height="480" alt="{b['photo_alt']}" loading="lazy" decoding="async"><em>{b['group']}</em><strong>{b['name']}</strong><span>{b['subheadline']}</span></a></li>""" for b in breeds)
    before, rest = html.split(start, 1)
    _, after = rest.split(end, 1)
    home.write_text(before + start + cards + "\n      " + end + after)
    print("updated home page with", len(breeds), "breed card(s)")


def main():
    breeds = load_breeds()
    home_cards(breeds)
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(directory(breeds))
    for b in breeds:
        d = OUT / b["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(breed_page(b, breeds))
        print("built", d.relative_to(SITE))
    print("built understand-your-dog/index.html with", len(breeds), "breed(s)")


if __name__ == "__main__":
    main()

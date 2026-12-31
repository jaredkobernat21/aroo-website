"""One source of truth for the business facts in the site's structured data.

Run from the website folder:  python3 -B tools/seo/business.py

It writes the same LocalBusiness record into the JSON-LD of the home page and
every local service page, so each page identifies the business on its own.
Change a fact here (hours, towns, phone), rerun, and every page updates.
Only city-level location is published (no street address).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://aroodog.com"
BIZ_ID = BASE + "/#business"

# Towns we serve, in display order. Commercial service covers the same towns.
TOWNS = [
    "Topeka", "Lawrence", "Manhattan", "Wamego", "Emporia",
    "Ottawa", "Tonganoxie", "De Soto", "Lebo",
    "Baldwin City", "Eudora", "St. George",
    "Silver Lake", "Rossville", "St. Marys", "Auburn", "Maple Hill",
    "Wakarusa", "Tecumseh", "Perry", "Meriden", "Hoyt",
]


def city(name):
    return {"@type": "City", "name": name, "containedInPlace": {"@type": "State", "name": "Kansas"}}


ALL_AREAS = [city(t) for t in TOWNS]

BUSINESS = {
    "@type": "LocalBusiness",
    "@id": BIZ_ID,
    "name": "Aroo Pet Waste Removal",
    "alternateName": ["Aroo Dog Poop Cleanup", "aroo.", "aroo", "aroodog", "aroo. dog waste removal", "aroo dog waste removal"],
    "url": BASE + "/",
    "description": (
        "Aroo Pet Waste Removal is a locally owned pet waste removal and pooper scooper service "
        "based in Topeka, Kansas. Weekly, twice-weekly, biweekly, monthly, and one-time dog poop "
        "cleanup for homes, plus commercial service for apartment communities and HOAs, in Topeka, "
        "Lawrence, Manhattan, Wamego, Emporia, Ottawa, Tonganoxie, De Soto, Lebo, Baldwin City, Eudora, St. George, and nearby towns."
    ),
    "logo": BASE + "/assets/brand/aroo-cyan-512.png",
    "image": BASE + "/assets/brand/aroo-og-cyan.png",
    "telephone": "+1-785-600-8801",
    "email": "hello@aroodog.com",
    "priceRange": "From $14.99",
    # Service-area business: city-level base only, no street address.
    "address": {
        "@type": "PostalAddress",
        "addressLocality": "Topeka",
        "addressRegion": "KS",
        "addressCountry": "US",
    },
    "openingHoursSpecification": [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "opens": "07:00",
        "closes": "21:00",
    }],
    "hasMap": "https://www.google.com/maps/place/?q=place_id:ChIJY4iKqfIq2AIRIS_nS5wgfbI",
    "sameAs": [
        "https://www.google.com/maps/place/?q=place_id:ChIJY4iKqfIq2AIRIS_nS5wgfbI",
        "https://www.instagram.com/aroodogs/",
    ],
    "areaServed": ALL_AREAS,
    "parentOrganization": {"@type": "Organization", "name": "ROQ Innovation LLC"},
}

# Pages that carry the business record, and which Service nodes there
# should list every town (the rest keep their own single-town area).
PAGES = {
    "index.html": {"full_area_services": [BASE + "/#service-weekly", BASE + "/#service-one-time"]},
    "topeka/index.html": {},
    "lawrence/index.html": {},
    "emporia/index.html": {},
    "manhattan/index.html": {},
    "wamego/index.html": {},
    "ottawa/index.html": {},
    "tonganoxie/index.html": {},
    "de-soto/index.html": {},
    "lebo/index.html": {},
    "baldwin-city/index.html": {},
    "eudora/index.html": {},
    "st-george/index.html": {},
    "service-area/index.html": {"full_area_services": [BASE + "/service-area/#service"]},
    "one-time-cleanup/index.html": {"full_area_services": [BASE + "/one-time-cleanup/#service"]},
    "commercial/index.html": {"full_area_services": [BASE + "/commercial/#service"]},
    "pricing/index.html": {},
    "about/index.html": {},
}

LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def update(html, opts):
    blocks = list(LD_RE.finditer(html))
    # The block that holds the page's main node (anything but a lone breadcrumb/FAQ).
    target = None
    for m in blocks:
        data = json.loads(m.group(2))
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else data
        if any(n.get("@type") not in ("BreadcrumbList", "FAQPage") for n in nodes):
            target = (m, data, nodes)
            break
    if target is None:
        raise SystemExit("no main JSON-LD block found")
    m, data, nodes = target

    old = next((n for n in nodes if n.get("@id") == BIZ_ID), None)
    biz = dict(BUSINESS)
    if old and "makesOffer" in old:
        biz["makesOffer"] = old["makesOffer"]
    rest = [n for n in nodes if n.get("@id") != BIZ_ID]
    for n in rest:
        if n.get("@id") in opts.get("full_area_services", []):
            n["areaServed"] = ALL_AREAS
        if n.get("@type") == "Service":
            n["provider"] = {"@id": BIZ_ID}
    # Keep WebSite first on the home page, then the business, then the rest.
    sites = [n for n in rest if n.get("@type") == "WebSite"]
    others = [n for n in rest if n.get("@type") != "WebSite"]
    for n in nodes:
        n.pop("@context", None)
    graph = {"@context": "https://schema.org", "@graph": sites + [biz] + others}
    text = json.dumps(graph, indent=2, ensure_ascii=False).replace("</", "<\\/")
    text = "\n" + "\n".join("  " + line for line in text.splitlines()) + "\n  "
    return html[:m.start(2)] + text + html[m.end(2):]


def main():
    for rel, opts in PAGES.items():
        path = ROOT / rel
        html = path.read_text()
        new = update(html, opts)
        if new != html:
            path.write_text(new)
            print("updated", rel)
        else:
            print("unchanged", rel)


if __name__ == "__main__":
    main()

"""Builds the comparison, guide and sector pages from tools/seo/content.py.

Run from the repo root:  python3 tools/seo/build.py
Writes each page to <path>/index.html and rewrites sitemap.xml.
"""
import json
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
from content import PAGES  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SITE = "https://lottka.com"
DEMO = "https://calendar.app.google/Fbe5bd1yNLAABrwk7"
TODAY = date.today().isoformat()
LAUNCHED = "2026-12-12"  # pages without their own "modified" date; set one when a page changes

STYLE = """
    @font-face { font-family: "Inter"; font-weight: 100 900; font-display: swap; src: url("/fonts/inter-latin.woff2") format("woff2"); }
    @font-face { font-family: "Sora"; font-weight: 100 800; font-display: swap; src: url("/fonts/sora-latin.woff2") format("woff2"); }
    :root {
      --navy: #13202e; --navy-2: #1b2b3d; --amber: #e2a33a; --amber-ink: #8a5a10; --slate: #3c4a5a;
      --mist: #c9d3dd; --cream: #f5f2ec; --page: #f7f5f0; --line: #e1ddd3; --muted: #4a5868;
      --font: "Inter", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
      --display: "Sora", var(--font);
    }
    * { box-sizing: border-box; }
    html { -webkit-text-size-adjust: 100%; }
    body { margin: 0; background: var(--page); color: var(--navy); font: 17px/1.6 var(--font); -webkit-font-smoothing: antialiased; }
    a { color: inherit; }
    :focus-visible { outline: 3px solid var(--amber); outline-offset: 3px; border-radius: 6px; }
    .wrap { width: min(1120px, 100%); margin: 0 auto; padding: 0 24px; }
    .narrow { width: min(820px, 100%); }
    h1, h2, h3 { font-family: var(--display); letter-spacing: -0.03em; line-height: 1.15; text-wrap: balance; }
    .logo { display: inline-flex; align-items: center; gap: 10px; text-decoration: none; }
    .logo svg { width: 40px; height: auto; overflow: visible; }
    .wordmark { font-family: var(--display); font-weight: 700; font-size: 23px; letter-spacing: -0.035em; line-height: 1; }
    .bird { stroke-width: 0.6; stroke-linejoin: round; }
    .lead { fill: var(--amber); stroke: var(--amber); }
    .mid { fill: var(--cream); stroke: var(--cream); }
    .rear { fill: var(--mist); stroke: var(--mist); }
    .top { background: var(--navy); color: var(--cream); }
    .nav { display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 0; flex-wrap: wrap; }
    .nav .links { display: flex; gap: 6px 18px; flex-wrap: wrap; align-items: center; }
    .nav .links a { color: var(--cream); font-weight: 600; font-size: 15px; text-decoration: none; padding: 8px 2px; }
    .nav .links a:hover { text-decoration: underline; text-underline-offset: 4px; }
    main { padding: 40px 0 72px; }
    .crumbs { font-size: 14px; color: var(--muted); margin: 0 0 18px; }
    .crumbs a { color: var(--muted); text-underline-offset: 3px; }
    .doc h1 { font-size: clamp(30px, 4.4vw, 42px); margin: 0 0 12px; }
    .doc h2 { font-size: 22px; margin: 40px 0 10px; }
    .doc h3 { font-size: 18px; margin: 26px 0 6px; }
    .doc p, .doc li { color: #24323f; }
    .doc ul, .doc ol { padding-left: 22px; }
    .doc li { margin: 4px 0; }
    .doc .sub { color: var(--muted); font-size: 15px; }
    .doc a { color: var(--amber-ink); text-underline-offset: 3px; }
    .table { overflow-x: auto; margin: 16px 0; border: 1px solid var(--line); border-radius: 12px; background: #fff; }
    table { border-collapse: collapse; width: 100%; font-size: 15px; }
    th, td { text-align: left; vertical-align: top; padding: 10px 14px; border-bottom: 1px solid var(--line); }
    th { background: var(--cream); font-weight: 600; }
    tr:last-child td { border-bottom: 0; }
    .note { color: var(--muted); font-size: 14px; }
    .cards { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin: 24px 0; padding: 0; list-style: none; }
    .cards li { margin: 0; }
    .cards a { display: block; height: 100%; padding: 20px 22px; border-radius: 16px; background: #fff; border: 1px solid var(--line); text-decoration: none; color: var(--navy); transition: transform .15s, box-shadow .15s; }
    .cards a:hover { transform: translateY(-2px); box-shadow: 0 14px 30px -18px rgb(19 32 46 / 45%); }
    .cards strong { display: block; font-family: var(--display); font-size: 18px; letter-spacing: -0.02em; margin-bottom: 6px; }
    .cards span { color: var(--muted); font-size: 15px; }
    .cta { margin: 40px 0 0; padding: 24px; border-radius: 16px; background: var(--cream); border: 1px solid var(--line); }
    .cta p { margin: 0 0 14px; }
    .button { display: inline-flex; align-items: center; min-height: 48px; padding: 0 24px; border-radius: 999px; background: var(--navy); color: #fff !important; font-weight: 600; text-decoration: none; }
    .button:hover { background: var(--navy-2); }
    footer { padding: 32px 0 40px; color: var(--muted); font-size: 14px; border-top: 1px solid var(--line); }
    footer .row { display: flex; flex-wrap: wrap; gap: 10px 22px; justify-content: space-between; align-items: center; }
    footer .legal { display: flex; flex-wrap: wrap; gap: 6px 16px; }
    footer .legal a { text-decoration: none; }
    footer .legal a:hover { text-decoration: underline; }
    footer .company { margin-top: 14px; font-size: 13px; line-height: 1.5; }
    footer .logo svg { width: 30px; }
    footer .wordmark { font-size: 18px; color: var(--navy); }
    footer .mid { fill: var(--navy); stroke: var(--navy); }
    footer .rear { fill: var(--slate); stroke: var(--slate); }
    @media (max-width: 600px) { .cards { grid-template-columns: minmax(0, 1fr); } }
"""

FLOCK = """  <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
    <defs>
      <path id="bird" d="M-10 2 Q-5 -5 0 0 Q5 -5 10 2 Q5 -2 0 3 Q-5 -2 -10 2 Z"/>
      <g id="flock">
        <use href="#bird" class="bird rear" transform="translate(27 54) scale(1.1)"/>
        <use href="#bird" class="bird rear" transform="translate(93 54) scale(1.1)"/>
        <use href="#bird" class="bird mid" transform="translate(43 38) scale(1.3)"/>
        <use href="#bird" class="bird mid" transform="translate(77 38) scale(1.3)"/>
        <use href="#bird" class="bird lead" transform="translate(60 22) scale(1.5)"/>
      </g>
    </defs>
  </svg>"""

LOGO = '<a class="logo" href="/" aria-label="Lottka home"><svg viewBox="12 10 96 52" aria-hidden="true"><use href="#flock"/></svg><span class="wordmark">lottka</span></a>'

NAV = {
    "en": [("/videos/", "Videos"), ("/guides/", "Guides"), ("/compare/", "Compare"), ("/pricing/", "Pricing"),
           (DEMO, "Book a demo"), ("https://app.lottka.com/login", "Log in")],
    "pl": [("/", "English"), (DEMO, "Umów prezentację"), ("https://app.lottka.com/login", "Zaloguj się")],
}

FOOT = {
    "en": [("/recruitment-crm-small-agency/", "For small agencies"),
           ("/recruitment-crm-australia/", "Australia"),
           ("/temp-agency-software/", "Temp and contract"), ("/compare/", "Compare"), ("/guides/", "Guides"), ("/videos/", "Videos"),
           ("/pl/", "Polski"), ("/legal/", "Terms and privacy"), ("/security/", "Security"),
           ("mailto:hello@lottka.com", "hello@lottka.com")],
    "pl": [("/", "English"), ("/legal/", "Regulamin i prywatność"), ("/security/", "Bezpieczeństwo"),
           ("mailto:hello@lottka.com", "hello@lottka.com")],
}

CTA = {
    "en": '<div class="cta"><p>See it on your own market: we set up your sector before a 20-minute call, so you see real employers hiring.</p><a class="button" href="%s" target="_blank" rel="noopener">Book a demo</a></div>' % DEMO,
    "pl": '<div class="cta"><p>Zobacz Lottkę na własnym rynku. Przed 20-minutowym spotkaniem ustawiamy Twoją branżę, więc widzisz prawdziwych pracodawców, którzy teraz rekrutują.</p><a class="button" href="%s" target="_blank" rel="noopener">Umów prezentację</a></div>' % DEMO,
}


def link(href, text):
    extra = ' target="_blank" rel="noopener"' if href.startswith("http") and "lottka.com" not in href else ""
    return '<a href="%s"%s>%s</a>' % (href, extra, text)


def schema(p):
    url = SITE + p["path"]
    graph = []
    crumbs = [("Lottka", SITE + "/")] + [(n, SITE + h) for n, h in p.get("crumbs", [])] + [(p["crumb"], url)]
    graph.append({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    if p.get("kind") == "article":
        graph.append({"@type": "Article", "headline": p["h1"], "description": p["description"],
                      "datePublished": p.get("published", LAUNCHED), "dateModified": p.get("modified", LAUNCHED),
                      "mainEntityOfPage": url, "inLanguage": p.get("htmllang", "en-GB"),
                      "author": {"@type": "Organization", "name": "Lottka", "url": SITE + "/"},
                      "publisher": {"@type": "Organization", "name": "Lottka", "url": SITE + "/",
                                    "logo": {"@type": "ImageObject", "url": SITE + "/apple-touch-icon.png"}}})
    if p.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def render(p):
    lang = p.get("lang", "en")
    htmllang = p.get("htmllang", "en-GB" if lang == "en" else "pl-PL")
    url = SITE + p["path"]
    alts = ""
    if p.get("alternates"):
        alts = "\n".join('  <link rel="alternate" hreflang="%s" href="%s">' % (hl, SITE + h) for hl, h in p["alternates"]) + "\n"
    crumbs_html = " · ".join([link("/", "Lottka")] + [link(h, n) for n, h in p.get("crumbs", [])] + [p["crumb"]])
    faq_html = ""
    if p.get("faq"):
        faq_html = "<h2>%s</h2>\n" % ("Questions" if lang == "en" else "Pytania") + "\n".join(
            "<h3>%s</h3>\n<p>%s</p>" % (q, a) for q, a in p["faq"])
    nav = "\n".join("          " + link(h, t) for h, t in NAV[lang])
    foot = "\n".join("          " + link(h, t) for h, t in FOOT[lang])
    return f"""<!doctype html>
<html lang="{htmllang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{p['title']}</title>
  <meta name="description" content="{p['description']}">
  <link rel="canonical" href="{url}">
{alts}  <meta property="og:type" content="{'article' if p.get('kind') == 'article' else 'website'}">
  <meta property="og:site_name" content="Lottka">
  <meta property="og:title" content="{p['title']}">
  <meta property="og:description" content="{p['description']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="https://lottka.com/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#13202e">
  <link rel="icon" href="/icon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <script type="application/ld+json">
{schema(p)}
  </script>
  <style>{STYLE}</style>
  <script src="/js/consent.js" defer></script>
</head>
<body>
{FLOCK}
  <header class="top">
    <div class="wrap">
      <nav class="nav" aria-label="Main">
        {LOGO}
        <div class="links">
{nav}
        </div>
      </nav>
    </div>
  </header>
  <main>
    <div class="wrap narrow">
<p class="crumbs">{crumbs_html}</p>
<article class="doc">
<h1>{p['h1']}</h1>
{p['body'].strip()}
{faq_html}
{CTA[lang] if not p.get('no_cta') else ''}
</article>
    </div>
  </main>
  <footer>
    <div class="wrap">
      <div class="row">
        {LOGO}
        <nav class="legal" aria-label="More">
{foot}
        </nav>
      </div>
      <p class="company"><a href="/legal/#company">{'Company details' if lang == 'en' else 'Dane firmy'}</a></p>
    </div>
  </footer>
</body>
</html>
"""


def write_sitemap():
    existing = [
        ("/", "2026-12-16"), ("/recruitment-crm-small-agency/", "2026-12-16"),
        ("/starting-a-recruitment-agency/", "2026-12-16"), ("/roi/", "2026-11-16"), ("/pricing/", "2026-12-16"),
        ("/security/", "2026-11-02"), ("/au/privacy/", "2026-11-02"), ("/au/terms/", "2026-11-02"),
        ("/eu/privacy/", "2026-11-02"), ("/eu/terms/", "2026-11-02"), ("/legal/", "2026-11-02"),
        ("/legal/dpa/", "2026-11-02"), ("/legal/refunds/", "2026-11-02"), ("/legal/subprocessors/", "2026-11-02"),
        ("/nz/privacy/", "2026-11-02"), ("/nz/terms/", "2026-11-02"), ("/uk/privacy/", "2026-11-02"),
        ("/uk/terms/", "2026-11-02"), ("/us/privacy/", "2026-11-19"), ("/us/terms/", "2026-11-19"),
    ]
    rows = existing + [(p["path"], p.get("modified", LAUNCHED)) for p in PAGES]
    try:  # the video library (tools/videos) keeps its pages in the sitemap too
        import importlib.util
        vb = os.path.join(os.path.dirname(__file__), "..", "videos", "build.py")
        spec = importlib.util.spec_from_file_location("video_build", vb)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        rows += mod.sitemap_rows()
    except FileNotFoundError:
        pass
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    out += ['  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>' % (SITE, path, lm) for path, lm in rows]
    out.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write("\n".join(out) + "\n")


def main():
    for p in PAGES:
        d = os.path.join(ROOT, p["path"].strip("/"))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(render(p))
        print("wrote", p["path"])
    write_sitemap()
    print("wrote /sitemap.xml")


if __name__ == "__main__":
    main()

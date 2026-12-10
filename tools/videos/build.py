"""Builds the video library: /videos/ and /videos/<slug>/ from tools/videos/content.py.

Run from the repo root:  python3 tools/videos/build.py
Uses the page template from tools/seo/build.py. Adds its pages to sitemap.xml.
Videos play from YouTube's privacy-enhanced player, and only after the visitor presses play.
"""
import html
import json
import os
import sys

import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
SEO_DIR = os.path.join(HERE, "..", "seo")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_videos = _load("video_content", os.path.join(HERE, "content.py"))
GROUPS, VIDEOS = _videos.GROUPS, _videos.VIDEOS
sys.path.insert(0, SEO_DIR)  # so tools/seo/build.py finds its own content.py
seo = _load("seo_build", os.path.join(SEO_DIR, "build.py"))

ROOT = seo.ROOT
SITE = seo.SITE
UPDATED = "2026-12-10"
TRANSCRIPTS = json.load(open(os.path.join(HERE, "transcripts.json"), encoding="utf-8"))
GROUP = {g[0]: g for g in GROUPS}
CHANNEL = "https://www.youtube.com/channel/UCjKrpdBnOdCpGQyG1_ZC_qQ"

EXTRA_CSS = """
    .doc .player { position: relative; aspect-ratio: 16 / 9; border-radius: 16px; overflow: hidden; background: var(--navy); margin: 22px 0 8px; box-shadow: 0 24px 60px rgb(19 32 46 / 14%); }
    .player button { all: unset; cursor: pointer; position: absolute; inset: 0; display: block; }
    .player img, .player iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; object-fit: cover; }
    .play { position: absolute; left: 50%; top: 50%; width: 80px; height: 80px; margin: -40px 0 0 -40px; border-radius: 50%; background: #e8742c; box-shadow: 0 14px 34px rgb(19 32 46 / 35%); display: grid; place-items: center; transition: transform .15s ease; }
    .player button:hover .play, .player button:focus-visible .play { transform: scale(1.08); }
    .play svg { width: 30px; height: 30px; margin-left: 5px; fill: #fff; }
    .yt-note { font-size: 13px; color: var(--muted); margin: 0 0 18px; }
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 22px; margin: 18px 0 8px; }
    .card { display: block; text-decoration: none; background: #fff; border: 1px solid var(--line); border-radius: 14px; overflow: hidden; transition: transform .15s ease, box-shadow .15s ease; }
    .card:hover, .card:focus-visible { transform: translateY(-2px); box-shadow: 0 14px 30px rgb(19 32 46 / 12%); }
    .card .thumb { position: relative; aspect-ratio: 16 / 9; background: var(--cream); }
    .card .thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .card .len { position: absolute; right: 8px; bottom: 8px; background: rgb(19 32 46 / 85%); color: #fff; font-size: 12px; font-weight: 600; padding: 2px 7px; border-radius: 6px; }
    .card .txt { padding: 12px 14px 14px; }
    .card strong { display: block; font-family: var(--display); font-size: 16px; line-height: 1.25; letter-spacing: -0.015em; color: var(--navy); }
    .card span.s { display: block; font-size: 14px; line-height: 1.45; color: var(--muted); margin-top: 6px; }
    .doc .group-intro { color: var(--muted); margin: 0; }
    .transcript p { margin: 0 0 10px; }
"""

PLAY_SCRIPT = """<script>
  document.querySelectorAll('.player button[data-yt]').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0';
      f.title = b.dataset.title;
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.allowFullscreen = true;
      b.replaceWith(f);
    });
  });
</script>"""

PLAY_ICON = '<span class="play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg></span>'


def esc(s):
    return html.escape(s, quote=True)


def length(secs):
    return "%d:%02d" % divmod(secs, 60)


def spoken_length(secs):
    m, s = divmod(secs, 60)
    return ("%d minute%s %d seconds" % (m, "" if m == 1 else "s", s)) if m else "%d seconds" % s


def thumb(v):
    base = "/img/product-tour" if v["slug"] == "product-tour" else "/img/videos/" + v["slug"]
    return base + ".webp", base + ".jpg"


def picture(v, eager=False):
    webp, jpg = thumb(v)
    w, h = (1280, 720) if v["slug"] == "product-tour" else (640, 360)
    return ('<picture><source srcset="%s" type="image/webp"><img src="%s" width="%d" height="%d" alt="" %s></picture>'
            % (webp, jpg, w, h, 'fetchpriority="high"' if eager else 'loading="lazy"'))


def card(v):
    return ('<a class="card" href="/videos/%s/"><div class="thumb">%s<span class="len">%s</span></div>'
            '<div class="txt"><strong>%s</strong><span class="s">%s</span></div></a>'
            % (v["slug"], picture(v), length(v["secs"]), esc(v["title"]), esc(v["summary"])))


def video_schema(v):
    _, jpg = thumb(v)
    d = {"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"] + " | Lottka",
         "description": v["summary"], "thumbnailUrl": SITE + jpg, "uploadDate": "2026-12-09",
         "duration": "PT%dM%dS" % divmod(v["secs"], 60),
         "embedUrl": "https://www.youtube-nocookie.com/embed/" + v["yt"],
         "contentUrl": "https://www.youtube.com/watch?v=" + v["yt"],
         "publisher": {"@type": "Organization", "name": "Lottka", "url": SITE + "/"}}
    if v["script"]:
        d["transcript"] = " ".join(TRANSCRIPTS[v["script"]])
    return d


def finish(page_html, extra_schema=None, wide=False):
    page_html = page_html.replace("</style>", EXTRA_CSS + "  </style>", 1)
    if extra_schema:
        tag = '  <script type="application/ld+json">\n%s\n  </script>\n' % json.dumps(extra_schema, ensure_ascii=False, indent=1)
        page_html = page_html.replace('  <script src="/js/consent.js"', tag + '  <script src="/js/consent.js"', 1)
    if wide:
        page_html = page_html.replace('<div class="wrap narrow">', '<div class="wrap">', 1)
    return page_html.replace("</body>", PLAY_SCRIPT + "\n</body>", 1)


def video_page(v):
    g = GROUP[v["group"]]
    siblings = [o for o in VIDEOS if o["group"] == v["group"] and o is not v][:4]
    parts = ['<p class="sub">%s · <a href="/videos/#%s">%s</a></p>' % (length(v["secs"]), g[0], esc(g[1])),
             '<div class="player"><button type="button" data-yt="%s" data-title="%s" aria-label="Play %s (%s)">%s%s</button></div>'
             % (v["yt"], esc(v["title"]), esc(v["title"]), spoken_length(v["secs"]), picture(v, eager=True), PLAY_ICON),
             '<p class="yt-note">Plays from YouTube. Nothing loads until you press play.</p>',
             "<p>%s</p>" % esc(v["summary"])]
    if v["script"]:
        parts.append('<h2>Transcript</h2>\n<div class="transcript">%s</div>'
                     % "\n".join("<p>%s</p>" % esc(l) for l in TRANSCRIPTS[v["script"]]))
    if v.get("links"):
        parts.append("<h2>Read more</h2>\n<ul>%s</ul>" % "".join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t in v["links"]))
    if siblings:
        parts.append('<h2>More in %s</h2>\n<div class="grid">%s</div>' % (esc(g[1]), "\n".join(card(o) for o in siblings)))
    parts.append('<p><a href="/videos/">All Lottka videos</a></p>')
    p = {"path": "/videos/%s/" % v["slug"],
         "title": "%s: video | Lottka" % v["title"],
         "description": v["summary"],
         "crumb": v["title"], "crumbs": [("Videos", "/videos/")],
         "h1": v["title"], "body": "\n".join(parts), "modified": UPDATED}
    return p, finish(seo.render(p), video_schema(v))


def index_page():
    parts = ['<p class="sub">Short videos of what Lottka does, each under a minute, plus the full product tour. Pick a topic, or start with the tour.</p>']
    for key, name, intro in GROUPS:
        vs = [v for v in VIDEOS if v["group"] == key]
        parts.append('<h2 id="%s">%s</h2>\n<p class="group-intro">%s</p>\n<div class="grid">%s</div>'
                     % (key, esc(name), esc(intro), "\n".join(card(v) for v in vs)))
    parts.append('<p>You can also watch them all <a href="%s" target="_blank" rel="noopener">on YouTube</a>.</p>' % CHANNEL)
    p = {"path": "/videos/", "title": "Lottka video guides: the recruitment CRM and ATS in short videos",
         "description": "Short videos of everything Lottka does: finding business, floats, CV formatting, outreach, temp and contract, placements and setup.",
         "crumb": "Videos", "h1": "Video guides", "body": "\n".join(parts), "modified": UPDATED}
    items = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": SITE + "/videos/%s/" % v["slug"]} for i, v in enumerate(VIDEOS)]}
    return p, finish(seo.render(p), items, wide=True)


def write(path, text):
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(text)


def pages():
    return [index_page()] + [video_page(v) for v in VIDEOS]


def sitemap_rows():
    return [(p["path"], p["modified"]) for p, _ in pages()]


def main():
    for p, text in pages():
        write(p["path"], text)
        print("wrote", p["path"])
    # add any missing video URLs to sitemap.xml without touching the rest
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    rows = "".join('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (SITE, path, lm)
                   for path, lm in sitemap_rows() if "<loc>%s%s</loc>" % (SITE, path) not in sm)
    if rows:
        sm = sm.replace("</urlset>", rows + "</urlset>")
        open(sm_path, "w", encoding="utf-8").write(sm)
        print("added", rows.count("<url>"), "to sitemap.xml")


if __name__ == "__main__":
    main()

"""Builds the site from content.json.  Run:  python3 build.py

All the text is in content.json, which the Portfolio Editor app on Borhan's Mac also reads and writes.
Options, used by the app:  --content FILE  --out FOLDER  --edit (adds the marks the app needs to make text editable; never publish that output)
"""
import argparse, datetime, hashlib, html, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
args = argparse.ArgumentParser()
args.add_argument("--content", default=str(ROOT / "content.json"))
args.add_argument("--out", default=str(ROOT))
args.add_argument("--edit", action="store_true")
args = args.parse_args()
OUT, EDIT = pathlib.Path(args.out), args.edit
VERSION = hashlib.md5(b"".join((ROOT / f).read_bytes() for f in ("style.css", "site.js", "visitors.js", "assets/world.json"))).hexdigest()[:8]  # stops browsers from using old copies of these files
TODAY = datetime.date.today()
UPDATED = f"{TODAY:%B} {TODAY.day}, {TODAY.year}"  # footer date, set each time the site is built

# ---------- Content ----------
def esc(x): return html.escape(str(x), quote=False)
def attr(x): return html.escape(str(x))

class Node:
    """A piece of content.json that knows where it is. t() is plain text, r() is text that may hold links, bold and italics."""
    def __init__(self, value, path=""): self.value, self.path = value, path
    def at(self, k): return f"{self.path}.{k}" if self.path else str(k)
    def v(self, k, default=""):
        x = self.value.get(k, default)
        return default if x is None else x
    def a(self, k): return attr(self.v(k))
    def node(self, k): return Node(self.value[k], self.at(k))
    def all(self, k): return [Node(x, f"{self.at(k)}.{i}") for i, x in enumerate(self.v(k, []))]
    def mark(self, x, path, rich): return f'<ed-t data-e="{path}"{" data-r" if rich else ""}>{x}</ed-t>' if EDIT else x
    def t(self, k): return self.mark(esc(self.v(k)), self.at(k), False)
    def r(self, k): return self.mark(self.v(k), self.at(k), True)
    def me(self, rich=False): return self.mark(self.value if rich else esc(self.value), self.path, rich)  # for lists of plain strings
    def item(self): return f' data-i="{self.path}"' if EDIT else ""  # something that can be moved, copied and deleted
    def list(self, k, order=""): return f' data-l="{self.at(k)}"{f""" data-order="{order}" """ if order else ""}' if EDIT else ""
    def pic(self, k="img"): return f' data-img="{self.path}" data-key="{k}"' if EDIT else ""

C = Node(json.loads(pathlib.Path(args.content).read_text(encoding="utf-8")))
SITE = C.node("site")
NAME, URL, ANALYTICS = esc(SITE.v("name")), SITE.v("address"), SITE.v("analytics")
TOPICS = {t.v("key"): t for t in C.all("topics")}

# ---------- Icons ----------
def ic(d, extra=""):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{d}{extra}</svg>'
I = dict(
    mail=ic('<path d="M3 6h18v12H3zM3 7l9 7 9-7"/>'),
    cap=ic('<path d="M2 9l10-5 10 5-10 5zM6 11.5V16c3 3 9 3 12 0v-4.500M22 9v6"/>'),
    card=ic('<path d="M3 5h18v14H3zM14 10h4M14 14h4M6 16c.5-2.500 5.500-2.500 6 0"/><circle cx="9" cy="10.500" r="2"/>'),
    file=ic('<path d="M6 3h8l4 4v14H6zM14 3v4h4M12 11v6M9.500 14.500L12 17l2.500-2.500"/>'),
    spark=ic('<path d="M10 4l1.800 5.200L17 11l-5.200 1.800L10 18l-1.800-5.200L3 11l5.200-1.800zM18 4v4M16 6h4M18.500 16v4M16.500 18h4"/>'),
    work=ic('<path d="M3 8h18v11H3zM9 8V5h6v3M3 13h18"/>'),
    news=ic('<path d="M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2h-1M7.500 9h6M7.500 12.500h6M7.500 16h4"/>'),
    paper=ic('<path d="M6 3h9l4 4v14H6zM15 3v4h4M9 11h7M9 14.500h7M9 18h4"/>'),
    report=ic('<path d="M5 3h14v18H5zM9 17v-4M12 17V8M15 17v-6"/>'),
    talk=ic('<path d="M3 4h18M5 4v11h14V4M12 15v3M8 21l4-3 4 3M9 11l2-2 2 1.500 2.500-3"/>'),
    quote=ic('<path d="M9 9h11v11H9zM5 15H4V4h11v1"/>'),
    link=ic('<path d="M9 15l6-6M8 11l-2.500 2.500a3.500 3.500 0 0 0 5 5L13 16M11 8l2.500-2.500a3.500 3.500 0 0 1 5 5L16 13"/>'),
    code=ic('<path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/>'),
    play=ic('<path d="M7 5l12 7-12 7z"/>'),
    moon=ic('<path d="M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500z"/>'),
    linkedin='<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zm1.700 6.800V18h2.600V9.800zM7 5.700a1.500 1.500 0 1 0 0 3 1.500 1.500 0 0 0 0-3zM10 9.800V18h2.600v-4.300c0-2.200 2.800-2.300 2.800 0V18H18v-5c0-3.900-4.200-3.800-5.400-1.900V9.800z"/></svg>',
    github='<svg viewBox="0 0 16 16" aria-hidden="true" fill="currentColor"><path d="M8 0C3.580 0 0 3.580 0 8c0 3.540 2.290 6.530 5.470 7.590.4.070.550-.170.550-.380 0-.190-.010-.820-.010-1.490-2.010.370-2.530-.490-2.690-.940-.090-.230-.480-.940-.820-1.130-.280-.150-.680-.520-.010-.530.630-.010 1.080.580 1.230.820.720 1.210 1.870.870 2.330.660.070-.520.280-.870.510-1.070-1.780-.200-3.640-.890-3.640-3.950 0-.870.310-1.590.820-2.150-.080-.200-.360-1.020.080-2.120 0 0 .670-.210 2.200.820.640-.180 1.320-.270 2-.270s1.360.090 2 .270c1.530-1.040 2.200-.820 2.200-.820.440 1.100.160 1.920.080 2.120.510.560.820 1.270.820 2.150 0 3.070-1.870 3.750-3.650 3.950.290.250.540.730.540 1.480 0 1.070-.010 1.930-.010 2.200 0 .210.150.460.550.380A8.010 8.010 0 0 0 16 8c0-4.420-3.580-8-8-8z"/></svg>',
    orcid='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="currentColor"/><text x="12" y="16" font-family="Arial,sans-serif" font-weight="700" font-size="11" text-anchor="middle" class="kn">iD</text></svg>',
)

def icon(name): return I.get(name, I["link"])

# ---------- Building blocks ----------
def page(p, body):
    file = p.v("file"); home = p.v("kind") == "home"
    nav = "".join(f'<a{m.item()} href="{m.a("link")}"{" aria-current=page" if m.v("link") == (p.v("menu") or file) else ""}>{m.t("text")}</a>' for m in C.all("menu"))
    full = NAME if home else f'{esc(p.v("title"))} | {NAME}'
    desc = p.a("desc")
    url = URL + ("" if home else file)
    (OUT / file).write_text(f"""<!DOCTYPE html>
<html lang="en" data-design="photo">
<head>
<meta charset="utf-8">
<title>{full}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{desc}">
<meta property="og:title" content="{attr(html.unescape(full))}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}{SITE.a("share_image")}">
<link rel="canonical" href="{url}">
<link rel="icon" href="{SITE.a("icon")}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400..700;1,400..700&display=swap">
<link rel="stylesheet" href="style.css?v={VERSION}">
<script>if(location.hostname==='borhanmukto.github.io'){{const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id={ANALYTICS}';document.head.append(s);window.dataLayer=[];window.gtag=function(){{dataLayer.push(arguments)}};gtag('js',new Date());gtag('config','{ANALYTICS}',{{allow_google_signals:false,allow_ad_personalization_signals:false}})}}</script>
<script>try{{const t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch{{}}</script>
{EDIT_STYLE if EDIT else ""}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div><a class="name" href="index.html">{SITE.t("name")}</a><nav aria-label="Main"{C.list("menu")}>{nav}</nav><button type="button" class="theme" aria-label="Switch between light and dark">{I['moon']}</button></div></header>
<main id="main">
{body}
</main>
<footer class="foot"><h2>{SITE.t("footer_title")}</h2><p>{SITE.r("footer_text")}</p>{social()}<p class="small">© {TODAY.year} {NAME}. Last updated {UPDATED}.</p></footer>
<script src="site.js?v={VERSION}"></script>
</body>
</html>
""", encoding="utf-8")

# In the app each section of the Bio and CV pages gets a wrapper, so the rules that depend on neighbours are repeated here.
EDIT_STYLE = """<style>ed-s{display:block}.bio ed-s:not(:first-child)>.ih:first-child{margin-top:44px}.bio ed-s>p{max-width:42em}.bio ed-s>p+p{margin-top:28px}</style>
"""

def social():
    return f'<ul class="social"{SITE.list("social")}>' + "".join(f'<li{s.item()}><a href="{s.a("url")}" aria-label="{s.a("name")}" title="{s.a("name")}">{icon(s.v("icon"))}</a></li>' for s in SITE.all("social")) + "</ul>"

def links(n, k="links"):
    return "".join(f'<a{l.item()} href="{l.a("url")}">{icon(l.v("icon"))}{l.t("text")}</a>' for l in n.all(k))

def size(n): return f' width="{n.a("w")}" height="{n.a("h")}"' if n.v("w") and n.v("h") else ""

def paper_url(p): return attr(p.v("url") or (f'https://doi.org/{p.v("doi")}' if p.v("doi") else ""))

def paper_acts(p):
    url = paper_url(p)
    out = f'<a href="{url}">{I["file"]}{"Report" if p.v("kind") == "Report" else "Article"}</a>' if url else ""
    return out + (f'<button type="button" data-bib="{p.a("bib")}">{I["quote"]}<span>Cite</span></button>' if p.v("bib") else "")

def about(p):
    t = TOPICS.get(p.v("topic"))
    return f'<a href="{t.a("page")}">{I["link"]}About this work</a>' if t else ""

def choose(n):
    """The papers a section shows. Each section keeps its own order; papers it doesn't know yet come first."""
    kinds, topic, order = n.v("kinds"), n.v("topic"), n.v("order", [])
    found = [p for p in C.all("papers") if (not kinds or p.v("kind") in kinds) and (not topic or p.v("topic") == topic)]
    return sorted(found, key=lambda p: order.index(p.v("id")) if p.v("id") in order else -1)

def paper(p):
    t = f'<span class="t">{p.t("title")}</span>'
    lead = f'{p.r("authors")} ({p.t("year")}). {t}' if p.v("authors") else f'{t} ({p.t("year")})'
    acts = paper_acts(p)
    return f'<li{p.item()}><p>{lead}. {p.r("venue")}.</p>{f"""<p class="acts">{acts}</p>""" if acts else ""}</li>'

def papers(n):
    return f'<ul class="papers"{C.list("papers", n.at("order"))}>' + "\n".join(paper(p) for p in choose(n)) + "</ul>"

KINDS = {"Journal": ("Journal article", "paper"), "Report": ("Technical report", "report"), "Presentation": ("Conference presentation", "talk"), "Conference": ("Conference paper", "talk"), "Preprint": ("Preprint", "paper"), "Thesis": ("Thesis", "cap"), "Book": ("Book chapter", "paper")}
def timeline(n):
    """Publications page: one marker per paper, with a drawing of its topic."""
    out = ""
    for p in choose(n):
        kind, mark = KINDS.get(p.v("kind"), (esc(p.v("kind")), "paper"))
        url = paper_url(p)
        title = f'<a href="{url}">{p.t("title")}</a>' if url else p.t("title")
        art = f'<img{p.pic("art")} src="{p.a("art")}" alt="" width="640" height="720">' if p.v("art") else ""
        out += f'<li{p.item()}><span class="dot">{I[mark]}</span><div><p class="when">{p.t("date" if p.v("date") else "year")}<span>{kind}</span></p><h2>{title}</h2><p>{p.r("authors")}</p><p class="small">{p.r("venue")}</p><p class="acts">{paper_acts(p)}{about(p)}</p></div>{art}</li>'
    return f'<ol class="line"{C.list("papers", n.at("order"))}>{out}</ol>'

def feature(n):
    t = TOPICS.get(n.v("topic"))
    if not t: return ""
    found = sorted((p for p in C.all("papers") if p.v("topic") == n.v("topic")), key=lambda p: p.v("kind") != "Journal")
    page_ = t.a("page")
    title, by = (found[0].t("title"), f'<p class="by">{found[0].v("venue").split(",")[0]}, {esc(found[0].v("year"))}</p>') if found else (t.t("name"), "")
    return f"""<article class="card"{n.item()}><a href="{page_}" tabindex="-1" aria-hidden="true"><img{t.pic("art")} src="{t.a("art")}" alt="" width="640" height="720"></a><div><p class="tag">{t.t("name")}</p><h3><a href="{page_}">{title}</a></h3><p>{t.r("line")}</p>{by}<p><a class="go" href="{page_}">Read more</a></p></div></article>"""

def card(n):
    title = f'<a href="{n.a("link")}">{n.t("title")}</a>' if n.v("link") else n.t("title")
    img = f'<img{n.pic()} src="{n.a("img")}" alt="{n.a("alt")}"{size(n)}>' if n.v("img") else ""
    text = f'<p>{n.r("text")}</p>' if n.v("text") or EDIT else ""
    acts = f'<p class="acts"{n.list("links")}>{links(n)}</p>' if n.v("links") else ""
    return f'<article class="card"{n.item()}>{img}<div><h3>{title}</h3>{text}{acts}</div></article>'

def duties(job, funding=False):
    out = ""
    for d in job.all("projects"):
        if d.v("name"):
            t = f'<a href="{d.a("url")}">{d.r("name")}</a>' if d.v("url") else d.r("name")
            out += f'<h4{d.item()}>{t}{", " + d.t("funding") if funding and d.v("funding") else ""}</h4>'
        if d.v("points"):
            out += f"<ul class='pts'{d.list('points')}>" + "".join(f"<li{x.item()}>{x.me(True)}</li>" for x in d.all("points")) + "</ul>"
    return out

def cgpa(d, cv=False):
    return f'. CGPA&nbsp;{d.t("cgpa")}' if d.v("cgpa") and (cv or d.v("everywhere")) else ""

def cv_paper(p):
    where = f' doi:{esc(p.v("doi"))}' if p.v("doi") else " " + esc(p.v("url").replace("https://", "", 1)) if p.v("url") else ""
    return f'<li{p.item()}><p>{p.t("year")}</p><p>{p.r("authors") + ". " if p.v("authors") else ""}{p.t("title")}. {p.r("venue")}.{where}</p></li>'

def video(b):
    u = b.v("url")
    tube = next((u.split(s, 1)[1].split("&")[0].split("?")[0] for s in ("youtube.com/watch?v=", "youtu.be/", "youtube.com/shorts/") if s in u), "")
    return (f'<iframe src="https://www.youtube-nocookie.com/embed/{attr(tube)}" title="{b.a("caption") or "Video"}" style="width:100%;aspect-ratio:16/9;border:0;border-radius:12px" loading="lazy" allowfullscreen></iframe>' if tube
        else f'<video src="{attr(u)}" controls preload="metadata" style="width:100%;border-radius:12px"></video>')

def block(b):
    """One block of a text section."""
    t = b.v("t"); caption = f'<figcaption>{b.r("caption")}</figcaption>' if b.v("caption") or EDIT else ""
    if t == "p": return f'<p{b.item()}>{b.r("html")}</p>'
    if t == "h2": return f'<h2{b.item()}>{b.t("text")}</h2>'
    if t == "list": return f'<div{b.item()}><ul class="pts"{b.list("items")}>' + "".join(f"<li{x.item()}>{x.me(True)}</li>" for x in b.all("items")) + "</ul></div>"
    if t == "photo": return f'<figure{b.item()}><img class="pic"{b.pic()} src="{b.a("img")}" alt="{b.a("alt")}"{size(b)}{""" style="height:auto" """ if b.v("whole") else ""}>{caption}</figure>'
    if t == "video": return f'<figure{b.item()}>{video(b)}{caption}</figure>'
    if t == "links": return f'<p class="acts"{b.item()}{b.list("links")}>{links(b)}</p>'
    if t == "button":
        save = f' download="{b.a("download")}"' if b.v("download") else ""
        return f'<p{b.item()}><a class="btn" href="{b.a("url")}"{save}>{icon(b.v("icon"))}{b.t("text")}</a></p>'
    if t == "papers": return papers(b) if not EDIT else f"<div{b.item()}>{papers(b)}</div>"
    if t == "compare":
        return f'\n<figure{b.item()}><div class="cores"{b.list("items")}>' + "".join(f'<div{x.item()}><img{x.pic()} src="{x.a("img")}"{size(x)} alt="{x.a("alt")}"><b>{x.t("big")}</b>{x.t("label")}</div>' for x in b.all("items")) + f"</div>{caption}</figure>\n"
    raise SystemExit(f"Unknown kind of block: {t}")

def visitors(s):
    """Visitor numbers at the end of the Bio page, as saved in visitors.json. visitors.js draws the map and the graph and runs the switches."""
    d = json.loads((ROOT / "visitors.json").read_text(encoding="utf-8")); t = d["total"]
    month = lambda m: datetime.date.fromisoformat(m + "-01").strftime("%B %Y")
    small = lambda note: f"<small>{note}</small>" if note else ""
    row = lambda name, n, note="": f"<li><span>{name}{small(note)}</span><b>{n:,}</b></li>"
    region = lambda x: x[:-len(" Division")] if x.endswith(" Division") else x
    countries = "".join(row(n, c) for _, n, c in t["countries"])
    cities = "".join(row(c[0], c[3], "" if region(c[1]) == c[0] else region(c[1])) for c in t["cities"])
    table = "".join(f"<tr><th scope='row'>{month(m)}</th><td>{u}</td><td>{v}</td></tr>" for m, u, v in t["graph"])
    stats = "".join(f'<div><dt{when}>{label}</dt><dd data-n="{k}">{n:,}</dd></div>' for k, label, n, when in [
        ("visitors", "Visitors since " + month(d["since"]), t["visitors"], ' data-n="when"'), ("views", "Page views", t["views"], ""),
        ("countries", "Countries", len(t["countries"]), ""), ("cities", "Cities", len(t["cities"]), "")])
    return f"""<section class="sec tint visits" id="visitors"{s.item()}><div class="bar"><h2>{s.t("title")}</h2><div class="pick span" role="group" aria-label="Time"><button type="button" aria-pressed="false" data-span="month">Last month</button><button type="button" aria-pressed="false" data-span="year">Last year</button><button type="button" aria-pressed="true" data-span="total">Total</button></div></div>
<dl class="stats">{stats}</dl>
<div class="panel where"><div class="map" role="group" aria-label="World map of visitors by city. The lists have the same numbers."><div class="zoom"><button type="button" data-zoom="in" aria-label="Zoom in">+</button><button type="button" data-zoom="out" aria-label="Zoom out" disabled>−</button><button type="button" data-zoom="all" disabled>World</button></div></div><div class="places"><h3>Countries</h3><ul class="countries">{countries}</ul><h3>Cities</h3><ul class="cities" tabindex="-1">{cities}</ul></div></div>
<div class="panel"><div class="bar"><h3>Month by month</h3><div class="pick show" role="group" aria-label="Show"><button type="button" aria-pressed="true" data-k="1">Visitors</button><button type="button" aria-pressed="false" data-k="2">Page views</button></div></div><div class="graph" role="img" aria-label="Column graph. The table below it has the numbers."></div><details><summary>Show as a table</summary><table><thead><tr><th scope="col">Month</th><th scope="col">Visitors</th><th scope="col">Page views</th></tr></thead><tbody>{table}</tbody></table></details></div>
<p class="credit">From Google Analytics</p></section>
<script src="visitors.js?v={VERSION}" defer></script>"""

# ---------- Sections ----------
def body(s, where):
    """The inside of a section, without its heading. where is "bio", "cv" or "page"."""
    kind, cv = s.v("type"), where == "cv"
    if kind in ("text", "article"): return "".join(block(b) for b in s.all("blocks"))
    if kind == "degrees" and cv:
        return f'<ul class="rows dated"{C.list("degrees")}>' + "".join(f'<li{d.item()}><p>{d.t("when")}</p><div><h3>{d.t("title")}</h3><p>{d.t("org")}{cgpa(d, True)}</p></div></li>' for d in C.all("degrees")) + "</ul>"
    if kind == "degrees":
        return f'<ul class="edu"{C.list("degrees")}>' + "".join(f'<li class="card"{d.item()}><span>{I["cap"]}</span><div><h3>{d.t("title")}</h3><p class="small">{d.t("when")}</p><p>{d.t("org")}{cgpa(d)}</p></div></li>' for d in C.all("degrees")) + "</ul>"
    if kind == "jobs" and cv:
        return f'<ul class="rows dated"{C.list("jobs")}>' + "".join(f'<li{j.item()}><p>{j.t("when")}</p><div><h3>{j.t("title")}</h3><p>{j.t("employer")}</p>{duties(j, True)}</div></li>' for j in C.all("jobs")) + "</ul>"
    if kind == "jobs":
        return f'<ul class="jobs"{C.list("jobs")}>' + "".join(f'<li{j.item()}><p class="when">{j.t("when")}</p><h3>{j.t("org")}</h3><p>{j.t("title")}</p></li>' for j in C.all("jobs")) + "</ul>"
    if kind == "chips": return f'<ul class="chips"{s.list("items")}>' + "".join(f"<li{x.item()}>{x.me()}</li>" for x in s.all("items")) + "</ul>"
    if kind == "featured": return f'<div class="cards two"{s.list("items")}>' + "".join(feature(x) for x in s.all("items")) + "</div>"
    if kind == "news": return f'<ul class="news"{s.list("items")}>' + "".join(f"<li{x.item()}><p class='when'>{x.t('when')}</p><p>{x.r('text')}</p></li>" for x in s.all("items")) + "</ul>"
    if kind in ("tools", "cards"):
        n, k = (C, "tools") if kind == "tools" else (s, "items")
        if cv: return f'<ul class="rows"{n.list(k)}>' + "".join(f'<li{x.item()}><p>{x.t("title")}</p><p>{x.r("text")}</p></li>' for x in n.all(k)) + "</ul>"
        return f'<div class="cards {"two" if s.v("columns") == 2 else "three"}"{n.list(k)}>' + "".join(card(x) for x in n.all(k)) + "</div>"
    if kind == "photos":
        lead = f'<p class="lead">{s.r("lead")}</p>' if s.v("lead") or EDIT else ""
        return lead + f'<div class="trips"{s.list("items")}>' + "".join(f'<figure{x.item()}><img{x.pic()} src="{x.a("img")}" alt="{x.a("alt")}"{size(x)} loading="lazy"><figcaption>{x.r("caption")}</figcaption></figure>' for x in s.all("items")) + "</div>"
    if kind == "rows" and s.v("dated"):
        return f'<ul class="rows dated"{s.list("items")}>' + "".join(f'<li{x.item()}><p>{x.t("when")}</p><div><h3>{x.t("title")}</h3><p>{x.r("text")}</p></div></li>' for x in s.all("items")) + "</ul>"
    if kind == "rows": return f'<ul class="rows"{s.list("items")}>' + "".join(f'<li{x.item()}><p>{x.t("when")}</p><p>{x.r("text")}</p></li>' for x in s.all("items")) + "</ul>"
    if kind == "papers" and cv: return f'<ul class="rows whole dated"{C.list("papers", s.at("order"))}>' + "".join(cv_paper(p) for p in choose(s)) + "</ul>"
    if kind == "papers": return papers(s)
    if kind == "timeline": return timeline(s)
    raise SystemExit(f"Unknown kind of section: {kind}")

def more(s):
    m = s.node("more") if s.v("more") else None
    return f'<p class="mid"><a class="go" href="{m.a("url")}">{m.t("text")}</a></p>' if m else ""

def section(s, i):
    """A full-width section. Every second one gets the tinted background."""
    kind = s.v("type")
    if kind == "visitors": return visitors(s)
    look = "sec" + (" tint" if i % 2 else "") + {"text": " narrow", "news": " narrow", "rows": " narrow", "article": " narrow prose"}.get(kind, "")
    name = f' id="{s.a("id")}"' if s.v("id") else ""
    title = f'<h2>{s.t("title")}</h2>' if s.v("title") else ""
    tag = "article" if kind == "article" else "section"
    return f'<{tag} class="{look}"{name}{s.item()}>{title}{body(s, "page")}{more(s)}</{tag}>'

def wrap(s, inside): return f"<ed-s{s.item()}>{inside}</ed-s>" if EDIT else inside

def bio(s):
    title = f'<h2 class="ih"><span>{icon(s.v("icon") or "spark")}</span>{s.t("title")}</h2>' if s.v("title") else ""
    return wrap(s, title + body(s, "bio") + more(s))

# ---------- Pages ----------
for p in C.all("pages"):
    sections = "\n".join(section(s, i) for i, s in enumerate(p.all("sections"))) if p.v("kind") != "cv" else ""
    if p.v("kind") == "home":
        photo = p.node("photo")
        page(p, f"""<section class="hero"><div class="wrap">
<div class="profile"><img{photo.pic()} src="{photo.a("img")}" alt="{photo.a("alt")}"{size(photo)}><h1>{SITE.t("name")}</h1><p class="role">{p.t("role")}</p><p>{p.r("place")}</p>{social()}</div>
<div class="bio">{chr(10).join(bio(s) for s in p.all("bio"))}</div>
</div></section>
{sections}""")
    elif p.v("kind") == "cv":
        page(p, f"""<article class="cv"><header><div><h1>{SITE.t("name")}</h1><p>{p.t("subtitle")}</p><p class="small">{p.t("contact")}</p></div><a class="btn" href="cv.pdf" download="{SITE.a("cv_download")}">{I['file']}Download PDF</a></header>
{"".join(wrap(s, f'<h2>{s.t("title")}</h2>' + body(s, "cv")) for s in p.all("sections"))}</article>""")
    else:
        intro = f'<p>{p.r("intro")}</p>' if p.v("intro") or EDIT else ""
        page(p, f'<section class="title"><h1>{p.t("heading")}</h1>{intro}</section>{chr(10) if p.v("sections") and p.v("sections")[0]["type"] != "timeline" else ""}{sections}')

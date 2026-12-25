"""Builds the site. Edit the text here, then run:  python build.py"""
import datetime, hashlib, html, json, pathlib
ROOT = pathlib.Path(__file__).parent
VERSION = hashlib.md5((ROOT / "style.css").read_bytes() + (ROOT / "site.js").read_bytes() + (ROOT / "visitors.js").read_bytes() + (ROOT / "assets/world.json").read_bytes()).hexdigest()[:8]  # stops browsers from using old copies of these files
TODAY = datetime.date.today()
UPDATED = f"{TODAY:%B} {TODAY.day}, {TODAY.year}"  # footer date, set each time the site is built
SCHOLAR = "https://scholar.google.com/citations?user=srdoAC8AAAAJ&amp;hl=en"
ORCID = "https://orcid.org/0009-0008-3316-3304"
GITHUB = "https://github.com/borhanmukto"
LINKEDIN = "https://www.linkedin.com/in/borhan-uddin-rabbani"
EMAIL = "borhanr97@gmail.com"
ME = "<strong>Borhan Uddin Rabbani</strong>"

# ---------- Content ----------
PAPERS = [
    dict(title="Monitoring Short-Term Moisture Progression in Superabsorbent Polymer-Modified Mortar Using Hygro-Electrical Measurements",
         authors=f"{ME}, Jung Heum Yeon", venue="<em>Polymers</em>, 18(21), 2609", year=2026, date="October 2026", kind="Journal", topic="moisture",
         doi="10.3390/polym18212609",
         bib="@article{rabbani2026moisture,\n  title={Monitoring Short-Term Moisture Progression in Superabsorbent Polymer-Modified Mortar Using Hygro-Electrical Measurements},\n  author={Rabbani, Borhan Uddin and Yeon, Jung Heum},\n  journal={Polymers},\n  volume={18},\n  number={21},\n  pages={2609},\n  year={2026},\n  doi={10.3390/polym18212609}\n}"),
    dict(title="Data-driven modeling of mechanical properties in polyethylene fiber-based engineered cementitious composites (PE-ECC)",
         authors=f"Md Mehedi Hasan, Md Nasir Uddin, Md Sagar Akon, Abba Bashir, {ME}", venue="<em>Asian Journal of Civil Engineering</em>, 27(9), 4303–4334", year=2026, date="May 2026", kind="Journal", topic="strength",
         doi="10.1007/s42107-026-01724-5",
         bib="@article{hasan2026peecc,\n  title={Data-driven modeling of mechanical properties in polyethylene fiber-based engineered cementitious composites (PE-ECC)},\n  author={Hasan, Md Mehedi and Uddin, Md Nasir and Akon, Md Sagar and Bashir, Abba and Rabbani, Borhan Uddin},\n  journal={Asian Journal of Civil Engineering},\n  volume={27},\n  number={9},\n  pages={4303--4334},\n  year={2026},\n  doi={10.1007/s42107-026-01724-5}\n}"),
    dict(title="Performance of SAP-Modified Mortar in Reducing Water Flow Through Cracks Under Repeated Moisture Exposure",
         authors=f"Aditi Roy, {ME}, Jung Heum Yeon", venue="Presentation at the 18th International Congress on Polymers in Concrete (ICPIC 2026)", year=2026, kind="Presentation", topic="moisture"),
    dict(title="Self-Sealing Concrete to Enhance Durability and Longevity of Coastal Concrete Infrastructure Under Corrosive Environment",
         authors=f"Aditi Roy, {ME}, Jung Heum Yeon", venue="Technical report 2401-01, Texas State University, for the U.S. Department of Transportation", year=2026, date="August 2026", kind="Report", topic="moisture",
         url="https://rosap.ntl.bts.gov/view/dot/94693",
         bib="@techreport{roy2026selfsealing,\n  title={Self-Sealing Concrete to Enhance Durability and Longevity of Coastal Concrete Infrastructure Under Corrosive Environment},\n  author={Roy, Aditi and Rabbani, Borhan Uddin and Yeon, Jung Heum},\n  institution={Texas State University},\n  number={2401-01},\n  year={2026},\n  url={https://rosap.ntl.bts.gov/view/dot/94693}\n}"),
]
TOPICS = {
    "moisture": dict(name="Moisture in mortar", page="moisture.html", art="art-water.svg", alt="Drawing of water moving down through mortar past swollen polymer particles",
                     line="Embedded sensors follow water through mortar, with and without a polymer that swells when wet. After 144 hours the moisture front had reached 51 mm in plain mortar and 43 mm in the mix with polymer."),
    "strength": dict(name="Predicting material strength", page="strength.html", art="art-fibre.svg", alt="Drawing of pale fibers bridging a crack in a cement composite",
                     line="Data-driven models of the mechanical properties of engineered cementitious composites made with polyethylene fibers."),
}
NEWS = [
    ("October 2026", 'New article in <em>Polymers</em> on <a href="moisture.html">monitoring moisture in SAP-modified mortar</a>.'),
    ("August 2026", 'Technical report on <a href="https://rosap.ntl.bts.gov/view/dot/94693">self-sealing concrete for coastal structures</a> released by the U.S. Department of Transportation library.'),
    ("August 2026", "Joined the University of Louisville as a Graduate Fellow and Ph.D. student."),
    ("May 2026", 'Article on <a href="strength.html">modeling PE-ECC properties</a> published online in the <em>Asian Journal of Civil Engineering</em>.'),
]
INTERESTS = ["Cement-based materials", "Superabsorbent polymers", "Biochar composites", "Machine learning", "Large language models"]
TOOLS = [
    ("LC3 strength predictor", "LC3-Concrete", "Predicts the compressive strength of limestone calcined clay cement mixes, one at a time or from a spreadsheet. It warns when a mix falls outside the range the models were trained on."),
    ("Ohaus serial data logger", "OHAUS-Serial_Data_Logger", "Records live readings from a lab scale straight to Excel."),
    ("Desorption test data analysis", "desorption-test-data-analysis", "Cleans, combines and time-averages raw scale data from desorption tests."),
]
DRIVE = "https://drive.google.com/file/d/%s/view"
APPS = [
    ("RAG chatbot", "chat-pdf.jpg", "Chat with your PDFs app with upload and question fields", "Answers questions from a folder of PDFs using a language model.", "10xZHu4ud5kbQaEi9mKrVn3Vt9J1DXR7d"),
    ("Domain-specific chatbot", "dataset-builder.jpg", "Fine-tune Dataset Builder for Llama-2 chat screen", "A custom OpenAI chatbot that helps build fine-tuning data for Llama 2.", "1TC17nKC_NzfvgjNVGducXWR9R22lfIGi"),
    ("Keyword and topic extraction", "keywords.jpg", "Python notebook that loads PDFs for topic extraction", "Natural language processing that pulls keywords and topics out of PDFs.", "1vU9xiEt8BYODijlc4nYSVmpQN9SCf9za"),
]
KAGGLE = [
    ("Titanic passenger survival prediction", "Kaggle-Titanic-Passenger-Survival-Prediction", "1DUiJJ4xPH5ClFE21XZQ3wbOVbqk_krs_"),
    ("House price prediction using regression", "Kaggle-House-Price-Prediction", "16GGi45-bugCJdqyO_vEcEG9AkYa6Y317"),
]
# Each job: dates, title, short name for the Bio page, full employer for the CV, then projects as (name, funding shown only on the CV, link, bullet points)
JOBS = [
    ("August 2026 to present", "Graduate Fellow", "University of Louisville", "J.B. Speed School of Engineering, Department of Civil and Environmental Engineering, University of Louisville, KY", []),
    ("January 2025 to June 2026", "Graduate Research Assistant", "Texas State University", "Ingram School of Engineering, Texas State University, San Marcos, TX", [
        ("Self-sealing concrete for coastal infrastructure (CREATE, U.S. Department of Transportation)", "$99,942", "https://create.engineering.txst.edu/research/t1/txst-concrete-seal.html", [
            "Characterized superabsorbent polymers (SAP) using SEM and a particle size analyzer.",
            "Analyzed the microstructure of SAP-modified mortar using SEM and MIP.",
            "Measured the mechanical strength of mortars to ASTM C348 and ASTM C349.",
            "Built the test setup and ran experiments on short-term moisture diffusivity in SAP-modified mortars."]),
        ("Static and dynamic test of a 345 kV lattice tower (Lower Colorado River Authority)", "$156,883", "", [
            "Reviewed the literature for the full-scale test of the lattice transmission tower.",
            "Drafted the field test setup plans in AutoCAD."])]),
    ("September 2024 to December 2024", "Graduate Instructional Assistant", "Texas State University", "Ingram School of Engineering, Texas State University, San Marcos, TX", [
        ("", "", "", ["Proctored exams and graded quizzes for CE 4350, Design of Prestressed Concrete Infrastructure."])]),
    ("December 2023 to August 2024", "Jr. Water Resource Engineer", "Indetechs Software Ltd.", "Indetechs Software Ltd., Dhaka, Bangladesh", [
        ("CLIMAS, a climate change citizen engagement toolbox (Horizon Europe)", "", "https://cordis.europa.eu/project/id/101094021", [
            "Developed a retrieval-augmented generation (RAG) pipeline with LangChain and the Llama 2 7B, Mistral 7B and Phi-3.1 mini language models.",
            "Developed local RAG systems with Llama 2 to retrieve data from the project’s work packages.",
            "Developed the methodological framework for a disaster response and prediction web tool using machine learning and natural language processing.",
            "Developed a topic extraction tool and deployed it with Streamlit."]),
        ("C2IMPRESS, Co-Creation Co-Design Framework (Horizon Europe)", "", "https://citizentone.com/it/co-creation-co-design-guideline", [
            "Developed the framework’s toolbox for inclusive disaster management strategies and resilience plans."])]),
    ("January 2022 to July 2022", "Planning Engineer", "Mir Real Estate Ltd.", "Mir Real Estate Ltd., Dhaka, Bangladesh", [
        ("", "", "", [
            "Prepared construction schedules and material plans with project managers and the BOQ and procurement departments.",
            "Supervised construction of reinforced concrete buildings at various project stages.",
            "Worked with structural engineers on drawing reviews and design changes.",
            "Prepared weekly and monthly technical progress reports to track status and flag concerns.",
            "Coordinated site and office teams, and communicated with clients."])]),
]
# Each degree: dates, degree, university, CGPA, and whether the CGPA also shows outside the CV page
DEGREES = [
    ("August 2026 to present", "Ph.D. in Civil Engineering", "University of Louisville", "4.0", True),
    ("August 2024 to July 2026", "M.S. in Civil Engineering", "Texas State University", "3.83/4.0", True),
    ("February 2016 to February 2021", "B.S. in Civil Engineering", "Bangladesh University of Engineering and Technology (BUET)", "3.41/4.0", False),
]
AWARDS = [
    ("Fall 2026 to Summer 2028", "University of Louisville Doctoral Fellowship", "Full tuition and health insurance waiver"),
    ("Fall 2024 and Spring 2025", "Texas State University Graduate Merit Fellowship", "$3,200 and a 50% tuition waiver for academic excellence"),
]
SKILLS = [
    ("Lab methods", "SEM, MIP, particle size analysis, ASTM C348 and C349 strength tests"),
    ("Engineering software", "MIDAS, ETABS, STAAD.Pro, SAP2000, AutoCAD"),
    ("Machine learning", "Python, supervised learning, natural language processing"),
    ("Generative AI", "Large language models, retrieval-augmented generation (RAG), LangChain, Streamlit"),
]

# Travel photos: file in assets, description for screen readers, height at 1000 wide, caption.
TRIPS = [
    ("trip-canyon.jpg", "Borhan on a sandy river bank in front of a deep canyon", 750, "Santa Elena Canyon, Big Bend"),
    ("trip-guadalupe.jpg", "Borhan leaning on the Guadalupe Mountains National Park sign", 750, "Guadalupe Mountains National Park"),
    ("boga-lake.jpg", "Borhan in a hat, holding up a peace sign beside a lake", 665, "Boga Lake, Bangladesh"),
    ("trip-trail.jpg", "Borhan on a trail below a rocky ridge under a blue sky", 750, "On the trail in the Guadalupe Mountains"),
]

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

# ---------- Building blocks ----------
ANALYTICS = "G-52NPL0F02X"  # Google Analytics ID, the same one the earlier Google Site used
NAV = [("index.html", "Bio"), ("index.html#research", "Research"), ("publications.html", "Publications"), ("projects.html", "Projects"), ("cv.html", "CV")]

def page(file, title, desc, body, here=None, script=True):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == (here or file) else ""}>{t}</a>' for h, t in NAV)
    full = "Borhan Uddin Rabbani" if file == "index.html" else f"{title} | Borhan Uddin Rabbani"
    url = "https://borhanmukto.github.io/" + ("" if file == "index.html" else file)
    (ROOT / file).write_text(f"""<!DOCTYPE html>
<html lang="en" data-design="photo">
<head>
<meta charset="utf-8">
<title>{full}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://borhanmukto.github.io/assets/headshot.jpg">
<link rel="canonical" href="{url}">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400..700;1,400..700&display=swap">
<link rel="stylesheet" href="style.css?v={VERSION}">
<script>if(location.hostname==='borhanmukto.github.io'){{const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id={ANALYTICS}';document.head.append(s);window.dataLayer=[];window.gtag=function(){{dataLayer.push(arguments)}};gtag('js',new Date());gtag('config','{ANALYTICS}',{{allow_google_signals:false,allow_ad_personalization_signals:false}})}}</script>
<script>try{{const t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch{{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div><a class="name" href="index.html">Borhan Uddin Rabbani</a><nav aria-label="Main">{nav}</nav><button type="button" class="theme" aria-label="Switch between light and dark">{I['moon']}</button></div></header>
<main id="main">
{body}
</main>
<footer class="foot"><h2>Get in touch</h2><p>For research, collaboration or engineering work, email me at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>{social()}<p class="small">© {TODAY.year} Borhan Uddin Rabbani. Last updated {UPDATED}.</p></footer>
<script src="site.js?v={VERSION}"></script>
</body>
</html>
""")

def social():
    items = [(f"mailto:{EMAIL}", "Email", "mail"), (SCHOLAR, "Google Scholar", "cap"), (ORCID, "ORCID", "orcid"), (GITHUB, "GitHub", "github"), (LINKEDIN, "LinkedIn", "linkedin")]
    return '<ul class="social">' + "".join(f'<li><a href="{u}" aria-label="{n}" title="{n}">{I[i]}</a></li>' for u, n, i in items) + "</ul>"

def head(icon, text):
    return f'<h2 class="ih"><span>{I[icon]}</span>{text}</h2>'

def paper(p, own=False):
    links = ""
    url = p.get("url") or (f'https://doi.org/{p["doi"]}' if p.get("doi") else "")
    if url:
        links = f'<a href="{url}">{I["file"]}{"Report" if p["kind"] == "Report" else "Article"}</a><button type="button" data-bib="{html.escape(p["bib"])}">{I["quote"]}<span>Cite</span></button>'
    if not own:
        links += f'<a href="{TOPICS[p["topic"]]["page"]}">{I["link"]}About this work</a>'
    t = f'<span class="t">{p["title"]}</span>'
    lead = f'{p["authors"]} ({p["year"]}). {t}' if p["authors"] else f'{t} ({p["year"]})'
    acts = f'<p class="acts">{links}</p>' if links else ""
    return f'<li><p>{lead}. {p["venue"]}.</p>{acts}</li>'

def papers(items, own=False):
    return '<ul class="papers">' + "\n".join(paper(p, own) for p in items) + "</ul>"

KINDS = {"Journal": ("Journal article", "paper"), "Report": ("Technical report", "report"), "Presentation": ("Conference presentation", "talk")}
def timeline(items):
    """Publications page: newest first, one marker per paper, with a drawing of its topic."""
    out = ""
    for p in items:
        kind, icon = KINDS[p["kind"]]; t = TOPICS[p["topic"]]
        art = {"Report": "mortar-sap.svg", "Presentation": "mortar-control.svg"}.get(p["kind"], t["art"])
        url = p.get("url") or (f'https://doi.org/{p["doi"]}' if p.get("doi") else "")
        title = f'<a href="{url}">{p["title"]}</a>' if url else p["title"]
        acts = f'<a href="{url}">{I["file"]}{"Report" if p["kind"] == "Report" else "Article"}</a><button type="button" data-bib="{html.escape(p["bib"])}">{I["quote"]}<span>Cite</span></button>' if url else ""
        out += f'<li><span class="dot">{I[icon]}</span><div><p class="when">{p.get("date", p["year"])}<span>{kind}</span></p><h2>{title}</h2><p>{p["authors"]}</p><p class="small">{p["venue"]}</p><p class="acts">{acts}<a href="{t["page"]}">{I["link"]}About this work</a></p></div><img src="assets/{art}" alt="" width="640" height="720"></li>'
    return f'<ol class="line">{out}</ol>'

def feature(key):
    p = next(p for p in PAPERS if p["topic"] == key and p["kind"] == "Journal"); t = TOPICS[key]
    return f"""<article class="card"><a href="{t['page']}" tabindex="-1" aria-hidden="true"><img src="assets/{t['art']}" alt="" width="640" height="720"></a><div><p class="tag">{t['name']}</p><h3><a href="{t['page']}">{p['title']}</a></h3><p>{t['line']}</p><p class="by">{p['venue'].split(',')[0]}, {p['year']}</p><p><a class="go" href="{t['page']}">Read more</a></p></div></article>"""

def duties(projects, funding=False):
    out = ""
    for name, fund, url, points in projects:
        if name:
            t = f'<a href="{url}">{name}</a>' if url else name
            out += f"<h4>{t}{', ' + fund if funding and fund else ''}</h4>"
        out += "<ul class='pts'>" + "".join(f"<li>{x}</li>" for x in points) + "</ul>"
    return out

def jobs(funding=False):
    return [(w, t, f"{o}</p>{duties(d, funding)}") for w, t, _, o, d in JOBS]

def degrees(cv=False):
    return [(w, t, o + (f". CGPA&nbsp;{g}" if cv or public else "")) for w, t, o, g, public in DEGREES]

def tool_cards():
    return '<div class="cards three">' + "".join(f'<article class="card"><div><h3><a href="{GITHUB}/{r}">{t}</a></h3><p>{d}</p><p class="acts"><a href="{GITHUB}/{r}">{I["code"]}Code</a></p></div></article>' for t, r, d in TOOLS) + "</div>"

def visitors():
    """Visitor numbers at the end of the Bio page, as saved in visitors.json. visitors.js draws the map and the graph and runs the switches."""
    d = json.loads((ROOT / "visitors.json").read_text()); t = d["total"]
    month = lambda m: datetime.date.fromisoformat(m + "-01").strftime("%B %Y")
    row = lambda name, n, note="": f"<li><span>{name}{f'<small>{note}</small>' if note else ''}</span><b>{n:,}</b></li>"
    countries = "".join(row(n, c) for _, n, c in t["countries"])
    cities = "".join(row(c[0], c[3], "" if c[1].removesuffix(" Division") == c[0] else c[1].removesuffix(" Division")) for c in t["cities"])
    table = "".join(f"<tr><th scope='row'>{month(m)}</th><td>{u}</td><td>{v}</td></tr>" for m, u, v in t["graph"])
    stats = "".join(f'<div><dt{when}>{label}</dt><dd data-n="{k}">{n:,}</dd></div>' for k, label, n, when in [
        ("visitors", "Visitors since " + month(d["since"]), t["visitors"], ' data-n="when"'), ("views", "Page views", t["views"], ""),
        ("countries", "Countries", len(t["countries"]), ""), ("cities", "Cities", len(t["cities"]), "")])
    return f"""<section class="sec tint visits" id="visitors"><div class="bar"><h2>Visitors</h2><div class="pick span" role="group" aria-label="Time"><button type="button" aria-pressed="false" data-span="month">Last month</button><button type="button" aria-pressed="false" data-span="year">Last year</button><button type="button" aria-pressed="true" data-span="total">Total</button></div></div>
<dl class="stats">{stats}</dl>
<div class="panel where"><div class="map" role="group" aria-label="World map of visitors by city. The lists have the same numbers."><div class="zoom"><button type="button" data-zoom="in" aria-label="Zoom in">+</button><button type="button" data-zoom="out" aria-label="Zoom out" disabled>−</button><button type="button" data-zoom="all" disabled>World</button></div></div><div class="places"><h3>Countries</h3><ul class="countries">{countries}</ul><h3>Cities</h3><ul class="cities" tabindex="-1">{cities}</ul></div></div>
<div class="panel"><div class="bar"><h3>Month by month</h3><div class="pick show" role="group" aria-label="Show"><button type="button" aria-pressed="true" data-k="1">Visitors</button><button type="button" aria-pressed="false" data-k="2">Page views</button></div></div><div class="graph" role="img" aria-label="Column graph. The table below it has the numbers."></div><details><summary>Show as a table</summary><table><thead><tr><th scope="col">Month</th><th scope="col">Visitors</th><th scope="col">Page views</th></tr></thead><tbody>{table}</tbody></table></details></div>
<p class="credit">From Google Analytics</p></section>
<script src="visitors.js?v={VERSION}" defer></script>"""

edu = "".join(f'<li class="card"><span>{I["cap"]}</span><div><h3>{t}</h3><p class="small">{w}</p><p>{o}</p></div></li>' for w, t, o in degrees())
chips = "".join(f"<li>{x}</li>" for x in INTERESTS)
trips = "".join(f'<figure><img src="assets/{f}" alt="{a}" width="1000" height="{h}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, a, h, c in TRIPS)
work = "".join(f'<li><p class="when">{w}</p><h3>{o}</h3><p>{t}</p></li>' for w, t, o, _, _ in JOBS)

# ---------- Home ----------
page("index.html", "Home", "Borhan Uddin Rabbani, Ph.D. student in civil engineering at the University of Louisville. Cement-based materials and applied machine learning.", f"""<section class="hero"><div class="wrap">
<div class="profile"><img src="assets/portrait-large.jpg" alt="Borhan Uddin Rabbani sitting on a stone wall below El Capitan in the Guadalupe Mountains" width="1500" height="2000"><h1>Borhan Uddin Rabbani</h1><p class="role">Ph.D. Student and Graduate Fellow</p><p>J.B. Speed School of Engineering<br>University of Louisville</p>{social()}</div>
<div class="bio">{head('card', 'Professional Summary')}<p>I’m a civil engineer who tests cement-based materials in the lab and builds machine learning models that predict how they behave. I have over 3.5 years of experience across industry and university research, from construction planning and water resources to AI-based research collaborations.</p><p><a class="btn" href="cv.pdf" download="Borhan-Uddin-Rabbani-CV.pdf">{I['file']}Download CV</a></p>
{head('cap', 'Education')}<ul class="edu">{edu}</ul>
{head('work', 'Experience')}<ul class="jobs">{work}</ul>
{head('spark', 'Interests')}<ul class="chips">{chips}</ul></div>
</div></section>
<section class="sec narrow" id="research"><h2>My Research</h2><p>I want to know how water gets into cement-based materials, and how to predict a mix’s strength before it is cast. At Texas State University I used sensors embedded in mortar to follow moisture, and tested superabsorbent polymer (SAP) as a way to slow it.</p><p>At the University of Louisville I’m now working on biochar-modified cementitious composites and their applications.</p></section>
<section class="sec tint"><h2>Featured Publications</h2><div class="cards two">{feature('moisture')}{feature('strength')}</div><p class="mid"><a class="go" href="publications.html">All publications</a></p></section>
<section class="sec narrow"><h2>News</h2><ul class="news">{"".join(f"<li><p class='when'>{d}</p><p>{t}</p></li>" for d, t in NEWS)}</ul></section>
<section class="sec tint"><h2>Research Tools</h2>{tool_cards()}<p class="mid"><a class="go" href="projects.html">All projects</a></p></section>
<section class="sec"><h2>Outside Work</h2><p class="lead">In my free time I read about emerging technologies, economics and geopolitics. I also like to travel, from Boga Lake in Bangladesh to the canyons and mountains of West Texas.</p><div class="trips">{trips}</div></section>
{visitors()}""")


# ---------- Publications ----------
def when(p):  # papers with only a year go after those with a month
    return (p["year"], datetime.datetime.strptime(p["date"], "%B %Y").month if p.get("date") else 0)
page("publications.html", "Publications", "Journal articles, technical reports and conference presentations by Borhan Uddin Rabbani.", '<section class="title"><h1>Publications</h1><p>' + f'Also on <a href="{SCHOLAR}">Google Scholar</a> and <a href="{ORCID}">ORCID</a>.</p></section>' + '<section class="sec">' + timeline(sorted(PAPERS, key=when, reverse=True)) + "</section>")

# ---------- Research pages ----------
page("moisture.html", "Moisture in mortar", "Tracking moisture in mortar with embedded sensors and superabsorbent polymer.", f"""<section class="title"><h1>Moisture in Mortar</h1><p>Following water with embedded sensors, and slowing it with a polymer that swells.</p></section>
<article class="sec narrow prose"><p>Superabsorbent polymer (SAP) particles swell when they meet water, which can hold back moisture as it moves through mortar. The 2026 <em>Polymers</em> paper asked whether simple electrical-resistance sensors can follow that movement in uncracked mortar.</p><p>We embedded sensors in two mixes, applied about 0.01 MPa of water pressure for 144 hours, and compared the readings with internal humidity sensors.</p>
<figure><div class="cores"><div><img src="assets/mortar-control.svg" width="400" height="400" alt="Plain mortar, wet down to 51 millimeters"><b>51 mm</b>Plain mortar</div><div><img src="assets/mortar-sap.svg" width="400" height="400" alt="Mortar with superabsorbent polymer, wet down to 43 millimeters"><b>43 mm</b>With 0.25 wt% SAP</div></div><figcaption>Depth where internal humidity reached 85%, one specimen per mix. Depths are to scale; the grains are illustrative.</figcaption></figure>
<p>The resistance readings broadly agreed with the humidity sensors, and the moisture front traveled less far in the mix with SAP.</p><h2>Cracked mortar</h2><p>Our presentation at ICPIC 2026 looked at how SAP-modified mortar reduces water flow through cracks when it is wetted repeatedly.</p><p>At Texas State University I also worked on a self-sealing concrete project funded by the U.S. Department of Transportation, which aims to make coastal structures last longer.</p><h2>Publications and presentation</h2>{papers([p for p in PAPERS if p["topic"] == "moisture"], own=True)}</article>""", here="index.html#research")

page("strength.html", "Predicting material strength", "Data-driven models for fiber-reinforced and LC3 cement materials.", f"""<section class="title"><h1>Predicting Material Strength</h1><p>Models that learn from earlier tests, so fewer mixes have to be cast and broken.</p></section>
<article class="sec narrow prose"><h2>Fiber-reinforced composites</h2><p>Engineered cementitious composites (ECC) use short fibers to bridge cracks and hold the material together. With co-authors, I worked on data-driven models of the mechanical properties of ECC made with polyethylene fibers.</p><figure><img class="pic" src="assets/art-fibre.svg" alt="Drawing of pale fibers bridging a crack in a cement composite" width="640" height="720"><figcaption>Fibers bridging a crack (illustration)</figcaption></figure><h2>Limestone calcined clay cement</h2><p>LC3 replaces part of the clinker in ordinary cement. I built an app that predicts the compressive strength of LC3 mixes. It lets you compare 12 trained models, and warns you when an input falls outside the range they were trained on.</p><p class="acts"><a href="{GITHUB}/LC3-Concrete">{I['code']}LC3 app code</a></p><h2>Papers</h2>{papers([p for p in PAPERS if p["topic"] == "strength"], own=True)}</article>""", here="index.html#research")

# ---------- Projects ----------
apps = "".join(f'<article class="card"><img src="assets/{i}" alt="{a}" width="594" height="388"><div><h3>{t}</h3><p>{d}</p><p class="acts"><a href="{DRIVE % v}">{I["play"]}Watch demo</a></p></div></article>' for t, i, a, d, v in APPS)
ranks = "".join(f'<article class="card"><div><h3>{t}</h3><p class="acts"><a href="{GITHUB}/{r}">{I["code"]}Code</a><a href="{DRIVE % d}">{I["file"]}Notebook</a></p></div></article>' for t, r, d in KAGGLE)
page("projects.html", "Projects", "Lab tools, language model apps and machine learning projects by Borhan Uddin Rabbani.", f"""<section class="title"><h1>Projects</h1><p>Software for the lab, and machine learning beyond it.</p></section>
<section class="sec"><h2>Research Tools</h2>{tool_cards()}</section>
<section class="sec tint"><h2>Language Model Apps</h2><div class="cards three">{apps}</div></section>
<section class="sec"><h2>Kaggle Projects</h2><div class="cards two">{ranks}</div></section>""")

# ---------- CV ----------
def rows(items):
    return '<ul class="rows dated">' + "".join(f"<li><p>{w}</p><div><h3>{t}</h3><p>{o}{'' if o.endswith(">") else "</p>"}</div></li>" for w, t, o in items) + "</ul>"
def cv_papers(items):
    return "".join(f'<li><p>{p["year"]}</p><p>{p["authors"] + ". " if p["authors"] else ""}{p["title"]}. {p["venue"]}.{" doi:" + p["doi"] if p.get("doi") else " " + p["url"].removeprefix("https://") if p.get("url") else ""}</p></li>' for p in items)
cvp = cv_papers(p for p in PAPERS if p["kind"] != "Presentation")
cvtalks = cv_papers(p for p in PAPERS if p["kind"] == "Presentation")
cvt = "".join(f"<li><p>{t}</p><p>{d}</p></li>" for t, r, d in TOOLS)
page("cv.html", "CV", "Curriculum vitae of Borhan Uddin Rabbani.", f"""<article class="cv"><header><div><h1>Borhan Uddin Rabbani</h1><p>Ph.D. Student and Graduate Fellow, University of Louisville</p><p class="small">{EMAIL} | borhanmukto.github.io | ORCID 0009-0008-3316-3304</p></div><a class="btn" href="cv.pdf" download="Borhan-Uddin-Rabbani-CV.pdf">{I['file']}Download PDF</a></header>
<h2>Education</h2>{rows(degrees(True))}<h2>Experience</h2>{rows(jobs(True))}<h2>Awards</h2>{rows(AWARDS)}<h2>Publications</h2><ul class="rows whole dated">{cvp}</ul><h2>Presentations</h2><ul class="rows whole dated">{cvtalks}</ul><h2>Current Project</h2><p>Biochar-modified cementitious composites and their applications.</p><h2>Research Software</h2><ul class="rows">{cvt}</ul><h2>Skills</h2><ul class="rows">{"".join(f"<li><p>{t}</p><p>{d}</p></li>" for t, d in SKILLS)}</ul></article>""")

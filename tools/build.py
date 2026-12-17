"""Build every page of the portfolio (v3, story-first). Run from repo root: python tools/build.py"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import content as C  # noqa: E402
import stories as ST  # noqa: E402


def asset_version():
    h = hashlib.sha1()
    for f in ("style.css", "site.js", "compiler/app.mjs", "compiler/engine.mjs", "data/resume.json", "data/keywords.json"):
        h.update((ROOT / f).read_bytes())
    return h.hexdigest()[:8]


V = asset_version()

ICON = {
    "moon": '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>',
    "sun": '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "up": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>',
    "li": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.84-2.05 3.78-2.05 4.04 0 4.79 2.66 4.79 6.12V21h-4v-5.5c0-1.31-.02-3-1.83-3-1.83 0-2.11 1.43-2.11 2.9V21H9z"/></svg>',
    "gh": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.84 1.19 3.1 0 4.42-2.7 5.39-5.26 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5Z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7"/></svg>',
    "play": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>',
}

TRACES = """<svg class="traces" viewBox="0 0 1440 640" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<path d="M-20 120H300l40 40h260l30-30h220"/><circle cx="850" cy="130" r="4"/>
<path d="M1460 90H1180l-40 40H980l-30 30H820"/><circle cx="820" cy="160" r="4"/>
<path d="M-20 470H180l50-50h190l40 40h160"/><circle cx="620" cy="460" r="4"/>
<path d="M1460 520H1250l-60-60H1040l-30 30H900"/><circle cx="900" cy="490" r="4"/>
<path d="M1100 -20V60l40 40v120l-30 30v90"/><circle cx="1110" cy="340" r="4"/>
<path d="M260 660V560l-40-40V380"/><circle cx="220" cy="380" r="4"/>
</svg>"""

NAV = [("index.html", "Home"), ("projects.html", "Projects"), ("experience.html", "Experience"), ("about.html", "About"), ("resume.html", "Resume")]
PDF_NAMES = {"hw": "Hardware", "embedded": "Embedded", "ai": "AI-ML", "robotics": "Robotics", "swe": "Software"}


def resume_pdf(role):
    return f"resumes/Aryan-Aryan-{PDF_NAMES[role]}-Resume.pdf"


def head(title, desc, image="aryan.jpg", extra=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{C.SITE}{image}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#e84a27">
<script>(function(){{var d=document.documentElement;d.classList.add('js');var t=null;try{{t=localStorage.getItem('aryan-theme')}}catch(e){{}}d.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');var R=['hw','embedded','ai','robotics','swe'],k='aryan-role',r=null;try{{var q=new URLSearchParams(location.search).get('for'),m=location.pathname.match(/for-([a-z]+)\\.html$/);if(q==='all')sessionStorage.removeItem(k);else{{r=(m&&m[1])||q||sessionStorage.getItem(k);if(R.indexOf(r)<0)r=null;if(r)sessionStorage.setItem(k,r)}}}}catch(e){{}}if(r)d.dataset.role=r}})();</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&amp;display=swap">
<link rel="stylesheet" href="style.css?v={V}">
<script src="site.js?v={V}" defer></script>{extra}
</head>"""


def rv(default, per_role, tag="span"):
    """Role variants: the default shows with no role chosen; each role's text replaces it in that role's view (CSS only)."""
    out = f'<{tag} class="rv" data-r="">{default}</{tag}>' if default is not None else ""
    return out + "".join(f'<{tag} class="rv" data-r="{r}">{per_role[r]}</{tag}>' for r in C.ROLE_ORDER if r in per_role)


def role_pill():
    names = rv(None, {r: C.ROLES[r]["short"] for r in C.ROLE_ORDER}, "b")
    return f'<div class="rolepill"><span class="lbl">Viewing as</span>{names}<a href="?for=all" aria-label="Show work for all roles">All roles ✕</a></div>'


def header(current):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="mark" href="index.html" aria-label="Aryan, home"><i>A</i>aryan</a>
<nav class="nav" aria-label="Main">{links}</nav>
<div class="tools">{role_pill()}
<button class="iconbtn theme" type="button" aria-label="Toggle dark mode" aria-pressed="false">{ICON['moon']}{ICON['sun']}</button>
<button class="iconbtn menu" type="button" aria-label="Menu" aria-expanded="false">{ICON['menu']}</button>
</div></div><div class="progress"></div></header>"""


def footer():
    return f"""<footer class="foot"><div class="wrap row">
<a class="mark" href="index.html"><i>A</i>Aryan · hardware meets AI</a>
<nav aria-label="Footer"><a href="projects.html">Projects</a><a href="experience.html">Experience</a><a href="resume.html">Resume</a><a href="mailto:{C.EMAIL}">Email</a><a href="{C.LINKEDIN}">LinkedIn</a><a href="{C.GITHUB}">GitHub</a></nav>
<span>© 2026 Aryan · hand-built, no framework</span>
</div></footer>
<button class="totop" type="button" aria-label="Back to top">{ICON['up']}</button>
</body>
</html>
"""


def tags(items, cls="tags"):
    return f'<ul class="{cls}">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"


def gthumb(steps):
    return '<div class="gthumb" aria-hidden="true">' + "".join(f"<span>{s}</span>" for s in steps) + "</div>"


def thumb(s, cls="thumb"):
    vt = f' style="view-transition-name:p-{s["slug"]}"'
    if s.get("img"):
        w, h = s["size"]
        c = cls + (" fill" if s.get("fill") else "")
        return f'<div class="{c}"><img src="{s["img"]}" width="{w}" height="{h}" alt="{s["alt"]}" loading="lazy" decoding="async"{vt}></div>'
    return f'<div class="{cls}"{vt}>{gthumb(s["flow"])}</div>'


def role_order_style(slug):
    return ";".join(f"--o-{r}:{C.ROLES[r]['order'].index(slug) if slug in C.ROLES[r]['order'] else 50}" for r in C.ROLE_ORDER)


def disc_line(s):
    """Primary discipline in bold, the rest as a quiet 'also' list."""
    d = s.get("disc") or []
    if not d:
        return ""
    also = " · ".join(C.DISCIPLINES[x]["short"] for x in d[1:])
    also = f'<span>also {also}</span>' if also else ""
    return f'<p class="disc"><b data-d="{d[0]}">{C.DISCIPLINES[d[0]]["short"]}</b>{also}</p>'


def card(s, cls="card", anim="up"):
    m = f'<p class="metric">{s["metric"]}</p>' if s.get("metric") else ""
    return f"""<a class="{cls}" href="{s['slug']}.html" data-cat="{' '.join(s['cat'])}" data-disc="{' '.join(s.get('disc', []))}" data-a="{anim}" style="{role_order_style(s['slug'])}">
{thumb(s)}
<div class="body"><span class="eyebrow">{s['kicker']}</span><h3>{s['title']}</h3>{disc_line(s)}<p>{s.get('blurb', s['hook'])}</p>{m}{tags(s['tags'][:4])}</div></a>"""


def stack_map():
    """Silicon-to-software map: one column per story, one row per discipline.
    A filled cell is the story's primary discipline, a soft cell a secondary one."""
    stories = sorted(C.STORIES, key=lambda s: (C.DISC_ORDER.index(s["disc"][0]), C.DISC_ORDER.index(s["disc"][-1])))
    head_cells = "".join(f'<th scope="col"><a href="{s["slug"]}.html"><span>{s["short"]}</span></a></th>' for s in stories)
    rows = ""
    for d in C.DISC_ORDER:
        D = C.DISCIPLINES[d]
        cells = ""
        for s in stories:
            if s["disc"][0] == d:
                cells += f'<td class="on p"><a href="{s["slug"]}.html" title="{s["short"]}: primary {D["short"]}" aria-label="{s["short"]}, primary: {D["short"]}"></a></td>'
            elif d in s["disc"]:
                cells += f'<td class="on"><a href="{s["slug"]}.html" title="{s["short"]}: also {D["short"]}" aria-label="{s["short"]}, also: {D["short"]}"></a></td>'
            else:
                cells += '<td></td>'
        n = sum(1 for s in stories if d in s["disc"])
        rows += f'<tr><th scope="row"><button type="button" data-pick="{d}"><b>{D["short"]}</b><span>{D["layer"]} · {n} stories</span></button></th>{cells}</tr>'
    legend = '<p class="smap-legend"><span class="k p"></span>primary focus <span class="k"></span>also involved · Click a row to filter the stories below, or a column to open one.</p>'
    return (f'<div class="smap" data-a="up"><div class="smap-scroll"><table><caption>Every story, mapped from silicon to software</caption>'
            f'<thead><tr><td></td>{head_cells}</tr></thead><tbody>{rows}</tbody></table></div>{legend}</div>')


def band(inner, cls="band"):
    return f'<section class="{cls}">{TRACES}<div class="wrap">{inner}</div></section>'


def sec(num, sid, title, blurb, body, cls="sec"):
    return f"""<section class="{cls}" id="{sid}">
<div class="sec-label"><div class="inner" data-a="left"><span class="sec-num">{num}</span><h2>{title}</h2><p>{blurb}</p></div></div>
<div class="sec-body">{body}</div></section>"""


def crumbs(*parts):
    out = '<a href="index.html">Home</a>'
    for href, label in parts:
        out += "<span>/</span>" + (f'<a href="{href}">{label}</a>' if href else f"<span>{label}</span>")
    return f'<div class="crumbs rise">{out}</div>'


def page_hero(kicker, title, lede, side="", crumb="", extra=""):
    cls = "pagehero" if side else "pagehero solo"
    return band(f'<div class="{cls}"><div>{crumb}<p class="kicker rise" style="--d:.05s">{kicker}</p><h1 class="rise" style="--d:.1s">{title}</h1><p class="lede rise" style="--d:.18s">{lede}</p>{extra}</div>{side}</div>')


def write(name, html):
    (ROOT / name).write_text(html, encoding="utf-8", newline="\n")


def role_chips(active=None, cls="rolechips"):
    out = f'<nav class="{cls}" aria-label="View by role">'
    for r in C.ROLE_ORDER:
        a = ' aria-current="page"' if r == active else ""
        out += f'<a href="for-{r}.html"{a}><b>{C.ROLES[r]["short"]}</b><span>{C.ROLES[r]["covers"]}</span></a>'
    return out + "</nav>"


def role_links(active=None):
    """Small inline role switcher: present everywhere, never the loudest thing on the page."""
    out = '<nav class="rolelinks" aria-label="View by role">'
    for r in C.ROLE_ORDER:
        a = ' aria-current="page"' if r == active else ""
        out += f'<a href="for-{r}.html"{a} title="{C.ROLES[r]["covers"]}">{C.ROLES[r]["short"]}</a>'
    return out + "</nav>"


TIMELINE_LOGOS = {
    "beaconmedaes.html": "beaconmedaes-logo.png",
    "f1tenth.html": "sigrobotics-logo.webp",
    "lora-radio.html": "illini-ev-logo.png",
    "autonomy-stack.html": "illini-ev-logo.png",
    "cs124h.html": "cs124h-logo.png",
    "inventory.html": "ursa-uiuc-logo.jpeg",
}


def zigzag(items):
    out = '<ol class="zz">'
    for i, e in enumerate(items):
        side = "left" if i % 2 == 0 else "right"
        b = "".join(f"<li>{x}</li>" for x in e["bullets"])
        filename = TIMELINE_LOGOS.get(e["link"].partition("#")[0])
        logo_class = "timeline-logo timeline-logo--ursa" if filename == "ursa-uiuc-logo.jpeg" else "timeline-logo"
        logo = (
            f'<span class="{logo_class}"><img src="media/{filename}" alt="" loading="lazy" decoding="async"></span>'
            if filename else ""
        )
        out += f'<li data-a="{side}"><span class="when">{e["when"]}</span><div class="box"><div class="timeline-heading">{logo}<div><h3>{e["role"]}</h3><p class="org">{e["org"]}</p></div></div><ul>{b}</ul><a class="more" href="{e["link"]}">Read the story →</a></div></li>'
    return out + "</ol>"


def education():
    courses = "".join(f"<li><b>{c}</b>{n}</li>" for c, n in C.COURSES)
    return f"""<div class="panel" data-a="up"><div class="edu"><span class="timeline-logo"><img src="media/illinois-block-i.svg" alt="" width="36" height="44" decoding="async"></span>
<div><h3>University of Illinois Urbana-Champaign</h3><p>B.S. Electrical Engineering · Computer Science minor</p></div>
<div class="when">Aug 2024 – May 2028<br>Urbana-Champaign, IL</div></div><ul class="course-list">{courses}</ul></div>"""


def contact_block(num="06"):
    return f"""<section class="sec" id="contact" style="grid-template-columns:1fr"><div class="contact" data-a="zoom">
<p class="kicker">{num} · Contact</p><h2>Let's build something real.</h2>
<p>{rv("I'm looking for 2027 internships in hardware, embedded and AI engineering.", {r: f"I'm looking for 2027 {C.ROLES[r]['label']} internships." for r in C.ROLE_ORDER})} Email is fastest; every resume on this site is generated for the role you're hiring for.</p>
<div class="links"><a class="linkrow" href="mailto:{C.EMAIL}"><span>Email</span><b>{C.EMAIL} →</b></a><a class="linkrow" href="resume.html" data-resume-link><span>Resume</span><b>{rv("Pick a role →", {r: f"{C.ROLES[r]['short']} PDF →" for r in C.ROLE_ORDER})}</b></a><a class="linkrow" href="{C.LINKEDIN}"><span>{ICON['li']}LinkedIn</span><b>Connect →</b></a><a class="linkrow" href="{C.GITHUB}"><span>{ICON['gh']}GitHub</span><b>@aryan47230 →</b></a></div>
</div></section>"""


# ----------------------------------------------------------------- home
def build_home():
    sh = C.story(C.SHOWCASE)
    hero = band(f"""<div class="hero">
<div>
<p class="im rise">Hello, I'm</p>
<h1 class="rise" style="--d:.08s">Aryan<span style="color:#ffd7c4">.</span></h1>
<p class="typed-line rise" style="--d:.16s">{rv(C.HOME_LINE, {r: C.ROLES[r]['headline'] for r in C.ROLE_ORDER})}</p>
<p class="lede rise" style="--d:.24s">{rv(C.HOME_LEDE, {r: C.ROLES[r]['pitch'] for r in C.ROLE_ORDER})}</p>
<p class="seeking rise" style="--d:.32s">{rv(C.SEEKING, {r: f"Open to 2027 {C.ROLES[r]['label']} internships" for r in C.ROLE_ORDER})}</p>
<div class="btns rise" style="--d:.4s"><a class="btn solid" href="#showcase">See the showcase {ICON['arrow']}</a><a class="btn" href="resume.html" data-resume-link>{ICON['doc']}{rv("Resume", {r: f"{C.ROLES[r]['short']} resume" for r in C.ROLE_ORDER})}</a><a class="btn" href="mailto:{C.EMAIL}">{ICON['mail']}Email</a></div>
</div>
<figure class="portrait rise" style="--d:.15s">
<div class="media unwrap"><img src="aryan.jpg" width="800" height="800" alt="Portrait of Aryan" fetchpriority="high"></div>
<span class="corner c1"></span><span class="corner c2"></span><span class="corner c3"></span><span class="corner c4"></span>
<span class="chip-float f1">SystemVerilog</span><span class="chip-float f2">STM32</span><span class="chip-float f3">ROS 2 · YOLOv8</span>
<figcaption><span>Champaign, Illinois</span><span>UIUC · ECE</span></figcaption>
</figure></div>""")
    lenses = f"""<section class="lensbar slim" data-a="up"><p><b>Hiring for a specific role?</b> Pick it and the site puts that work and that resume first.</p>{role_links()}</section>"""

    showcase = f"""<section class="showcase" id="showcase">
<div class="sc-head" data-a="up"><span class="sec-num">01 · Showcase</span><h2>{sh['title']}</h2><p class="lead">{sh['hook']}</p></div>
<div class="sc-grid">
<a class="sc-media" href="{sh['slug']}.html" data-a="zoom"><video class="sc-loop" autoplay muted loop playsinline preload="auto" width="960" height="542" poster="media/su-loop-poster.jpg" aria-label="{sh['alt']}" style="view-transition-name:p-{sh['slug']}"><source src="media/su-loop.mp4" type="video/mp4"></video><span class="play">{ICON['play']} Read the full story</span></a>
<div class="sc-side">
<a class="sc-tile" href="{sh['slug']}.html#physics" data-a="right"><img src="media/su3-scatter.jpg" width="1054" height="594" alt="Pins scattering after impact" loading="lazy"><div><b>True-scale physics</b><span>60 ft lane, 240 Hz, pin-to-pin collisions; bit-exact with a Python model.</span></div></a>
<a class="sc-tile" href="{sh['slug']}.html#renderer" data-a="right"><img src="media/su3-aim.jpg" width="1054" height="594" alt="Pseudo-3D lane with aim line" loading="lazy"><div><b>3D with no frame buffer</b><span>Every pixel computed as the beam scans: one divider per row.</span></div></a>
<a class="sc-tile" href="{sh['slug']}.html#swing" data-a="right"><img src="media/su3-swing.jpg" width="1054" height="594" alt="Mid-swing with the live spin bar" loading="lazy"><div><b>Swing like Wii Bowling</b><span>Speed from peak acceleration, spin from a wrist twist, no gyro.</span></div></a>
</div></div>
<div class="sc-foot" data-a="up">{tags(sh['tags'])}<a class="btn solid" href="{sh['slug']}.html">Read the Strike Urbana story {ICON['arrow']}</a></div>
</section>"""

    feats = "".join(card(C.story(s), cls="card big", anim="up") for s in C.FEATURED)
    featured = sec("02", "featured", "Featured", "Two more stories I'd point a hiring manager to first: one deep in firmware, one deep in AI.", f'<div class="cards">{feats}</div>')

    # Default view: featured pair + the rest. Role view: featured hides and this grid holds every
    # non-showcase story in that role's order, filtered to the role (one click on "All" shows the rest).
    rest = [s for s in C.STORIES if s["slug"] != C.SHOWCASE]
    cats = [("all", "All")] + [(r, C.ROLES[r]["short"]) for r in C.ROLE_ORDER]
    btns = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in cats)
    # Default view shows only the first HOME_MORE stories; the rest appear under a filter, in a role view, or on projects.html.
    lead = [s["slug"] for s in rest if s["slug"] not in C.FEATURED][:C.HOME_MORE]

    def more_card(s):
        if s["slug"] in C.FEATURED:
            return card(s).replace('class="card"', 'class="card is-feat"', 1)
        if s["slug"] not in lead:
            return card(s).replace('class="card"', 'class="card extra"', 1)
        return card(s)
    more_cards = "".join(more_card(s) for s in rest)
    see_all = f'<p class="see-all" data-a="up"><a class="btn" href="projects.html">See all {len(C.STORIES)} stories {ICON["arrow"]}</a></p>'
    more = sec("03", "stories", rv("More stories", {r: f"My {C.ROLES[r]['short']} work" for r in C.ROLE_ORDER}),
               rv("Filter by the kind of role you're hiring for.", {r: "Most relevant first. Press All to see everything else." for r in C.ROLE_ORDER}),
               f'<div class="filters" data-for="grid-more" role="group" aria-label="Filter stories">{btns}</div><div class="cards three scoped" id="grid-more">' + more_cards + "</div>" + see_all)
    # The timeline lives on experience.html; on the home page it repeated the story cards.
    edu = sec("04", "education", "Education", "", education())
    html = head("Aryan | Hardware meets AI", C.META_DESC) + header("index.html") + \
        f'<main id="main">{hero}<div class="wrap">{lenses}{showcase}{featured}{more}{edu}{contact_block("05")}</div></main>' + footer()
    write("index.html", html)


# ----------------------------------------------------------------- stories
def build_story(i, s):
    rows = [("Org", s["org"]), ("When", s["when"]), ("Role", s["role"]), ("Team", s["team"])]
    if s.get("code"):
        rows.append(("Code", s["code"]))
    meta = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
    if s.get("img"):
        w, h = s["size"]
        side = f'<figure class="cover{" fill" if s.get("fill") else ""} rise" style="--d:.2s"><img src="{s["img"]}" width="{w}" height="{h}" alt="{s["alt"]}" style="view-transition-name:p-{s["slug"]}"></figure>'
    else:
        side = f'<figure class="cover rise" style="--d:.2s"><div style="width:100%;height:100%;view-transition-name:p-{s["slug"]}">{gthumb(s["flow"])}</div></figure>'
    fams = " ".join(f'<a href="for-{r}.html">{C.ROLES[r]["short"]}</a>' for r in s["cat"])
    discs = " ".join(f'<a href="projects.html?d={d}"{" class=\"p\"" if k == 0 else ""}>{C.DISCIPLINES[d]["short"]}</a>' for k, d in enumerate(s.get("disc", [])))
    hero = page_hero(s["kicker"], s["title"], s["hook"], side=side, crumb=crumbs(("projects.html", "Projects"), (None, s["short"])),
                     extra=f'<div class="rise" style="--d:.26s">{tags(s["tags"])}<dl class="meta">{meta}</dl></div>')
    body = ST.S[s["slug"]]
    secs = re.findall(r'<section id="([^"]+)" data-toc="([^"]+)"', body)
    toc = ('<aside class="toc"><nav aria-label="On this page"><span class="t">On this page</span>' + "".join(f'<a href="#{a}">{b}</a>' for a, b in secs) +
           f'<span class="t" style="margin-top:18px">Disciplines</span><p class="fams discs">{discs}</p>'
           f'<span class="t" style="margin-top:14px">Relevant for</span><p class="fams">{fams}</p></nav></aside>')
    def pn_for(order):
        k = order.index(s["slug"])
        p, n = C.story(order[k - 1]), C.story(order[(k + 1) % len(order)])
        return (f'<nav class="pn" aria-label="More stories"><a class="prev" href="{p["slug"]}.html" data-a="left"><span>← Previous</span><b>{p["title"]}</b></a>'
                f'<a class="next" href="{n["slug"]}.html" data-a="right"><span>Next →</span><b>{n["title"]}</b></a></nav>')
    default_order = [x["slug"] for x in C.STORIES]
    # in a role view, Previous/Next walk that role's stories; stories outside it fall back to the default order
    pn = rv(pn_for(default_order), {r: pn_for(C.ROLES[r]["order"] if s["slug"] in C.ROLES[r]["order"] else default_order) for r in C.ROLE_ORDER}, "div")
    img = s.get("img") or "aryan.jpg"
    html = head(f'{s["title"]} | Aryan', s["hook"], img) + header("projects.html") + \
        f'<main id="main">{hero}<div class="wrap"><div class="case">{toc}<article class="content story">{body}{pn}</article></div></div></main>' + footer()
    write(s["slug"] + ".html", html)


# ----------------------------------------------------------------- lenses
def build_lens(r):
    R = C.ROLES[r]
    ordered = [C.story(x) for x in R["order"]]
    lead, rest = ordered[0], ordered[1:]
    hero = page_hero(f"For {R['label']} roles", R["headline"], R["pitch"], crumb=crumbs((None, f"For {R['short']}")),
                     extra=f'<div class="btns rise" style="--d:.28s;margin-top:1.4rem"><a class="btn solid" href="{resume_pdf(r)}" target="_blank" rel="noopener">{ICON["doc"]}Resume PDF for this role</a><a class="btn" href="mailto:{C.EMAIL}">{ICON["mail"]}Email me</a></div>')
    s1 = sec("01", "lead", "Start here", f"The single best example of my {R['short'].lower()} work.", card(lead, cls="card feature", anim="zoom"))
    s2 = sec("02", "more", "Also relevant", "Ordered by how closely they match this role.", '<div class="cards">' + "".join(card(s) for s in rest) + "</div>")
    s3 = sec("03", "skills", "Toolkit", R["covers"], f'<div class="panel" data-a="up">{tags(R["skills"], "tags big")}</div>')
    s4 = sec("04", "other", "Other roles", "Same work, different emphasis. Or see everything.", role_links(r) + '<p class="allwork"><a href="index.html?for=all">See all work, unfiltered →</a></p>')
    html = head(f"Aryan | {R['label']}", R["pitch"]) + header("projects.html") + \
        f'<main id="main">{hero}<div class="wrap">{s1}{s2}{s3}{s4}{contact_block("05")}</div></main>' + footer()
    write(f"for-{r}.html", html)


# ----------------------------------------------------------------- resumes
def pick(bullets, r, n):
    scored = [(p[r], t) for t, p in bullets if r in p]
    scored.sort(key=lambda x: -x[0])
    return [t for _, t in scored[:n]]


def build_resume(r):
    # Body comes from the shared resume engine (compiler/engine.mjs via tools/presets.mjs), so the
    # web version is exactly what the LaTeX PDF contains.
    body = (ROOT / "resumes" / "html" / f"{r}.html").read_text(encoding="utf-8")
    switch = "".join(f'<a href="resume-{x}.html"{" aria-current=\"page\"" if x == r else ""}>{C.ROLES[x]["short"]}</a>' for x in C.ROLE_ORDER)
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Aryan Aryan · Resume · {C.ROLES[r]['label']}</title>
<meta name="description" content="Resume for {C.ROLES[r]['label']} roles, generated from aryan47230.github.io.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,600;0,700;1,400&amp;family=IBM+Plex+Mono:wght@500&amp;display=swap">
<link rel="stylesheet" href="style.css?v={V}"></head>
<body class="resume-body">
<div class="r-bar"><a href="index.html">← Portfolio</a><nav aria-label="Resume role">{switch}</nav><span class="r-acts"><a href="resumes/tex/{resume_pdf(r).split("/")[1][:-4]}.tex">LaTeX source</a><a class="pdf-link" href="{resume_pdf(r)}" target="_blank" rel="noopener">Open PDF</a></span></div>
<main class="resume" id="main">
{body}
</main></body></html>
"""
    write(f"resume-{r}.html", html)


def build_resume_index():
    """The resume compiler: presets per role, or a resume tailored to a pasted job description.
    Logic lives in compiler/app.mjs + compiler/engine.mjs; this is the static shell (works as a
    plain list of PDFs without JavaScript)."""
    roles = "".join(f'<button type="button" class="rc-role" data-role="{r}" aria-pressed="false"><b>{C.ROLES[r]["short"]}</b><span>{C.ROLES[r]["covers"]}</span></button>' for r in C.ROLE_ORDER)
    nojs = "".join(f'<li><a href="{resume_pdf(r)}">{C.ROLES[r]["label"]} (PDF)</a> · <a href="resume-{r}.html">web</a></li>' for r in C.ROLE_ORDER)
    pipe = "".join(f'<li data-step="{k}"><i></i><b>{t}</b><span>{d}</span></li>' for k, t, d in [
        ("parse", "Parse", "Read the posting, split it into requirements"),
        ("extract", "Extract", "Find the skills it names, with synonyms"),
        ("embed", "Embed", "MiniLM sentence model, running in your browser"),
        ("rank", "Rank", "Score every verified line against every requirement"),
        ("fit", "Fit", "Keep the strongest lines that fit one page"),
        ("typeset", "Typeset", "Write LaTeX in Jake's resume template"),
        ("compile", "Compile", "pdflatex, via LaTeX-on-HTTP")])
    hero = page_hero("Resume compiler", "A resume compiled for your role",
                     "Every resume here is compiled from one file of verified experience into LaTeX. Pick the role you're hiring for, or paste your job description and the compiler chooses and orders the lines that match it. It never writes new claims.",
                     crumb=crumbs((None, "Resume")))
    body = f"""<div class="wrap"><section class="rc" id="rc">
<div class="rc-side">
<div class="rc-tabs" role="tablist" aria-label="Resume source">
<button type="button" role="tab" id="tab-preset" aria-controls="panel-preset" aria-selected="true"><span>01</span>Pick a role</button>
<button type="button" role="tab" id="tab-jd" aria-controls="panel-jd" aria-selected="false"><span>02</span>Tailor to a job</button></div>

<div class="rc-panel" id="panel-preset" role="tabpanel" aria-labelledby="tab-preset">
<p class="rc-hint">Five presets, each compiled from the same data with different priorities.</p>
<div class="rc-roles">{roles}</div>
<div class="rc-acts" id="preset-acts"></div>
<noscript><ul class="rc-nojs">{nojs}</ul></noscript>
</div>

<div class="rc-panel" id="panel-jd" role="tabpanel" aria-labelledby="tab-jd" hidden>
<label class="rc-label" for="jd">Job description</label>
<textarea id="jd" rows="9" placeholder="Paste the posting here: responsibilities, required and preferred qualifications."></textarea>
<div class="rc-row"><label class="rc-file">Upload .txt, .md or .pdf<input type="file" id="jdfile" accept=".txt,.md,.pdf,text/plain,application/pdf"></label><button type="button" class="rc-link" id="sample">Try a sample FPGA posting</button></div>
<button type="button" class="btn solid rc-go" id="run">{ICON['arrow']}Compile my resume for this job</button>
<p class="rc-fine"><b>Private by design.</b> The job description is read and ranked entirely in your browser. Only the finished resume's LaTeX source is sent to a public LaTeX compiler to make the PDF.</p>
<ol class="rc-pipe" id="pipe">{pipe}</ol>
<div class="rc-acts" id="jd-acts"></div>
</div>
</div>

<div class="rc-main">
<div class="rc-metrics" id="metrics" hidden></div>
<div class="rc-view"><div class="rc-viewbar"><span id="viewtitle">Preview</span><div class="rc-seg" role="group" aria-label="Preview format"><button type="button" data-view="web" aria-pressed="true">Web</button><button type="button" data-view="pdf" aria-pressed="false">LaTeX PDF</button></div></div>
<div class="rc-paper resume" id="paper"></div><iframe class="rc-pdf" id="pdf" title="Compiled LaTeX PDF" hidden></iframe></div>
</div>
</section></div>"""
    extra = f'<script type="module" src="compiler/app.mjs?v={V}"></script>'
    html = head("Resume compiler | Aryan", "Role-specific resumes compiled to LaTeX, or tailored to your job description in the browser.", extra=extra) + header("resume.html") + \
        f'<main id="main">{hero}{body}</main>' + footer()
    write("resume.html", html)


# ----------------------------------------------------------------- other pages
def build_projects():
    cats = [("all", "All")] + [(d, C.DISCIPLINES[d]["short"]) for d in C.DISC_ORDER]
    btns = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}<span>{sum(1 for s in C.STORIES if k == "all" or k in s["disc"])}</span></button>' for k, t in cats)
    cards = "".join(card(s) for s in C.STORIES)
    hero = page_hero("Projects", "Every story", "Experiences, projects and coursework, each written as the story of a problem. Most of them cross more than one discipline, so the map below shows where each one sits between silicon and software.", crumb=crumbs((None, "Projects")))
    body = (f'<div class="wrap"><section class="sec" style="grid-template-columns:1fr;padding-top:56px"><div class="sec-body">{stack_map()}'
            f'<div class="filters" data-for="grid" data-key="disc" role="group" aria-label="Filter by discipline">{btns}</div><div class="cards three" id="grid">{cards}</div></div></section></div>')
    write("projects.html", head("Projects | Aryan", "All of Aryan's project stories, mapped from RTL and FPGA through firmware, robotics and ML to software.") + header("projects.html") + f'<main id="main">{hero}{body}</main>' + footer())


def build_experience():
    hero = page_hero("Experience", "Where I've worked", "An internship, two engineering teams, a research group and a 200-student course, all in two years.", crumb=crumbs((None, "Experience")))
    s1 = sec("01", "timeline", "Timeline", "Most recent first.", zigzag(C.EXPERIENCE))
    s2 = sec("02", "education", "Education", "", education())
    write("experience.html", head("Experience | Aryan", "Aryan's experience.") + header("experience.html") + f'<main id="main">{hero}<div class="wrap">{s1}{s2}</div></main>' + footer())


def build_about():
    side = '<figure class="about-photo rise" style="--d:.15s"><div class="media unwrap"><img src="aryan.jpg" width="800" height="800" alt="Portrait of Aryan"></div></figure>'
    hero = page_hero("About · Champaign, Illinois", "About me", "Electrical Engineering at UIUC, minor in CS. I like the moment a design leaves the simulator and has to work in the real world.", side=side, crumb=crumbs((None, "About")),
                     extra=f'<div class="btns rise" style="--d:.26s;margin-top:1.4rem"><a class="btn solid" href="resume.html">{ICON["doc"]}Resume</a><a class="btn" href="mailto:{C.EMAIL}">{ICON["mail"]}Email</a></div>')
    story = """<div class="prose" data-a="up">
<p class="lead">I'm drawn to the boundary where hardware meets AI: the firmware that has to keep up with a sensor, the FPGA that has to turn a swing into a throw, the model that has to run on something with a battery.</p>
<p>That boundary is why my work looks broad. On Illini EV Concept I started in autonomy, training YOLOv8 perception in ROS 2, then moved to embedded to put a Codec2 voice radio on STM32 and LoRa. At SIGRobotics I race F1TENTH cars. In ECE 385 I built Strike Urbana, a motion-controlled bowling game on an FPGA whose telemetry doubled as an ML dataset. This summer I validated medical alarm firmware at BeaconMedaes.</p>
<p>Alongside the engineering, I co-led CS 124 Honors: 200+ students, 20+ project managers, and the Next.js platform that runs the course. Leading people taught me the same thing as debugging hardware: make the structure obvious and the problems get easy to see.</p></div>"""
    s1 = sec("01", "story", "Story", "The thread through it all.", story)
    s2 = sec("02", "lenses", "By role", "Pick the role you're hiring for; the site puts that work and that resume first.", role_links())
    s3 = sec("03", "education", "Education", "", education())
    write("about.html", head("About | Aryan", C.META_DESC) + header("about.html") + f'<main id="main">{hero}<div class="wrap">{s1}{s2}{s3}{contact_block("04")}</div></main>' + footer())


REDIRECTS = {
    "strike-7.html": "strike-urbana.html", "fpga-video.html": "ece385.html#soc",
    "adders.html": "ece385.html#adders", "logic-processor.html": "ece385.html#logic", "ml-labs.html": "ece364.html",
    "evconcept.html": "autonomy-stack.html", "nutriillini.html": "cs124h.html#nutriillini",
    "exoplanets.html": "projects.html", "game-of-life.html": "projects.html",
    "hardware.html": "for-hw.html", "ml.html": "for-ai.html", "embedded.html": "for-embedded.html", "swe.html": "for-swe.html",
}


def build_redirects():
    for old, new in REDIRECTS.items():
        write(old, f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0; url={new}"><meta name="robots" content="noindex"></head><body><p>This page moved to <a href="{new}">{new}</a>.</p></body></html>\n')


def main():
    import subprocess
    subprocess.run(["node", str(ROOT / "tools" / "presets.mjs")], check=True)
    build_home()
    for i, s in enumerate(C.STORIES):
        build_story(i, s)
    for r in C.ROLE_ORDER:
        build_lens(r)
        build_resume(r)
    build_resume_index()
    build_projects()
    build_experience()
    build_about()
    build_redirects()
    print("built; asset version", V)


if __name__ == "__main__":
    main()

"""Build every page of the portfolio from one layout.

Run from the repo root:  python tools/build.py
Edit content in tools/content.py; edit layout here. See DESIGN.md.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import content as C  # noqa: E402

SITE = "https://aryan47230.github.io/"
LINKEDIN = "https://www.linkedin.com/in/aryan-aryan-172203233/"
GITHUB = "https://github.com/aryan47230"


def asset_version():
    h = hashlib.sha1()
    for f in ("style.css", "site.js"):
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
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7"/></svg>',
}

# Decorative PCB-style traces for every band
TRACES = """<svg class="traces" viewBox="0 0 1440 640" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<path d="M-20 120H300l40 40h260l30-30h220"/><circle cx="850" cy="130" r="4"/>
<path d="M1460 90H1180l-40 40H980l-30 30H820"/><circle cx="820" cy="160" r="4"/>
<path d="M-20 470H180l50-50h190l40 40h160"/><circle cx="620" cy="460" r="4"/>
<path d="M1460 520H1250l-60-60H1040l-30 30H900"/><circle cx="900" cy="490" r="4"/>
<path d="M1100 -20V60l40 40v120l-30 30v90"/><circle cx="1110" cy="340" r="4"/>
<path d="M260 660V560l-40-40V380"/><circle cx="220" cy="380" r="4"/>
</svg>"""

NAV = [("index.html", "Home"), ("projects.html", "Projects"), ("experience.html", "Experience"), ("about.html", "About"), ("index.html#contact", "Contact")]


def head(title, desc, image="aryan.jpg"):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#e84a27">
<script>(function(){{var d=document.documentElement;d.classList.add('js');var t=null;try{{t=localStorage.getItem('aryan-theme')}}catch(e){{}}d.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')}})();</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;family=IBM+Plex+Sans:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="style.css?v={V}">
<script src="site.js?v={V}" defer></script>
</head>"""


def header(current):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV
    )
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="mark" href="index.html" aria-label="Aryan, home"><i>A</i>aryan.dev</a>
<nav class="nav" aria-label="Main">{links}</nav>
<div class="tools">
<button class="iconbtn theme" type="button" aria-label="Toggle dark mode" aria-pressed="false">{ICON['moon']}{ICON['sun']}</button>
<button class="iconbtn menu" type="button" aria-label="Menu" aria-expanded="false">{ICON['menu']}</button>
</div></div><div class="progress"></div></header>"""


def footer():
    return f"""<footer class="foot"><div class="wrap row">
<a class="mark" href="index.html"><i>A</i>Aryan · FPGA &amp; digital design</a>
<nav aria-label="Footer"><a href="projects.html">Projects</a><a href="experience.html">Experience</a><a href="about.html">About</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a></nav>
<span>© 2026 Aryan · hand-built, no framework</span>
</div></footer>
<button class="totop" type="button" aria-label="Back to top">{ICON['up']}</button>
</body>
</html>
"""


def tags(items):
    return '<ul class="tags">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"


def gthumb(steps):
    inner = "".join(f"<span>{s}</span>" for s in steps)
    return f'<div class="gthumb" aria-hidden="true">{inner}</div>'


def thumb_html(p, vt=True):
    style = f' style="view-transition-name:p-{p["slug"]}"' if vt else ""
    if p.get("img"):
        w, h = p["size"]
        cls = "thumb fill" if p.get("fill") else "thumb"
        return f'<div class="{cls}"><img src="{p["img"]}" width="{w}" height="{h}" alt="{p["alt"]}" loading="lazy" decoding="async"{style}></div>'
    return f'<div class="thumb"{style}>{gthumb(p["flow"])}</div>'


def card(p, feature=False, anim="up"):
    cls = "card feature" if feature else "card"
    metric = f'<p class="metric">{p["metric"]}</p>' if p.get("metric") else ""
    return f"""<a class="{cls}" href="{p['slug']}.html" data-cat="{p['cat']}" data-a="{anim}">
{thumb_html(p)}
<div class="body"><span class="eyebrow">{p['eyebrow']}</span><h3>{p['title']}</h3><p>{p['summary']}</p>{metric}{tags(p['tags'][:4])}</div>
</a>"""


def soon_card(title, text, cat):
    return f"""<div class="card soon" data-cat="{cat}" data-a="up"><div class="thumb"><b>In progress</b></div>
<div class="body"><span class="eyebrow">Coming soon</span><h3>{title}</h3><p>{text}</p></div></div>"""


CATS = [("all", "All"), ("fpga", "FPGA &amp; RTL"), ("ml", "Machine learning"), ("embedded", "Embedded &amp; robotics"), ("sw", "Software")]


def filters(grid_id, preset="all"):
    counts = {k: sum(1 for p in C.PROJECTS if k == "all" or p["cat"] == k) for k, _ in CATS}
    btns = "".join(
        f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == preset else "false"}">{t}<span>{counts[k]}</span></button>'
        for k, t in CATS
    )
    return f'<div class="filters" data-for="{grid_id}" data-preset="{preset}" role="group" aria-label="Filter projects">{btns}</div>'


def band(inner):
    return f'<section class="band">{TRACES}<div class="wrap">{inner}</div></section>'


def sec(num, sid, title, blurb, body):
    return f"""<section class="sec" id="{sid}">
<div class="sec-label"><div class="inner" data-a="left"><span class="sec-num">{num}</span><h2>{title}</h2><p>{blurb}</p></div></div>
<div class="sec-body">{body}</div>
</section>"""


def page_hero(kicker, title, lede, side="", crumbs="", extra=""):
    cls = "pagehero" if side else "pagehero solo"
    cr = f'<div class="crumbs rise">{crumbs}</div>' if crumbs else ""
    return band(f"""<div class="{cls}"><div>{cr}<p class="kicker rise" style="--d:.05s">{kicker}</p><h1 class="rise" style="--d:.1s">{title}</h1><p class="lede rise" style="--d:.18s">{lede}</p>{extra}</div>{side}</div>""")


def write(name, html):
    (ROOT / name).write_text(html, encoding="utf-8", newline="\n")
    print("wrote", name)


# ---------------------------------------------------------------- pages

def build_home():
    fp = [p for p in C.PROJECTS]
    feature = fp[0]
    cards = card(feature, feature=True, anim="zoom") + "".join(card(p) for p in fp[1:]) + "".join(soon_card(*s) for s in C.SOON)
    hero = band(f"""<div class="hero">
<div>
<p class="im rise">Hello, I'm</p>
<h1 class="rise" style="--d:.08s">Aryan<span style="color:#ffd7c4">.</span></h1>
<p class="typed-line rise" style="--d:.16s"><span data-typed='{C.TYPED}'>FPGA &amp; digital design engineer</span><span class="caret" aria-hidden="true"></span></p>
<p class="lede rise" style="--d:.24s">{C.HOME_LEDE}</p>
<p class="seeking rise" style="--d:.32s">{C.SEEKING}</p>
<div class="btns rise" style="--d:.4s"><a class="btn solid" href="#projects">See my FPGA work {ICON['arrow']}</a><a class="btn" href="{LINKEDIN}">{ICON['li']}LinkedIn</a><a class="btn" href="{GITHUB}">{ICON['gh']}GitHub</a></div>
</div>
<figure class="portrait rise" style="--d:.15s">
<div class="media unwrap"><img src="aryan.jpg" width="800" height="800" alt="Portrait of Aryan" fetchpriority="high"></div>
<span class="corner c1"></span><span class="corner c2"></span><span class="corner c3"></span><span class="corner c4"></span>
<span class="chip-float f1">SystemVerilog</span><span class="chip-float f2">AXI4-Lite</span><span class="chip-float f3">Vivado</span>
<figcaption><span>Champaign, Illinois</span><span>UIUC · ECE</span></figcaption>
</figure>
</div>""")
    stats = '<div class="wrap"><div class="stats" data-a="up">' + "".join(
        f'<a class="stat" href="{s[4]}"><span class="k">{s[0]}</span><b><span data-count="{s[1]}">{s[1]}</span><small>{s[2]}</small></b><span>{s[3]}</span></a>'
        for s in C.STATS) + "</div></div>"

    about = sec("01", "about", "About", "Electrical Engineering at UIUC, focused on FPGAs.", f"""
<p class="lead" data-a="up">{C.ABOUT_LEAD}</p>
<div class="split">
<div class="prose" data-a="up">{C.ABOUT_BODY}<div class="panel" style="margin-top:1.4rem"><h3>What I'm working toward</h3><ul class="ticks">{''.join(f'<li>{t}</li>' for t in C.WORKING_TOWARD)}</ul></div></div>
<dl class="facts" data-a="right">{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in C.FACTS)}</dl>
</div>""")

    signal = sec("02", "signal", "Timing diagram", "One AXI4-Lite write and read-back, the transaction my HDMI text controller handles. Move the cursor across it.", """
<div class="timing" data-timing data-a="up">
<div class="timing-head"><span><b>AXI4-Lite · write then read</b> · text-controller register bus</span><span>hover or tap to probe ▸</span></div>
<div class="timing-scroll"></div>
<p class="timing-foot">Shaded beats mark VALID and READY both high: the transfer happens on that clock edge. Address and data values are illustrative; the protocol behavior matches the Lab 7 controller.</p>
</div>""")

    projects = sec("03", "projects", "Projects", "FPGA case studies first, then machine learning, embedded and software work.", f"""
{filters('grid-home')}
<div class="cards" id="grid-home">{cards}</div>""")

    skills = sec("04", "skills", "Skills", "Where each skill shows up in my FPGA projects.", matrix() + '<p class="legend"><span><i class="dot"></i> used in the project</span><span><i class="dot no"></i> not used</span></p>' + f"""
<div class="panel" data-a="up"><h3>Also comfortable with</h3>{tags(C.ALSO)}</div>""")

    exp = sec("05", "experience", "Experience", "Coursework, research and team roles.", zigzag(C.EXPERIENCE))
    edu = sec("06", "education", "Education", "", education())
    contact = f"""<section class="sec" id="contact" style="grid-template-columns:1fr"><div class="contact" data-a="zoom">
<p class="kicker">07 · Contact</p><h2>Let's build something that meets timing.</h2>
<p>{C.CONTACT_TEXT}</p>
<div class="links"><a class="linkrow" href="{LINKEDIN}"><span>LinkedIn</span><b>Message me →</b></a><a class="linkrow" href="{GITHUB}"><span>GitHub</span><b>@aryan47230 →</b></a></div>
</div></section>"""

    html = head("Aryan | FPGA & Digital Design Portfolio", C.META_DESC) + header("index.html") + \
        f'<main id="main">{hero}{stats}<div class="wrap">{about}{signal}{projects}{skills}{exp}{edu}{contact}</div></main>' + footer()
    write("index.html", html)


def matrix():
    cols = C.MATRIX_COLS
    head_cells = "".join(f'<th scope="col"><a href="{c[2]}.html" style="color:inherit;text-decoration:none">{c[0]}</a><small>{c[1]}</small></th>' for c in cols)
    rows = ""
    for grp, items in C.MATRIX:
        rows += f'<tr class="grp"><th colspan="{len(cols) + 1}" scope="rowgroup">{grp}</th></tr>'
        for name, marks in items:
            cells = "".join('<td><i class="dot" aria-label="yes"></i></td>' if m else '<td><i class="dot no" aria-label="no"></i></td>' for m in marks)
            rows += f'<tr><th scope="row">{name}</th>{cells}</tr>'
    return f'<div class="matrix" data-a="up"><table><caption class="sr" style="position:absolute;left:-9999px">Skills by project</caption><thead><tr><th scope="col">Skill</th>{head_cells}</tr></thead><tbody>{rows}</tbody></table></div>'


def zigzag(items):
    out = '<ol class="zz">'
    for i, e in enumerate(items):
        side = "left" if i % 2 == 0 else "right"
        more = f'<a class="more" href="{e["link"][0]}">{e["link"][1]} →</a>' if e.get("link") else ""
        bullets = "".join(f"<li>{b}</li>" for b in e["bullets"])
        out += f'<li data-a="{side}"><span class="when">{e["when"]}</span><div class="box"><h3>{e["role"]}</h3><p class="org">{e["org"]}</p><ul>{bullets}</ul>{more}</div></li>'
    return out + "</ol>"


def education():
    courses = "".join(f"<li><b>{c[0]}</b>{c[1]}</li>" for c in C.COURSES)
    return f"""<div class="panel" data-a="up"><div class="edu"><div class="logo" aria-hidden="true">I</div>
<div><h3>University of Illinois Urbana-Champaign</h3><p>B.S. Electrical Engineering · Computer Science minor</p></div>
<div class="when">Expected May 2028<br>Urbana-Champaign, IL</div></div>
<ul class="course-list">{courses}</ul></div>"""


def build_listing(name, title, kicker, lede, preset, three=True):
    cards = "".join(card(p) for p in C.PROJECTS) + "".join(soon_card(*s) for s in C.SOON)
    hero = page_hero(kicker, title, lede, crumbs='<a href="index.html">Home</a><span>/</span><span>Projects</span>')
    body = f"""<div class="wrap"><section class="sec" style="grid-template-columns:1fr;padding-top:64px">
<div class="sec-body">{filters('grid', preset)}<div class="cards{' three' if three else ''}" id="grid">{cards}</div></div></section></div>"""
    html = head(f"{title} | Aryan", lede) + header("projects.html") + f'<main id="main">{hero}{body}</main>' + footer()
    write(name, html)


def build_about():
    side = '<figure class="about-photo rise" style="--d:.15s"><div class="media unwrap"><img src="aryan.jpg" width="800" height="800" alt="Portrait of Aryan"></div></figure>'
    hero = page_hero("About · Champaign, Illinois", "About me", C.ABOUT_LEAD, side=side,
                     crumbs='<a href="index.html">Home</a><span>/</span><span>About</span>',
                     extra=f'<div class="btns rise" style="--d:.26s;margin-top:1.4rem"><a class="btn solid" href="index.html#projects">See projects {ICON["arrow"]}</a><a class="btn" href="{LINKEDIN}">{ICON["li"]}LinkedIn</a></div>')
    s1 = sec("01", "story", "Story", "How I got into digital design.", f'<div class="prose" data-a="up">{C.ABOUT_BODY}{C.ABOUT_MORE}</div>')
    s2 = sec("02", "focus", "Focus", "What I'm looking for next.", f"""<div class="split"><div class="panel" data-a="up"><h3>Where I want to grow</h3><ul class="ticks">{''.join(f'<li>{t}</li>' for t in C.WORKING_TOWARD)}</ul></div>
<dl class="facts" data-a="right">{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in C.FACTS)}</dl></div>""")
    s3 = sec("03", "interests", "Beyond FPGAs", "Other areas I've built in.", '<div class="cards">' + "".join(card(p) for p in C.PROJECTS if p["cat"] != "fpga") + "</div>")
    s4 = sec("04", "education", "Education", "", education())
    html = head("About | Aryan", C.META_DESC) + header("about.html") + f'<main id="main">{hero}<div class="wrap">{s1}{s2}{s3}{s4}</div></main>' + footer()
    write("about.html", html)


def build_experience():
    hero = page_hero("Experience", "Where I've worked", "Digital systems coursework, undergraduate research, an autonomous vehicle team and a student software team.",
                     crumbs='<a href="index.html">Home</a><span>/</span><span>Experience</span>')
    s1 = sec("01", "timeline", "Timeline", "Most recent first.", zigzag(C.EXPERIENCE))
    s2 = sec("02", "education", "Education", "", education())
    html = head("Experience | Aryan", "Experience in FPGA coursework, research, robotics and software teams.") + header("experience.html") + \
        f'<main id="main">{hero}<div class="wrap">{s1}{s2}</div></main>' + footer()
    write("experience.html", html)


def build_case(i, p):
    meta = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["meta"])
    if p.get("img"):
        w, h = p["size"]
        cover_img = p.get("cover", p["img"])
        cw, ch = p.get("cover_size", p["size"])
        side = f'<figure class="cover{" fill" if p.get("fill") else ""} rise" style="--d:.2s"><img src="{cover_img}" width="{cw}" height="{ch}" alt="{p["alt"]}" style="view-transition-name:p-{p["slug"]}"></figure>'
    else:
        side = f'<figure class="cover rise" style="--d:.2s"><div style="width:100%;height:100%;view-transition-name:p-{p["slug"]}">{gthumb(p["flow"])}</div></figure>'
    crumbs = f'<a href="index.html">Home</a><span>/</span><a href="projects.html">Projects</a><span>/</span><span>{p["short"]}</span>'
    hero = page_hero(p["eyebrow"], p["title"], p["summary"], side=side, crumbs=crumbs,
                     extra=f'<div class="rise" style="--d:.26s">{tags(p["tags"])}<dl class="meta">{meta}</dl></div>')
    body = C.CASES[p["slug"]]
    secs = re.findall(r'<section id="([^"]+)" data-toc="([^"]+)"', body)
    toc = '<aside class="toc"><nav aria-label="On this page"><span class="t">On this page</span>' + "".join(f'<a href="#{a}">{b}</a>' for a, b in secs) + "</nav></aside>"
    prev_p = C.PROJECTS[i - 1] if i > 0 else None
    next_p = C.PROJECTS[i + 1] if i + 1 < len(C.PROJECTS) else C.PROJECTS[0]
    pn = '<nav class="pn" aria-label="More projects">'
    if prev_p:
        pn += f'<a class="prev" href="{prev_p["slug"]}.html" data-a="left"><span>← Previous</span><b>{prev_p["title"]}</b></a>'
    pn += f'<a class="next" href="{next_p["slug"]}.html" data-a="right"><span>Next →</span><b>{next_p["title"]}</b></a></nav>'
    html = head(f'{p["title"]} | Aryan', p["summary"], p.get("img") or "aryan.jpg") + header("projects.html") + \
        f'<main id="main">{hero}<div class="wrap"><div class="case">{toc}<article class="content">{body}{pn}</article></div></div></main>' + footer()
    write(p["slug"] + ".html", html)


def main():
    build_home()
    build_listing("projects.html", "Projects", "All work", "FPGA and RTL case studies first, then machine learning, embedded systems and software. Filter by area.", "all")
    build_listing("hardware.html", "FPGA &amp; digital design", "Projects · FPGA", "RTL architecture, AXI integration, video output and timing analysis on AMD FPGAs.", "fpga")
    build_listing("ml.html", "Machine learning", "Projects · ML", "Plots and experiments from ECE 364 and an exoplanet regression model.", "ml")
    build_listing("embedded.html", "Embedded &amp; robotics", "Projects · Embedded", "Sensors, microcontrollers and an autonomous-vehicle perception stack.", "embedded")
    build_listing("swe.html", "Software", "Projects · Software", "Data pipelines, an Android app and systems programming in C.", "sw")
    build_about()
    build_experience()
    for i, p in enumerate(C.PROJECTS):
        build_case(i, p)
    print("asset version", V)


if __name__ == "__main__":
    main()

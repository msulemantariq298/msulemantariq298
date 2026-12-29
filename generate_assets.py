"""Rebuild the profile README and its desktop and compact SVG layouts."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

INK, BODY, MUTED = "#F6F7F9", "#C6C9D0", "#A5ACB8"
EDGE, BLACK, SURFACE = "#2A2D33", "#0B0C0F", "#111317"
SANS = "Arial, Helvetica, sans-serif"
MONO = "Consolas, 'Liberation Mono', monospace"

URLS = {
    "c-portfolio": "https://suleman-portfolio-tan.vercel.app/",
    "c-linkedin": "https://www.linkedin.com/in/muhammad-suleman-tariq-ab32a9328/",
    "c-email": "mailto:msulemantariq298@gmail.com",
    "p-dukaanos": "https://dukaanos-xi.vercel.app/",
    "p-nusoc": "https://nust-soc.vercel.app/",
    "p-madni": "https://madni-mehfil.vercel.app/",
    "p-traffic": "https://github.com/UsmanAnsari243/Traffic-Conflict-Analysis",
    "source": "https://github.com/rehmanoncloud9/dukaanos",
    "demo": "https://youtu.be/vdmPSENfoJM",
    "results": "https://hh.etlonline.org/competitions/hackathon-innovation-sprint-competition-cye-2026-mwihw2ix/leaderboard",
    "p-velora": "https://github.com/msulemantariq298/Velora",
    "p-usb": "https://github.com/msulemantariq298/USB-Analyzer",
    "p-matchmaking": "https://github.com/msulemantariq298/Multiplayer-Matchmaking-System-OOP-",
    "p-tetris": "https://github.com/msulemantariq298/Tetris",
    "studies": "https://suleman-portfolio-tan.vercel.app/projects",
    "credentials": "https://suleman-portfolio-tan.vercel.app/certificates",
    "contact": "mailto:msulemantariq298@gmail.com",
}

# Each pair of description lines is joined for wide screens.
PROJECTS = [
    ("dukaanos", "DukaanOS", "Next.js · PostgreSQL · AI",
     "Shopkeepers can log sales in Urdu or turn", "photos of handwritten slips into ledger entries.",
     "M3 4h18v13l-3 3-3-3-3 3-3-3-3 3-3-3z M7 8h10M7 12h6"),
    ("nusoc", "NuSoc", "Next.js · TypeScript · Tailwind",
     "Explore 86 societies across 16 NUST schools,", "find open roles and browse campus events.",
     "M3 20h18M5 16V10m5 6V10m4 6V10m5 6V10M2 7l10-5 10 5z"),
    ("madni", "Madni Mehfil", "Web Audio · Networking · Vercel",
     "Guests scan a QR code to hear a recitation", "in sync across phones on the same Wi-Fi.",
     "M2 10v4m4-8v12m4-16v20m4-15v10m4-12v14m4-9v4"),
    ("traffic", "Traffic Conflict Analysis", "Python · OpenCV · YOLO · Docker",
     "I tracked vehicles and corrected camera motion", "to estimate speed from traffic footage.",
     "M3 8V3h5m8 0h5v5m0 8v5h-5m-8 0H3v-5M7 9h10v6H7z"),
    ("velora", "Velora", "Next.js · React · TypeScript · Supabase",
     "Design a bracelet and see the price change", "as you choose each bead.",
     "M2 9l5-6h10l5 6-10 12zM2 9h20M8 9l4 12 4-12-4-6z"),
    ("usb", "USB-Analyzer", "Python · FastAPI · SQLite · WebSockets",
     "A local timeline of USB activity, file checks", "and alerts that keeps typed text private.",
     "M12 18V3m-3 3 3-4 3 4M12 16l-6-4V9m6 4 6-4V6m-1-1h2v2h-2zM5 8h2v2H5zM14 20a2 2 0 1 1-4 0 2 2 0 1 1 4 0"),
    ("matchmaking", "Multiplayer Matchmaking", "Java · OOP · Data structures",
     "I built the rating check that pairs players", "within each queue’s allowed skill range.",
     "M2 6h3c7 0 7 12 14 12h3m-3-3 3 3-3 3M2 18h3c3 0 4-2 5-3m4-6c1-2 2-3 5-3h3m-3-3 3 3-3 3"),
    ("tetris", "Tetris", "C++ · raylib",
     "I built the game loop, collision detection", "and high score tracking in C++ with raylib.",
     "M2 5h20v7h-7v7H9v-7H2zM9 5v7h6V5"),
]

SKILLS = [
    ("Programming", "TypeScript · JavaScript · Python · C++ · Java · SQL"),
    ("Frontend", "React · Next.js · Tailwind CSS · Zustand · HTML · CSS"),
    ("Backend & data", "FastAPI · Node.js · WebSockets|PostgreSQL · SQLite · Supabase"),
    ("Game development", "raylib · Game loops · Collision detection|Multiplayer matchmaking"),
    ("Computer vision", "OpenCV · YOLO · BoT-SORT|ByteTrack · Optical flow"),
    ("DevOps & tools", "Docker · Docker Compose · GitHub Actions|Git · Linux · Vercel"),
]

LINKS = [
    ("c-portfolio", "Portfolio", "M2 5h20v14H2zM2 9h20M5 7h.3m2.5 0h.3"),
    ("c-linkedin", "LinkedIn", "M3 9h4v12H3zM7 5a2 2 0 1 1-4 0 2 2 0 0 1 4 0M11 9h4v2c2-4 7-3 7 2v8h-4v-7c0-3-3-3-3 0v7h-4z"),
    ("c-email", "Email", "M2 5h20v14H2zM2 6l10 7 10-7"),
    ("source", "DukaanOS source", "M8 6l-6 6 6 6m8-12 6 6-6 6M14 3l-4 18"),
    ("demo", "Watch demo", "M6 3l14 9-14 9z"),
    ("results", "CYE 2026 results", "M6 3h12v6a6 6 0 0 1-12 0zM6 5H2q0 7 5 7m11-7h4q0 7-5 7M12 15v6m-5 0h10"),
    ("studies", "All eight case studies", "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z"),
    ("credentials", "Certificates", "M18 9a6 6 0 1 1-12 0 6 6 0 0 1 12 0M8 14l-1 8 5-3 5 3-1-8"),
]


def text(x, y, value, size=17, color=BODY, weight=400, *, end=False, mono=False):
    font = MONO if mono else SANS
    anchor = "end" if end else "start"
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" '
            f'font-size="{size}" font-weight="{weight}" fill="{color}">{escape(value)}</text>')


def icon(x, y, path, size=22, color=INK):
    return (f'<path d="{path}" transform="translate({x} {y}) scale({size/24:.4f})" '
            f'fill="none" stroke="{color}" stroke-width="1.65" stroke-linejoin="round" '
            'stroke-linecap="round"/>')


def arrow(right, center):
    return icon(right-20, center-10, "M5 19 19 5M5 5h14v14", 20, MUTED)


def rule(y, w, pad):
    return f'<path d="M{pad} {y}H{w-pad}" stroke="{EDGE}"/>'


def panel(name, compact, w, h, title, body, bg=BLACK, left=0, right=0):
    variant = "compact" if compact else "dark"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{escape(title)}</title>
<rect x="{left+.5}" y=".5" width="{w-left-right-1}" height="{h-1}" rx="12" fill="{bg}" stroke="{EDGE}"/>
{body}
</svg>
"""
    (OUT / f"{name}-{variant}.svg").write_text(svg, encoding="utf-8")


def orbit():
    # A monochrome version of the portfolio's sun, drawn entirely in SVG.
    return """
<defs>
  <radialGradient id="halo">
    <stop stop-color="#8c9bb6" stop-opacity=".36"/><stop offset="1" stop-color="#7589ab" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="sun" cx=".29" cy=".21" r=".82">
    <stop stop-color="#fff"/><stop offset=".32" stop-color="#d0d4de"/>
    <stop offset=".69" stop-color="#707987"/><stop offset=".93" stop-color="#232832"/>
    <stop offset="1" stop-color="#171921"/>
  </radialGradient>
</defs>
<style>
@keyframes breathe {50%{opacity:.38}}
.light {animation:breathe 4.8s ease-in-out infinite}
@media(prefers-reduced-motion:reduce){.light{animation:none}}
</style>
<circle class="light" r="168" fill="url(#halo)"/>
<g transform="rotate(-24)" fill="none" stroke="#87909F">
  <ellipse rx="178" ry="62" opacity=".27"/>
  <ellipse rx="145" ry="43" opacity=".48"/>
  <ellipse rx="115" ry="28" opacity=".7"/>
  <circle r="55" fill="url(#sun)" stroke="#d6dce7" stroke-opacity=".45"/>
  <path d="M-115 0a115 28 0 0 0 230 0" stroke="#e3e8ee"/>
  <path d="M-145 0a145 43 0 0 0 290 0" stroke="#adb9cd" opacity=".8"/>
  <g stroke="none" fill="#f7faff">
    <circle cx="115" r="4"/>
    <circle cx="-116" cy="25.8" r="3"/><circle cx="142.4" cy="37.2" r="2.5"/>
  </g>
</g>
<path d="M-83-72v16m-8-8h16m180 101v10m-5-5h10" stroke="#dce3ee"/>
"""


def hero(compact, w, pad):
    h = 198 if compact else 208
    label = "Muhammad Suleman Tariq"
    art = "translate(328 37) scale(.34)" if compact else "translate(710 103)"
    body = f'<g transform="{art}">{orbit()}</g>'
    body += f'<circle cx="{pad+4}" cy="34" r="4" fill="{INK}" class="light"/>'
    body += text(pad+18, 39, "OPEN TO INTERNSHIPS", 14, INK, mono=True)
    body += text(pad, 94 if compact else 99, label, 26 if compact else 39, INK, 700)
    body += text(pad, 131 if compact else 139, "Software Developer", 19 if compact else 21, INK)
    body += text(pad, 165 if compact else 172, "BS Computer Science  ·  NUST  ·  Class of 2029", 15 if compact else 17)
    panel("hero", compact, w, h, label, body)


def heading(number, title, extra, w, pad):
    return (text(pad, 40, f"{number:02}", 15, MUTED, mono=True)
            + text(pad+38, 42, title, 22 if w < 500 else 24, INK, 700)
            + (text(w-pad, 40, extra, 13, MUTED, end=True, mono=True) if extra else ""))


def project(compact, w, pad, data):
    slug, name, tools, first, last, mark = data
    height = 143 if compact else 106
    if slug == "dukaanos":
        tools = "CYE 2026 finalist · " + tools
    box = 34 if compact else 50
    y = 16 if compact else 28
    body = f'<rect x="{pad}" y="{y}" width="{box}" height="{box}" rx="9" fill="#191C22" stroke="{EDGE}"/>'
    inset = 7 if compact else 12
    body += icon(pad+inset, y+inset, mark, box-2*inset)
    x = pad + box + (12 if compact else 20)
    body += text(x, 40 if compact else 44, name, 19 if compact else 21, INK, 700)
    body += arrow(w-pad, 33 if compact else 37)
    if compact:
        body += text(pad, 76, first, 16) + text(pad, 98, last, 16)
        body += text(pad, 126, tools, 14, MUTED, mono=True)
    else:
        body += text(x, 76, first+" "+last, 17)
        body += text(w-pad-38, 42, tools, 15, MUTED, end=True, mono=True)
    panel("p-"+slug, compact, w, height, name, body, SURFACE)


def link_row(compact, group):
    count = len(group)
    width = (132 if count == 3 else 198) if compact else 900 // count
    for i, (key, label, symbol) in enumerate(group):
        left = 0 if i == 0 else 3
        right = 0 if i == count-1 else 3
        if compact:
            short = {"source": "Source", "results": "CYE results", "studies": "Case studies",
                     "demo": "Demo"}.get(key, label)
            body = icon(left+10, 17, symbol, 17) + text(left+34, 31, short, 14, INK, 700)
        else:
            body = icon(left+26, 20, symbol)
            body += text(left+64, 37, label, 17, INK, 700) + arrow(width-right-24, 31)
        panel(key, compact, width, 52 if compact else 62, label, body, SURFACE, left, right)


def render(compact):
    w, pad = (400, 20) if compact else (900, 32)
    hero(compact, w, pad)
    for group in [LINKS[:3], LINKS[3:6], LINKS[6:]]:
        link_row(compact, group)
    for data in PROJECTS:
        project(compact, w, pad, data)

    body = heading(1, "About me", "ISLAMABAD, PK", w, pad)
    lines = [
        "I’m a Computer Science student at NUST with a",
        "passion for game development, software",
        "engineering and creative problem-solving.",
        "I build full-stack applications, explore artificial",
        "intelligence and computer vision, and enjoy",
        "learning how complex systems work. I’m",
        "particularly interested in combining technical",
        "precision with creative thinking to build",
        "meaningful digital experiences.",
    ] if compact else [
        "I’m a Computer Science student at NUST with a passion for game development, software",
        "engineering and creative problem-solving. I build full-stack applications, explore artificial",
        "intelligence and computer vision, and enjoy learning how complex systems work.",
        "I’m particularly interested in combining technical precision with creative thinking to build",
        "meaningful digital experiences.",
    ]
    for i, row in enumerate(lines):
        body += text(pad, 77+i*25, row, 16 if compact else 17)
    panel("about", compact, w, 82+len(lines)*25, "About me", body)
    for key, number, title in [("selected", 2, "Selected work"), ("more", 3, "More projects")]:
        panel(key, compact, w, 68, title, heading(number, title, "04 PROJECTS", w, pad))

    body = heading(4, "Engineering stack", "" if compact else "SKILLS & TOOLS", w, pad)
    y = 65
    for name, items in SKILLS:
        body += rule(y, w, pad)
        body += text(pad, y+28 if compact else y+32, name, 17, INK, 700)
        if compact:
            rows = items.split("|")
            for j, row in enumerate(rows):
                body += text(pad, y+52+j*21, row, 15)
            y += 70+21*(len(rows)-1)
        else:
            body += text(240, y+32, items.replace("|", " · "), 17)
            y += 52
    panel("stack", compact, w, y+10, "Engineering stack", body)
    body = heading(5, "Get in touch", "", w, pad) + arrow(w-pad, 34)
    if compact:
        body += text(pad, 76, "I’m open to software engineering internships", 16)
        body += text(pad, 99, "and open-source collaborations.", 16)
    else:
        body += text(pad, 76, "I’m open to software engineering internships and open-source collaborations.")
    body += text(pad, 135 if compact else 111, URLS["contact"][7:], 17, INK, 700)
    panel("contact", compact, w, 161 if compact else 140, "Get in touch", body)


def picture(key, alt, width="100%"):
    # GitHub supports picture sources, but strips layout CSS from README HTML.
    tag = (f'<picture><source media="(max-width: 767px)" srcset="assets/{key}-compact.svg">'
           f'<img src="assets/{key}-dark.svg" alt="{escape(alt)}" width="{width}"></picture>')
    return f'<a href="{escape(URLS[key])}">{tag}</a>' if key in URLS else tag


def actions(group):
    # Keep anchors adjacent so whitespace cannot wrap the last link.
    return "".join(picture(key, title, "33.33%" if len(group) == 3 else "50%")
                   for key, title, _ in group)


def readme():
    rows = [
        picture("hero", "Muhammad Suleman Tariq — Software Developer · BS Computer Science at NUST · Class of 2029"),
        actions(LINKS[:3]),
        picture("about", "I study Computer Science at NUST in Islamabad. I build full-stack applications and explore game development, AI and computer vision."),
    ]
    for i, (slug, title, tools, first, last, _) in enumerate(PROJECTS):
        if i == 0:
            rows.append(picture("selected", "Selected work"))
        if i == 4:
            rows.append(picture("more", "More projects"))
        award = " CYE 2026 Innovation Sprint finalist." if slug == "dukaanos" else ""
        rows.append(picture("p-"+slug, f"{title} — {first} {last} {tools}.{award}"))
        if slug == "dukaanos":
            rows.append(actions(LINKS[3:6]))
    rows.extend([
        actions(LINKS[6:]),
        picture("stack", "Engineering stack — " + " / ".join(
            name + " — " + skills.replace("|", " · ") for name, skills in SKILLS)),
        picture("contact", "Open to software engineering internships and open-source collaborations. Email " + URLS["contact"][7:]),
    ])
    markup = '<div align="center">\n' + "<br>\n".join(rows) + "\n</div>\n"
    (ROOT / "README.md").write_text(markup, encoding="utf-8")


if __name__ == "__main__":
    render(False)
    render(True)
    readme()

"""Generate adaptive monochrome (dark + light) animated SVG assets for msulemantariq298."""

from pathlib import Path
from xml.sax.saxutils import escape

OUT_DIR = Path(__file__).parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#09090B",
        "card": "#111113",
        "border": "#27272A",
        "ink": "#FAFAFA",
        "muted": "#A1A1AA",
        "subtle": "#71717A",
        "pill_bg": "#18181B",
        "pill_ink": "#E4E4E7",
    },
    "light": {
        "bg": "#FFFFFF",
        "card": "#FAFAFA",
        "border": "#E4E4E7",
        "ink": "#09090B",
        "muted": "#52525B",
        "subtle": "#71717A",
        "pill_bg": "#F4F4F5",
        "pill_ink": "#18181B",
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

REDUCED_MOTION = "@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; } }"


def write_svg(name: str, mode: str, content: str) -> None:
    (OUT_DIR / f"{name}-{mode}.svg").write_text(content.strip() + "\n", encoding="utf-8")


def render_hero(t: dict) -> str:
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 220" width="900" height="220" role="img" aria-label="Muhammad Suleman Tariq — Software developer and BS Computer Science student at NUST">
  <style>
    @keyframes pulseDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
    @keyframes fadeUp {{ from {{ opacity: 0; transform: translateY(4px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    @keyframes scanLine {{ 0% {{ transform: translateX(-180px); opacity: 0; }} 20%, 80% {{ opacity: 0.85; }} 100% {{ transform: translateX(880px); opacity: 0; }} }}
    .dot {{ animation: pulseDot 2.6s ease-in-out infinite; }}
    .title {{ animation: fadeUp 0.6s ease-out both; }}
    .sub {{ animation: fadeUp 0.7s ease-out 0.1s both; }}
    .scan {{ animation: scanLine 7s ease-in-out infinite; }}
    {REDUCED_MOTION}
  </style>
  <defs>
    <pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse">
      <path d="M 30 0 L 0 0 0 30" fill="none" stroke="{t['border']}" stroke-width="0.6" opacity="0.45"/>
    </pattern>
    <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['ink']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['ink']}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{t['ink']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="divider-clip"><rect x="36" y="53" width="828" height="2"/></clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="219" rx="14" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="1" y="1" width="898" height="218" rx="13" fill="url(#grid)" opacity="0.55"/>
  <line x1="36" y1="54" x2="864" y2="54" stroke="{t['border']}" stroke-width="1"/>
  <g clip-path="url(#divider-clip)"><rect class="scan" x="0" y="53" width="160" height="2" fill="url(#sweep)"/></g>

  <text x="36" y="34" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.8" fill="{t['subtle']}">NUST · COMPUTER SCIENCE · ISLAMABAD</text>

  <circle class="dot" cx="680" cy="30" r="3.5" fill="{t['ink']}"/>
  <text x="692" y="34" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.4" fill="{t['muted']}">OPEN TO INTERNSHIPS</text>

  <text class="title" x="36" y="112" font-family="{FONT_SANS}" font-size="38" font-weight="700" letter-spacing="-1.0" fill="{t['ink']}">Muhammad Suleman Tariq</text>
  <text class="sub" x="36" y="146" font-family="{FONT_SANS}" font-size="17" font-weight="500" fill="{t['muted']}">Software Developer · BS Computer Science at NUST · Class of 2029</text>
  <text class="sub" x="36" y="184" font-family="{FONT_MONO}" font-size="12.5" fill="{t['subtle']}">Full-stack development · Game development · Computer vision</text>
</svg>
"""


def render_link_card(label: str, sublabel: str, icon_path: str, t: dict) -> str:
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 68" width="440" height="68" role="img" aria-label="{escape(label)}">
  <rect x="0.5" y="0.5" width="439" height="67" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <g transform="translate(22, 22)" fill="none" stroke="{t['ink']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
    {icon_path}
  </g>
  <text x="58" y="31" font-family="{FONT_SANS}" font-size="15" font-weight="600" fill="{t['ink']}">{escape(label)}</text>
  <text x="58" y="49" font-family="{FONT_MONO}" font-size="11.5" fill="{t['subtle']}">{escape(sublabel)}</text>
  <text x="410" y="39" text-anchor="end" font-family="{FONT_MONO}" font-size="16" fill="{t['muted']}">&#x2197;</text>
</svg>
"""


def project_micro_svg(slug: str, t: dict) -> tuple[str, str]:
    """Return (css, svg_group) placed at top-right without overlapping text."""
    ink, muted, border = t["ink"], t["muted"], t["border"]
    if slug == "p-nusoc":
        css = "@keyframes nPulse { 0%, 100% { opacity: 0.35; } 50% { opacity: 1; } } .n1{animation:nPulse 3s ease-in-out 0s infinite} .n2{animation:nPulse 3s ease-in-out .6s infinite} .n3{animation:nPulse 3s ease-in-out 1.2s infinite} .n4{animation:nPulse 3s ease-in-out 1.8s infinite}"
        g = f'<g transform="translate(344, 22)"><line x1="6" y1="14" x2="20" y2="6" stroke="{border}" stroke-width="1.2"/><line x1="20" y1="6" x2="36" y2="16" stroke="{border}" stroke-width="1.2"/><line x1="6" y1="14" x2="22" y2="24" stroke="{border}" stroke-width="1.2"/><line x1="22" y1="24" x2="36" y2="16" stroke="{border}" stroke-width="1.2"/><circle class="n1" cx="6" cy="14" r="3" fill="{ink}"/><circle class="n2" cx="20" cy="6" r="3" fill="{ink}"/><circle class="n3" cx="36" cy="16" r="3" fill="{ink}"/><circle class="n4" cx="22" cy="24" r="3" fill="{ink}"/></g>'
        return css, g
    if slug == "p-dukaanos":
        css = "@keyframes blk { 0%, 100% { opacity: 0.3; } 40% { opacity: 1; } } .b1{animation:blk 3.2s ease-in-out 0s infinite} .b2{animation:blk 3.2s ease-in-out .7s infinite} .b3{animation:blk 3.2s ease-in-out 1.4s infinite}"
        g = f'<g transform="translate(342, 24)"><line x1="10" y1="10" x2="36" y2="10" stroke="{border}" stroke-width="1.2"/><rect class="b1" x="2" y="5" width="10" height="10" rx="2" fill="none" stroke="{ink}" stroke-width="1.4"/><rect class="b2" x="18" y="5" width="10" height="10" rx="2" fill="none" stroke="{ink}" stroke-width="1.4"/><rect class="b3" x="34" y="5" width="10" height="10" rx="2" fill="{ink}"/></g>'
        return css, g
    if slug == "p-usb":
        css = "@keyframes bar { 0%, 100% { transform: scaleY(0.35); opacity: 0.4; } 50% { transform: scaleY(1); opacity: 1; } } .w1,.w2,.w3,.w4,.w5{transform-box:fill-box;transform-origin:bottom} .w1{animation:bar 1.8s ease-in-out 0s infinite} .w2{animation:bar 1.8s ease-in-out .2s infinite} .w3{animation:bar 1.8s ease-in-out .4s infinite} .w4{animation:bar 1.8s ease-in-out .6s infinite} .w5{animation:bar 1.8s ease-in-out .8s infinite}"
        g = f'<g transform="translate(346, 22)"><rect class="w1" x="0" y="8" width="4" height="14" rx="1.5" fill="{ink}"/><rect class="w2" x="8" y="4" width="4" height="18" rx="1.5" fill="{ink}"/><rect class="w3" x="16" y="0" width="4" height="22" rx="1.5" fill="{ink}"/><rect class="w4" x="24" y="6" width="4" height="16" rx="1.5" fill="{ink}"/><rect class="w5" x="32" y="10" width="4" height="12" rx="1.5" fill="{ink}"/></g>'
        return css, g
    if slug == "p-velora":
        css = "@keyframes gem { 0%, 100% { opacity: 0.35; } 50% { opacity: 1; } } .g1{animation:gem 3.6s ease-in-out 0s infinite} .g2{animation:gem 3.6s ease-in-out 1.2s infinite}"
        g = f'<g transform="translate(348, 22)" fill="none" stroke-width="1.3"><polygon class="g1" points="16,2 28,10 16,24 4,10" stroke="{ink}"/><polyline class="g2" points="4,10 28,10" stroke="{muted}"/><polyline class="g2" points="10,2 16,10 22,2" stroke="{muted}"/></g>'
        return css, g
    if slug == "p-madni":
        css = "@keyframes pkt { 0% { transform: translateX(0px); opacity: 0; } 20%, 80% { opacity: 1; } 100% { transform: translateX(28px); opacity: 0; } } .pkt{animation:pkt 2.4s ease-in-out infinite}"
        g = f'<g transform="translate(344, 26)"><line x1="6" y1="8" x2="36" y2="8" stroke="{border}" stroke-width="1.3"/><circle cx="6" cy="8" r="3.5" fill="none" stroke="{ink}" stroke-width="1.3"/><circle cx="36" cy="8" r="3.5" fill="none" stroke="{ink}" stroke-width="1.3"/><circle class="pkt" cx="7" cy="8" r="2.2" fill="{ink}"/></g>'
        return css, g
    if slug == "p-traffic":
        css = "@keyframes boxPing { 0%, 100% { opacity: 0.35; } 50% { opacity: 1; } } .tb{animation:boxPing 2.4s ease-in-out infinite}"
        g = f'<g transform="translate(344, 22)" fill="none"><rect class="tb" x="2" y="2" width="16" height="14" rx="2" stroke="{ink}" stroke-width="1.3" stroke-dasharray="3 2"/><rect x="24" y="8" width="14" height="12" rx="2" stroke="{muted}" stroke-width="1.2"/><line x1="18" y1="9" x2="24" y2="14" stroke="{border}" stroke-width="1.2"/></g>'
        return css, g
    if slug == "p-tetris":
        css = "@keyframes drop { 0%, 100% { transform: translateY(0px); opacity: 0.9; } 50% { transform: translateY(5px); opacity: 0.45; } } .tf{animation:drop 2.2s ease-in-out infinite}"
        g = f'<g transform="translate(348, 16)"><g class="tf"><rect x="8" y="0" width="6" height="6" rx="1" fill="{ink}"/><rect x="2" y="6" width="6" height="6" rx="1" fill="{ink}"/><rect x="8" y="6" width="6" height="6" rx="1" fill="{ink}"/><rect x="14" y="6" width="6" height="6" rx="1" fill="{ink}"/></g><rect x="2" y="18" width="6" height="6" rx="1" fill="none" stroke="{muted}" stroke-width="1.1"/><rect x="8" y="18" width="6" height="6" rx="1" fill="none" stroke="{muted}" stroke-width="1.1"/><rect x="14" y="18" width="6" height="6" rx="1" fill="none" stroke="{muted}" stroke-width="1.1"/><rect x="20" y="18" width="6" height="6" rx="1" fill="{ink}" opacity="0.5"/></g>'
        return css, g
    # p-matchmaking
    css = "@keyframes pairL { 0%, 100% { transform: translateX(0px); } 50% { transform: translateX(6px); } } @keyframes pairR { 0%, 100% { transform: translateX(0px); } 50% { transform: translateX(-6px); } } .pl{animation:pairL 2.6s ease-in-out infinite} .pr{animation:pairR 2.6s ease-in-out infinite}"
    g = f'<g transform="translate(344, 26)"><circle class="pl" cx="8" cy="8" r="3.5" fill="{ink}"/><circle cx="21" cy="8" r="2.5" fill="none" stroke="{muted}" stroke-width="1.2"/><circle class="pr" cx="34" cy="8" r="3.5" fill="{ink}"/></g>'
    return css, g


def render_project_card(slug: str, tag: str, title: str, line1: str, line2: str, stack: list[str], t: dict) -> str:
    pills_svg = []
    x = 24
    for item in stack:
        w = max(44, len(item) * 7 + 18)
        pills_svg.append(
            f'<rect x="{x}" y="136" width="{w}" height="24" rx="6" fill="{t["pill_bg"]}" stroke="{t["border"]}" stroke-width="0.8"/>'
            f'<text x="{x + w / 2:.1f}" y="152" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{t["pill_ink"]}">{escape(item)}</text>'
        )
        x += w + 8

    css, micro = project_micro_svg(slug, t)
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 184" width="440" height="184" role="img" aria-label="{escape(title)}">
  <style>{css} {REDUCED_MOTION}</style>
  <rect x="0.5" y="0.5" width="439" height="183" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="24" y="30" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.4" fill="{t['subtle']}">{escape(tag)}</text>
  {micro}
  <text x="416" y="32" text-anchor="end" font-family="{FONT_MONO}" font-size="15" fill="{t['muted']}">&#x2197;</text>
  <text x="24" y="64" font-family="{FONT_SANS}" font-size="21" font-weight="700" letter-spacing="-0.4" fill="{t['ink']}">{escape(title)}</text>
  <text x="24" y="92" font-family="{FONT_SANS}" font-size="13.5" fill="{t['muted']}">{escape(line1)}</text>
  <text x="24" y="112" font-family="{FONT_SANS}" font-size="13.5" fill="{t['muted']}">{escape(line2)}</text>
  {''.join(pills_svg)}
</svg>
"""


def render_footer(t: dict) -> str:
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 56" width="900" height="56" role="img" aria-label="Footer">
  <rect x="0.5" y="0.5" width="899" height="55" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="28" y="33" font-family="{FONT_MONO}" font-size="11.5" fill="{t['subtle']}">msulemantariq298 · NUST</text>
  <text x="872" y="33" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" fill="{t['muted']}">Build with clarity. Ship with precision.</text>
</svg>
"""


PROJECTS = [
    ("p-dukaanos", "CYE 2026 FINALIST · FINTECH", "DukaanOS", "Shopkeepers record sales in Urdu or photograph", "a handwritten slip to create a ledger entry.", ["Next.js", "PostgreSQL", "Ed25519", "AI"]),
    ("p-usb", "SYSTEMS · LOCAL", "USB-Analyzer", "A local timeline of device connections, file checks", "and input alerts that keeps typed text private.", ["Python", "FastAPI", "SQLite", "WebSockets"]),
    ("p-nusoc", "86 SOCIETIES · 16 SCHOOLS", "NuSoc", "NUST students can find societies by interest,", "check open roles and browse campus events.", ["Next.js", "TypeScript", "Tailwind"]),
    ("p-velora", "FULL-STACK · E-COMMERCE", "Velora", "Interactive bracelet designer in React that", "updates pricing live as shoppers choose beads.", ["Next.js", "React", "TypeScript", "Supabase"]),
    ("p-madni", "COMPUTER NETWORKS · LIVE", "Madni Mehfil", "Guests scan a QR code to join a recitation in sync", "with other phones on the same Wi-Fi network.", ["Web audio", "Networking", "Vercel"]),
    ("p-traffic", "AI · COMPUTER VISION", "Traffic Conflict Analysis", "I tracked vehicles and corrected for camera motion", "to estimate speed from traffic footage.", ["Python", "OpenCV", "YOLO", "Docker"]),
    ("p-matchmaking", "JAVA · OBJECT-ORIENTED", "Multiplayer Matchmaking", "I wrote the rating check that pairs players", "within each competitive queue’s allowed range.", ["Java", "OOP", "Data Structures"]),
    ("p-tetris", "C++ · RAYLIB", "Tetris", "I built the game loop, collision checks and", "high score tracking in C++ with raylib.", ["C++", "raylib", "Game Loop"]),
]

LINK_ICONS = {
    "c-portfolio": ("Portfolio", "suleman-portfolio-tan.vercel.app", '<polygon points="12,2 21,7 21,17 12,22 3,17 3,7"/><circle cx="12" cy="12" r="2.2"/>'),
    "c-linkedin": ("LinkedIn", "linkedin.com/in/muhammad-suleman-tariq", '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>'),
    "c-email": ("Email", "msulemantariq298@gmail.com", '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'),
}


INTRO = ["I'm a Computer Science student at NUST with a passion for game development, software "
 'engineering and creative problem-solving.',
 'I build full-stack applications, explore artificial intelligence and computer vision, and '
 "enjoy learning how complex systems work. I'm particularly interested in combining technical "
 'precision with creative thinking to build meaningful digital experiences.',
 'Currently open to software engineering internships and open-source collaborations.']
SKILLS = [('Programming', 'TypeScript · JavaScript · Python · C++ · Java · SQL'),
 ('Frontend', 'React · Next.js · Tailwind CSS · Zustand · HTML · CSS'),
 ('Backend & data', 'FastAPI · Node.js · WebSockets · PostgreSQL · SQLite · Supabase'),
 ('Game development', 'raylib · Game loops · Collision detection · Multiplayer matchmaking'),
 ('Computer vision', 'OpenCV · YOLO · BoT-SORT · ByteTrack · Optical flow'),
 ('DevOps & tools', 'Docker · Docker Compose · GitHub Actions · Git · Linux · Vercel')]
BUTTONS = [('source', 'DukaanOS source', 290),
 ('demo', 'Watch the demo', 290),
 ('results', 'CYE 2026 leaderboard', 290),
 ('studies', 'Explore all eight case studies', 440),
 ('credentials', 'Certificates', 440)]


# The same dark panels are used in both GitHub color modes.
def panel(name, width, height, label, body):
    t = THEMES["dark"]
    write_svg(name, "dark", f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">
  <title>{escape(label)}</title>
  <rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="14" fill="{t['card']}" stroke="{t['border']}"/>
  {body}
</svg>""")


def line(x, y, text, size=17, color="#D4D4D8", weight=400, mono=False, anchor="start"):
    font = FONT_MONO if mono else FONT_SANS
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(text)}</text>'


def band(title, number, extra):
    return (line(30, 41, number, 14, "#A1A1AA", 500, True)
            + line(76, 43, title, 24, "#FAFAFA", 650)
            + line(870, 41, extra, 13, "#A1A1AA", 500, True, "end"))


def render_panels():
    import textwrap
    about = band("About me", "01", "NUST / 2029")
    y = 83
    for paragraph in INTRO:
        for row in textwrap.wrap(paragraph, width=89, break_on_hyphens=False):
            about += line(30, y, row, 18)
            y += 26
        y += 10
    panel("about", 900, y-6, "About me", about)
    for name, title, number in [("selected", "Selected Work", "02"), ("more", "More Projects", "03")]:
        panel(name, 900, 70, title, band(title, number, "04 PROJECTS"))
    stack = band("Engineering stack", "04", "SKILLS / TOOLS")
    for i, (category, skills) in enumerate(SKILLS):
        y = 66 + i*50
        stack += f'<path d="M30 {y}H870" stroke="#2D2D31"/>'
        stack += line(30, y+31, category, 17, "#FAFAFA", 600)
        stack += line(235, y+31, skills, 16.5)
    panel("stack", 900, y+63, "Engineering stack", stack)
    for key, title, width in BUTTONS:
        arrow = f'<path d="M{width-39} 35l12-12m-12 0h12v12" fill="none" stroke="#D4D4D8" stroke-width="1.7"/>'
        panel(key, width, 58, title, line(22, 35, title, 16, "#E4E4E7", 600)+arrow)
    contact = band("Right now", "05", "GET IN TOUCH ↗")
    contact += line(30, 81, "I’m looking for a software engineering internship and welcome open-source collaborations.", 18)
    contact += line(30, 110, "If you’re working on games, web apps or computer vision, get in touch.", 18)
    panel("contact", 900, 140, "Right now", contact)


def main() -> None:
    render_panels()
    for mode, theme in THEMES.items():
        write_svg("hero", mode, render_hero(theme))
        write_svg("footer", mode, render_footer(theme))
        for key, (label, sub, icon) in LINK_ICONS.items():
            write_svg(key, mode, render_link_card(label, sub, icon, theme))
        for slug, tag, title, l1, l2, stack in PROJECTS:
            write_svg(slug, mode, render_project_card(slug, tag, title, l1, l2, stack, theme))
    print(f"Generated {len(list(OUT_DIR.glob('*.svg')))} SVG files in {OUT_DIR}")


if __name__ == "__main__":
    main()

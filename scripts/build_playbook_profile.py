"""Generate the 5 self-contained animated GitHub profile SVGs, README.md,
preview.html, FONTS_LICENSE.txt, and upload-ready ZIP matching
Arpit_GitHub_Profile_Playbook_v2.pdf.
"""

from __future__ import annotations

import base64
import html
import json
import math
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
FONTS_DIR = ROOT / "fonts"
REFS_DIR = ROOT / "refs"

# Palette from Playbook Art Direction
BG_NAVY = "#0b0a17"
CARD_BG = "#121126"
CARD_INNER = "#171530"
BLUE = "#2bd9ff"
CRIMSON = "#ff4f8b"
TEXT_MAIN = "#f8fafc"
TEXT_MUTED = "#94a3b8"
TEXT_SOFT = "#cbd5e1"

# Official LinkedIn 'in' mark (viewBox 0 0 24 24), documented in FONTS_LICENSE.txt
LINKEDIN_PATH = (
    "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 "
    "1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 "
    "3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 "
    "2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 "
    "13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542"
    "C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729"
    "C24 .774 23.2 0 22.222 0h.003z"
)


VSCODE_PATH = (
    "M23.15 2.587L18.21.21a1.494 1.494 0 0 0-1.705.29l-9.46 8.63-4.12-3.128a.999.999 "
    "0 0 0-1.276.057L.327 7.261A1 1 0 0 0 .326 8.74L3.899 12 .326 15.26a1 1 0 0 0 .001 "
    "1.479L1.65 17.94a.999.999 0 0 0 1.276.057l4.12-3.128 9.46 8.63a1.492 1.492 0 0 0 "
    "1.704.29l4.942-2.377A1.5 1.5 0 0 0 24 20.06V3.939a1.5 1.5 0 0 0-.85-1.352z"
    "m-5.146 14.861L10.826 12l7.178-5.448v10.896z"
)


def b64_file(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode("ascii")


def load_resources() -> dict:
    icons = json.loads((REFS_DIR / "icons.json").read_text(encoding="utf-8"))
    icons["linkedin"] = LINKEDIN_PATH
    icons["vscode"] = VSCODE_PATH
    return {
        "font_display": b64_file(FONTS_DIR / "space-grotesk-700.woff2"),
        "font_mono_400": b64_file(FONTS_DIR / "jetbrains-mono-400.woff2"),
        "font_mono_600": b64_file(FONTS_DIR / "jetbrains-mono-600.woff2"),
        "id_png": b64_file(ASSETS_DIR / "id.png"),
        "pointing_png": b64_file(ASSETS_DIR / "right_pointing.png"),
        "icons": icons,
    }


def common_defs(ns: str, res: dict, w: int, h: int) -> str:
    return f"""  <defs>
    <pattern id="{ns}-dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#ffffff" fill-opacity="0.055" />
    </pattern>
    <linearGradient id="{ns}-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.65" />
      <stop offset="50%" stop-color="{CRIMSON}" stop-opacity="0.45" />
      <stop offset="100%" stop-color="{BLUE}" stop-opacity="0.25" />
    </linearGradient>
    <linearGradient id="{ns}-accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{BLUE}" />
      <stop offset="100%" stop-color="{CRIMSON}" />
    </linearGradient>
    <radialGradient id="{ns}-glow-b" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.22" />
      <stop offset="100%" stop-color="{BLUE}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="{ns}-glow-r" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0" />
    </radialGradient>
  </defs>
  <style>
    @font-face {{
      font-family: 'DisplaySG';
      src: url('data:font/woff2;base64,{res["font_display"]}') format('woff2');
      font-weight: 700;
      font-style: normal;
    }}
    @font-face {{
      font-family: 'MonoJB';
      src: url('data:font/woff2;base64,{res["font_mono_400"]}') format('woff2');
      font-weight: 400;
      font-style: normal;
    }}
    @font-face {{
      font-family: 'MonoJB';
      src: url('data:font/woff2;base64,{res["font_mono_600"]}') format('woff2');
      font-weight: 600;
      font-style: normal;
    }}
    .{ns}-disp {{ font-family: 'DisplaySG', system-ui, -apple-system, sans-serif; font-weight: 700; }}
    .{ns}-mono {{ font-family: 'MonoJB', ui-monospace, Consolas, monospace; }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; transition: none !important; }}
    }}
  </style>
  <rect width="{w}" height="{h}" rx="20" fill="{BG_NAVY}" />
  <rect width="{w}" height="{h}" rx="20" fill="url(#{ns}-dots)" />
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="19" fill="none" stroke="url(#{ns}-border)" stroke-width="1.5" />"""


def build_hero(res: dict) -> str:
    ns = "hero"
    w, h = 1080, 440
    roles = [
        "Full-Stack Developer",
        "Flutter &amp; Mobile Builder",
        "Backend &amp; RTC Engineer",
        "Cloud &amp; UI Crafter",
    ]
    role_blocks = []
    # 4 roles over 12s loop (each 3s), start at 0s
    # keyTimes: 0 -> fade in -> hold -> fade out -> stay 0
    k_starts = [0.0, 0.25, 0.50, 0.75]
    for i, role in enumerate(roles):
        t0 = k_starts[i]
        t1 = t0 + 0.015
        t2 = t0 + 0.235
        t3 = t0 + 0.25
        if i == 0:
            kt = f"0; {t2:.3f}; {t3:.3f}; 0.985; 1"
            vals = "1; 1; 0; 0; 1"
        else:
            kt = f"0; {t0:.3f}; {t1:.3f}; {t2:.3f}; {t3:.3f}; 1"
            vals = "0; 0; 1; 1; 0; 0"
        base_op = "1" if i == 0 else "0"
        role_blocks.append(
            f'  <text x="56" y="256" class="{ns}-disp" font-size="28" fill="{BLUE}" opacity="{base_op}">{role}\n'
            f'    <animate attributeName="opacity" dur="12s" begin="0s" repeatCount="indefinite" keyTimes="{kt}" values="{vals}" />\n'
            f'  </text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{common_defs(ns, res, w, h)}
  <defs>
    <clipPath id="{ns}-name-clip"><rect x="52" y="102" width="640" height="96" /></clipPath>
    <clipPath id="{ns}-greet-clip">
      <rect x="56" y="64" width="320" height="28">
        <animate attributeName="width" from="0" to="320" dur="1.1s" begin="0s" fill="freeze" />
      </rect>
    </clipPath>
    <clipPath id="{ns}-portrait-clip"><rect x="734" y="42" width="296" height="356" rx="18" /></clipPath>
  </defs>
  <style>
    @keyframes {ns}Rise {{ from {{ transform: translateY(84px); opacity: 0; }} to {{ transform: translateY(0); opacity: 1; }} }}
    @keyframes {ns}Blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    .{ns}-rise {{ animation: {ns}Rise 0.85s cubic-bezier(0.22,1,0.36,1) 0.15s 1 both; }}
    .{ns}-blink {{ animation: {ns}Blink 1s step-end infinite; }}
  </style>

  <circle cx="880" cy="210" r="210" fill="url(#{ns}-glow-b)" />
  <circle cx="950" cy="280" r="180" fill="url(#{ns}-glow-r)" />

  <!-- Left accent bar -->
  <rect x="0" y="36" width="4" height="{h-72}" rx="2" fill="url(#{ns}-accent)" />

  <!-- Typed greeting -->
  <g clip-path="url(#{ns}-greet-clip)">
    <text x="56" y="84" class="{ns}-mono" font-size="16" font-weight="600" fill="{CRIMSON}">&gt; whoami --profile hey-vrushi-17</text>
  </g>
  <rect class="{ns}-blink" x="378" y="69" width="9" height="17" fill="{BLUE}" />

  <!-- Rising-mask oversized name reveal -->
  <g clip-path="url(#{ns}-name-clip)">
    <text x="54" y="182" class="{ns}-disp {ns}-rise" font-size="76" letter-spacing="-1.5" fill="{TEXT_MAIN}">VRUSHABH B<tspan fill="{CRIMSON}">.</tspan></text>
  </g>

  <!-- Cycling roles -->
{chr(10).join(role_blocks)}

  <!-- One-line pitch -->
  <text x="56" y="302" class="{ns}-mono" font-size="14.5" fill="{TEXT_SOFT}">Building full-stack web, mobile, and real-time apps with</text>
  <text x="56" y="325" class="{ns}-mono" font-size="14.5" fill="{TEXT_SOFT}">TypeScript, Python, Flutter, and cloud infrastructure.</text>

  <!-- Location / Programming row -->
  <rect x="56" y="354" width="166" height="34" rx="17" fill="{CARD_INNER}" stroke="{BLUE}" stroke-opacity="0.45" />
  <circle cx="75" cy="371" r="4" fill="{BLUE}" />
  <text x="88" y="376" class="{ns}-mono" font-size="13" font-weight="600" fill="{TEXT_MAIN}">Belagavi, IN</text>

  <rect x="234" y="354" width="214" height="34" rx="17" fill="{CARD_INNER}" stroke="{CRIMSON}" stroke-opacity="0.45" />
  <circle cx="253" cy="371" r="4" fill="{CRIMSON}" />
  <text x="266" y="376" class="{ns}-mono" font-size="13" font-weight="600" fill="{TEXT_MAIN}">Programming &amp; Apps</text>

  <rect x="460" y="354" width="164" height="34" rx="17" fill="{CARD_INNER}" stroke="{TEXT_MUTED}" stroke-opacity="0.35" />
  <text x="542" y="376" text-anchor="middle" class="{ns}-mono" font-size="13" fill="{TEXT_SOFT}">@hey-vrushi-17</text>

  <!-- Right portrait card -->
  <rect x="734" y="42" width="296" height="356" rx="18" fill="{CARD_BG}" stroke="url(#{ns}-border)" stroke-width="1.5" />
  <image x="738" y="48" width="288" height="344" clip-path="url(#{ns}-portrait-clip)" preserveAspectRatio="xMidYMin slice" href="data:image/png;base64,{res["id_png"]}" />
  <rect x="756" y="356" width="154" height="28" rx="14" fill="{CRIMSON}" />
  <text x="833" y="375" text-anchor="middle" class="{ns}-mono" font-size="12" font-weight="600" fill="{BG_NAVY}">VRUSHABH // ID</text>
</svg>"""


def build_about_life(res: dict) -> str:
    ns = "about"
    w, h = 1080, 380
    caps = [
        ("01", "FULL-STACK WEB", "Next.js, React, TypeScript &amp; FastAPI", BLUE),
        ("02", "MOBILE &amp; 3D UI", "Flutter, Dart, React Three Fiber &amp; Figma", CRIMSON),
        ("03", "REAL-TIME &amp; DATA", "Node.js, LiveKit RTC, MongoDB, Firebase &amp; Redis", BLUE),
        ("04", "CLOUD &amp; DEVOPS", "Google Cloud, Vercel, Docker &amp; GitHub Actions", CRIMSON),
    ]
    cap_svg = []
    for idx, (num, title, desc, col) in enumerate(caps):
        y = 88 + idx * 66
        cap_svg.append(
            f'  <rect x="44" y="{y}" width="476" height="54" rx="12" fill="{CARD_INNER}" stroke="{col}" stroke-opacity="0.28" />\n'
            f'  <rect x="44" y="{y+10}" width="3.5" height="34" rx="1.75" fill="{col}" />\n'
            f'  <text x="64" y="{y+23}" class="{ns}-mono" font-size="12" font-weight="600" fill="{col}">{num} // {title}</text>\n'
            f'  <text x="64" y="{y+42}" class="{ns}-mono" font-size="13" fill="{TEXT_SOFT}">{desc}</text>'
        )

    slides = [
        ("01 / 03", "PROGRAMMING", "Clean architecture, algorithms &amp; problem solving", "TypeScript  ·  Python  ·  Dart  ·  C++", BLUE),
        ("02 / 03", "3D WEB &amp; MOBILE", "Interactive 3D scenes &amp; cross-platform apps", "React Three Fiber  ·  Flutter  ·  Figma", CRIMSON),
        ("03 / 03", "REAL-TIME &amp; CLOUD", "Low-latency RTC pipelines &amp; automated deploys", "FastAPI  ·  LiveKit RTC  ·  Docker  ·  GCP", BLUE),
    ]
    slide_svg = []
    # 12s loop, 4s per slide
    slide_kt = [
        "0; 0.30; 0.333; 0.97; 1",
        "0; 0.30; 0.333; 0.633; 0.666; 1",
        "0; 0.633; 0.666; 0.97; 1",
    ]
    slide_vals = [
        "1; 1; 0; 0; 1",
        "0; 0; 1; 1; 0; 0",
        "0; 0; 1; 1; 0",
    ]
    for i, (tag, heading, sub, chips, col) in enumerate(slides):
        op = "1" if i == 0 else "0"
        slide_svg.append(
            f'  <g opacity="{op}">\n'
            f'    <animate attributeName="opacity" dur="12s" begin="0s" repeatCount="indefinite" keyTimes="{slide_kt[i]}" values="{slide_vals[i]}" />\n'
            f'    <rect x="596" y="100" width="90" height="24" rx="12" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-opacity="0.5" />\n'
            f'    <text x="641" y="116" text-anchor="middle" class="{ns}-mono" font-size="11.5" font-weight="600" fill="{col}">{tag}</text>\n'
            f'    <text x="596" y="168" class="{ns}-disp" font-size="36" fill="{TEXT_MAIN}">{heading}</text>\n'
            f'    <text x="596" y="204" class="{ns}-mono" font-size="14" fill="{TEXT_SOFT}">{sub}</text>\n'
            f'    <rect x="596" y="232" width="424" height="44" rx="10" fill="{CARD_INNER}" stroke="{col}" stroke-opacity="0.3" />\n'
            f'    <text x="808" y="259" text-anchor="middle" class="{ns}-mono" font-size="13" font-weight="600" fill="{col}">{chips}</text>\n'
            f'  </g>'
        )

    # 3 segment progress bars (each 132px wide)
    prog_bars = []
    bar_xs = [596, 742, 888]
    bar_kt = [
        "0; 0.333; 0.334; 1",
        "0; 0.333; 0.666; 0.667; 1",
        "0; 0.666; 0.999; 1",
    ]
    bar_vals = [
        "0; 132; 0; 0",
        "0; 0; 132; 0; 0",
        "0; 0; 132; 0",
    ]
    for i, bx in enumerate(bar_xs):
        col = BLUE if i % 2 == 0 else CRIMSON
        prog_bars.append(
            f'  <rect x="{bx}" y="314" width="132" height="5" rx="2.5" fill="#1e293b" />\n'
            f'  <rect x="{bx}" y="314" width="132" height="5" rx="2.5" fill="{col}">\n'
            f'    <animate attributeName="width" dur="12s" begin="0s" repeatCount="indefinite" keyTimes="{bar_kt[i]}" values="{bar_vals[i]}" />\n'
            f'  </rect>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{common_defs(ns, res, w, h)}
  <!-- Left Capabilities Card -->
  <rect x="24" y="20" width="516" height="340" rx="16" fill="{CARD_BG}" stroke="url(#{ns}-border)" stroke-width="1" />
  <text x="44" y="56" class="{ns}-disp" font-size="22" fill="{TEXT_MAIN}">CAPABILITIES</text>
  <text x="520" y="55" text-anchor="end" class="{ns}-mono" font-size="12" fill="{BLUE}">STACK // CORE</text>
{chr(10).join(cap_svg)}

  <!-- Right Interests Carousel Card -->
  <rect x="564" y="20" width="492" height="340" rx="16" fill="{CARD_BG}" stroke="url(#{ns}-border)" stroke-width="1" />
  <text x="596" y="56" class="{ns}-disp" font-size="22" fill="{TEXT_MAIN}">FOCUS &amp; INTERESTS</text>
  <text x="1032" y="55" text-anchor="end" class="{ns}-mono" font-size="12" fill="{CRIMSON}">AUTO // 4S</text>
{chr(10).join(slide_svg)}
{chr(10).join(prog_bars)}
</svg>"""


def build_stack(res: dict) -> str:
    ns = "stack"
    w, h = 1080, 520
    icons = res["icons"]

    # Three tilted elliptical orbits around (280, 270)
    cx, cy = 280, 272
    orbits = [
        (215, 72, -24, BLUE, "16s", [
            ("typescript", "TS", 0.0),
            ("python", "Python", 0.33),
            ("react", "React", 0.66),
        ]),
        (195, 68, 22, CRIMSON, "20s", [
            ("flutter", "Flutter", 0.15),
            ("fastapi", "FastAPI", 0.48),
            ("nodedotjs", "Node.js", 0.82),
        ]),
        (170, 60, 68, BLUE, "24s", [
            ("docker", "Docker", 0.08),
            ("googlecloud", "GCP", 0.42),
            ("mongodb", "MongoDB", 0.75),
        ]),
    ]

    orbit_svg = []
    for o_idx, (rx, ry, ang, col, dur, nodes) in enumerate(orbits):
        path_id = f"{ns}-orb-{o_idx}"
        # Elliptical path centered at (0,0) inside rotated group
        d = f"M {-rx},0 A {rx},{ry} 0 1,0 {rx},0 A {rx},{ry} 0 1,0 {-rx},0"
        orbit_svg.append(f'  <g transform="translate({cx},{cy}) rotate({ang})">')
        orbit_svg.append(
            f'    <path id="{path_id}" d="{d}" fill="none" stroke="{col}" stroke-opacity="0.35" stroke-width="1.5" stroke-dasharray="5 5" />'
        )
        for slug, label, phase in nodes:
            ip = icons.get(slug, "")
            # Counter-rotate label group so icon + text stay upright
            begin_off = f"-{phase * float(dur[:-1]):.2f}s"
            # Compute static fallback position on ellipse
            theta = phase * 2 * math.pi
            fx, fy = rx * math.cos(theta), ry * math.sin(theta)
            orbit_svg.append(
                f'    <g transform="translate({fx:.1f},{fy:.1f})">\n'
                f'      <animateMotion dur="{dur}" begin="{begin_off}" repeatCount="indefinite" rotate="0">\n'
                f'        <mpath href="#{path_id}" />\n'
                f'      </animateMotion>\n'
                f'      <g transform="rotate({-ang})">\n'
                f'        <rect x="-36" y="-17" width="72" height="34" rx="17" fill="{CARD_INNER}" stroke="{col}" stroke-opacity="0.75" />\n'
                f'        <g transform="translate(-26,-8) scale(0.67)"><path d="{ip}" fill="{col}" /></g>\n'
                f'        <text x="-4" y="4" class="{ns}-mono" font-size="10.5" font-weight="600" fill="{TEXT_MAIN}">{html.escape(label)}</text>\n'
                f'      </g>\n'
                f'    </g>'
            )
        orbit_svg.append("  </g>")

    groups = [
        ("LANGUAGES", BLUE, [
            ("TypeScript", "typescript"), ("Python", "python"),
            ("Dart", "dart"), ("C++", "cplusplus"),
        ]),
        ("FRONTEND &amp; 3D", CRIMSON, [
            ("Next.js", "nextdotjs"), ("React", "react"),
            ("React Three Fiber", "threedotjs"), ("Flutter", "flutter"),
        ]),
        ("BACKEND &amp; DATA", BLUE, [
            ("FastAPI", "fastapi"), ("Node.js", "nodedotjs"),
            ("LiveKit RTC", "livekit"), ("MongoDB", "mongodb"),
            ("Firebase", "firebase"), ("Redis", "redis"),
        ]),
        ("INFRA &amp; TOOLS", CRIMSON, [
            ("Google Cloud", "googlecloud"), ("Vercel", "vercel"),
            ("Docker", "docker"), ("GitHub Actions", "githubactions"),
            ("VS Code", "vscode"), ("Git", "git"),
            ("Android Studio", "androidstudio"), ("Figma", "figma"),
        ]),
    ]
    chips_svg = []
    cur_y = 86
    for g_title, col, items in groups:
        chips_svg.append(f'  <text x="566" y="{cur_y}" class="{ns}-mono" font-size="11.5" font-weight="600" fill="{col}">{g_title}</text>')
        cur_y += 12
        cx_chip = 566
        for item, slug in items:
            ip = icons.get(slug, "")
            cw = max(78, len(item) * 7.6 + 38)
            if cx_chip + cw > 1044:
                cx_chip = 566
                cur_y += 34
            chips_svg.append(
                f'  <rect x="{cx_chip}" y="{cur_y}" width="{cw:.0f}" height="28" rx="9" fill="{CARD_INNER}" stroke="{col}" stroke-opacity="0.38" />\n'
                f'  <g transform="translate({cx_chip + 10},{cur_y + 7}) scale(0.58)"><path d="{ip}" fill="{col}" /></g>\n'
                f'  <text x="{cx_chip + 29}" y="{cur_y + 18}" class="{ns}-mono" font-size="11.5" font-weight="600" fill="{TEXT_MAIN}">{html.escape(item)}</text>'
            )
            cx_chip += int(round(cw)) + 8
        cur_y += 48

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{common_defs(ns, res, w, h)}
  <text x="36" y="48" class="{ns}-disp" font-size="24" fill="{TEXT_MAIN}">TECH STACK &amp; ENGINEERING ARSENAL</text>
  <text x="1044" y="47" text-anchor="end" class="{ns}-mono" font-size="12" fill="{BLUE}">ORBITAL // VERIFIED</text>

  <!-- Center core -->
  <circle cx="{cx}" cy="{cy}" r="110" fill="url(#{ns}-glow-b)" />
{chr(10).join(orbit_svg)}
  <circle cx="{cx}" cy="{cy}" r="36" fill="{CARD_INNER}" stroke="url(#{ns}-border)" stroke-width="2" />
  <text x="{cx}" y="{cy+5}" text-anchor="middle" class="{ns}-disp" font-size="14" fill="{TEXT_MAIN}">CORE</text>

  <!-- Right grouped chips card -->
  <rect x="546" y="64" width="510" height="432" rx="16" fill="{CARD_BG}" stroke="url(#{ns}-border)" stroke-width="1" />
{chr(10).join(chips_svg)}
</svg>"""


def build_id_dashboard(res: dict) -> str:
    ns = "iddash"
    w, h = 1080, 430

    # Damped drop-in (0->2.4s) + gentle +/-1.7deg pendulum swing (10s cycle)
    # Pivot at top clasp (190, 26)
    barcode_bars = []
    widths = [3, 1.5, 4, 2, 1.5, 3.5, 2, 4, 1.5, 2.5, 3, 1.5, 4, 2, 3, 1.5, 2.5, 4, 2]
    bx = 78.0
    for idx, bw in enumerate(widths):
        col = BLUE if idx % 5 == 0 else TEXT_SOFT
        barcode_bars.append(f'    <rect x="{bx:.1f}" y="348" width="{bw}" height="24" fill="{col}" opacity="0.85" />')
        bx += bw + 3.2

    stats = [
        ("CONTRIBUTIONS (1Y)", "21", "Verified GraphQL · 2026-12-13", BLUE),
        ("COMMITS (1Y)", "14", "Verified GraphQL · 2026-12-13", CRIMSON),
        ("PUBLIC REPOS", "6", "18 Followers · 15 Following", BLUE),
        ("PUBLIC STARS", "5", "Across public repositories", CRIMSON),
    ]
    stat_cards = []
    for idx, (label, val, note, col) in enumerate(stats):
        col_i = idx % 2
        row_i = idx // 2
        sx = 412 + col_i * 322
        sy = 96 + row_i * 116
        stat_cards.append(
            f'  <rect x="{sx}" y="{sy}" width="302" height="100" rx="14" fill="{CARD_INNER}" stroke="{col}" stroke-opacity="0.35" />\n'
            f'  <text x="{sx+20}" y="{sy+28}" class="{ns}-mono" font-size="11.5" font-weight="600" fill="{col}">{label}</text>\n'
            f'  <text x="{sx+20}" y="{sy+72}" class="{ns}-disp" font-size="40" fill="{TEXT_MAIN}">{val}</text>\n'
            f'  <text x="{sx+282}" y="{sy+84}" text-anchor="end" class="{ns}-mono" font-size="11" fill="{TEXT_MUTED}">{note}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{common_defs(ns, res, w, h)}
  <defs>
    <clipPath id="{ns}-card-clip"><rect x="64" y="54" width="252" height="340" rx="18" /></clipPath>
    <clipPath id="{ns}-avatar-clip"><rect x="92" y="106" width="196" height="170" rx="14" /></clipPath>
    <linearGradient id="{ns}-foil" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
      <stop offset="45%" stop-color="{BLUE}" stop-opacity="0.12" />
      <stop offset="55%" stop-color="{CRIMSON}" stop-opacity="0.12" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </linearGradient>
  </defs>

  <!-- Hanging Lanyard ID -->
  <g transform="translate(0,0)">
    <animateTransform attributeName="transform" type="translate" dur="10s" begin="0s" repeatCount="1"
      keyTimes="0; 0.14; 0.24; 1" values="0 -90; 0 4; 0 0; 0 0" />
    <g>
      <animateTransform attributeName="transform" type="rotate" dur="8s" begin="0s" repeatCount="indefinite"
        keyTimes="0; 0.15; 0.30; 0.55; 0.80; 1"
        values="-2.8 190 24; 2.1 190 24; -1.7 190 24; 1.7 190 24; -1.7 190 24; -2.8 190 24" />
      <!-- Lanyard strap & metal clasp -->
      <rect x="176" y="0" width="28" height="32" fill="{CRIMSON}" opacity="0.85" />
      <rect x="171" y="28" width="38" height="18" rx="5" fill="#94a3b8" />
      <rect x="182" y="42" width="16" height="16" rx="4" fill="#cbd5e1" />

      <!-- ID Card -->
      <rect x="64" y="54" width="252" height="340" rx="18" fill="{CARD_BG}" stroke="url(#{ns}-border)" stroke-width="1.5" />
      <rect x="156" y="66" width="68" height="8" rx="4" fill="{BG_NAVY}" stroke="{TEXT_MUTED}" stroke-opacity="0.4" />
      <text x="82" y="92" class="{ns}-mono" font-size="11" font-weight="600" fill="{BLUE}">ACCESS // DEV-17</text>
      <text x="298" y="92" text-anchor="end" class="{ns}-mono" font-size="11" fill="{CRIMSON}">ACTIVE</text>

      <rect x="92" y="106" width="196" height="170" rx="14" fill="{CARD_INNER}" stroke="{BLUE}" stroke-opacity="0.35" />
      <image x="94" y="108" width="192" height="166" clip-path="url(#{ns}-avatar-clip)" preserveAspectRatio="xMidYMin slice" href="data:image/png;base64,{res["id_png"]}" />

      <text x="190" y="302" text-anchor="middle" class="{ns}-disp" font-size="22" fill="{TEXT_MAIN}">VRUSHABH B</text>
      <text x="190" y="324" text-anchor="middle" class="{ns}-mono" font-size="12" fill="{BLUE}">@hey-vrushi-17 · Belagavi</text>
{chr(10).join(barcode_bars)}

      <!-- Subtle foil sweep -->
      <g clip-path="url(#{ns}-card-clip)">
        <rect x="-120" y="54" width="140" height="360" fill="url(#{ns}-foil)">
          <animateTransform attributeName="transform" type="translate" dur="6s" begin="0s" repeatCount="indefinite"
            keyTimes="0; 0.35; 1" values="-40 0; 480 0; 480 0" />
        </rect>
      </g>
    </g>
  </g>

  <!-- Right Verified Metrics Dashboard -->
  <rect x="384" y="24" width="672" height="382" rx="18" fill="{CARD_BG}" stroke="url(#{ns}-border)" stroke-width="1" />
  <text x="412" y="64" class="{ns}-disp" font-size="24" fill="{TEXT_MAIN}">VERIFIED TELEMETRY</text>
  <text x="1032" y="62" text-anchor="end" class="{ns}-mono" font-size="12" fill="{BLUE}">CHECKED // 2026-12-13</text>
{chr(10).join(stat_cards)}

  <rect x="412" y="330" width="624" height="52" rx="12" fill="{CARD_INNER}" stroke="url(#{ns}-border)" stroke-width="1" />
  <text x="432" y="361" class="{ns}-mono" font-size="13" fill="{TEXT_SOFT}">FOCUS: <tspan fill="{TEXT_MAIN}" font-weight="600">Programming · Full-Stack Web, Mobile &amp; Cloud</tspan></text>
  <text x="1016" y="361" text-anchor="end" class="{ns}-mono" font-size="12" fill="{CRIMSON}">BELAGAVI</text>
</svg>"""


def build_connect(res: dict) -> str:
    ns = "conn"
    w, h = 1080, 380
    icons = res["icons"]

    cards = [
        ("GITHUB", "@hey-vrushi-17", "github.com/hey-vrushi-17", "github", BLUE),
        ("LINKEDIN", "Vrushabh B", "linkedin.com/in/vrushabh-b-8b4489395", "linkedin", CRIMSON),
        ("INSTAGRAM", "@mr_vrushi_arasu_17", "instagram.com/mr_vrushi_arasu_17", "instagram", BLUE),
    ]
    card_svg = []
    for i, (title, handle, url_txt, slug, col) in enumerate(cards):
        y = 86 + i * 90
        ip = icons[slug]
        card_svg.append(
            f'  <rect x="448" y="{y}" width="596" height="76" rx="14" fill="{CARD_INNER}" stroke="{col}" stroke-opacity="0.4" />\n'
            f'  <rect x="466" y="{y+18}" width="40" height="40" rx="10" fill="{col}" fill-opacity="0.14" stroke="{col}" stroke-opacity="0.4" />\n'
            f'  <g transform="translate(476,{y+28}) scale(0.83)"><path d="{ip}" fill="{col}" /></g>\n'
            f'  <text x="522" y="{y+33}" class="{ns}-disp" font-size="18" fill="{TEXT_MAIN}">{title}  <tspan class="{ns}-mono" font-size="13" fill="{col}">{handle}</tspan></text>\n'
            f'  <text x="522" y="{y+55}" class="{ns}-mono" font-size="12.5" fill="{TEXT_MUTED}">{url_txt}</text>\n'
            f'  <text x="1012" y="{y+45}" text-anchor="end" class="{ns}-disp" font-size="22" fill="{col}">→\n'
            f'    <animateTransform attributeName="transform" type="translate" dur="2.2s" begin="0s" repeatCount="indefinite" keyTimes="0; 0.5; 1" values="0 0; 6 0; 0 0" />\n'
            f'  </text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{common_defs(ns, res, w, h)}
  <defs>
    <clipPath id="{ns}-pt-clip"><rect x="16" y="16" width="420" height="348" rx="16" /></clipPath>
  </defs>
  <circle cx="210" cy="210" r="190" fill="url(#{ns}-glow-b)" />
  <circle cx="310" cy="230" r="150" fill="url(#{ns}-glow-r)" />

  <!-- Photorealistic pointing character on left -->
  <image x="12" y="22" width="430" height="342" clip-path="url(#{ns}-pt-clip)" preserveAspectRatio="xMidYMax meet" href="data:image/png;base64,{res["pointing_png"]}" />

  <!-- Right header + social cards -->
  <text x="448" y="54" class="{ns}-disp" font-size="26" fill="{TEXT_MAIN}">LET&apos;S CONNECT</text>
  <text x="1044" y="52" text-anchor="end" class="{ns}-mono" font-size="12" fill="{CRIMSON}">BELAGAVI // LINKS BELOW</text>
{chr(10).join(card_svg)}
</svg>"""


def build_readme() -> str:
    return """<p align="center">
  <img src="./assets/hero.svg?v=3" alt="Vrushabh B — Hero Banner" width="100%" />
</p>

<p align="center">
  <img src="./assets/about-life.svg?v=3" alt="Capabilities and Focus" width="100%" />
</p>

<p align="center">
  <img src="./assets/stack.svg?v=4" alt="Tech Stack Orbits" width="100%" />
</p>

<p align="center">
  <img src="./assets/id-dashboard.svg?v=5" alt="Verified ID and Telemetry" width="100%" />
</p>

<p align="center">
  <img src="./assets/connect.svg?v=3" alt="Connect with Vrushabh B" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/hey-vrushi-17">
    <img src="https://streak-stats.demolab.com?user=hey-vrushi-17&background=0b0a17&border=2bd9ff&stroke=1e293b&ring=2bd9ff&fire=ff4f8b&currStreakNum=2bd9ff&sideNums=ff4f8b&currStreakLabel=f8fafc&sideLabels=cbd5e1&dates=94a3b8&hide_border=false&cache=20261224" alt="GitHub Streak" width="100%" />
  </a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/hey-vrushi-17/hey-Vrushi-17/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/hey-vrushi-17/hey-Vrushi-17/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/hey-vrushi-17/hey-Vrushi-17/output/github-contribution-grid-snake.svg" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="https://github.com/hey-vrushi-17"><img src="https://img.shields.io/badge/GitHub-hey--vrushi--17-0b0a17?style=for-the-badge&logo=github&logoColor=2bd9ff" alt="GitHub" /></a>
  <a href="https://www.linkedin.com/in/vrushabh-b-8b4489395"><img src="https://img.shields.io/badge/LinkedIn-Vrushabh%20B-0b0a17?style=for-the-badge&logo=linkedin&logoColor=0A66C2" alt="LinkedIn" /></a>
  <a href="https://www.instagram.com/mr_vrushi_arasu_17?evlk=MWY5c3RjeGdzMHVseQ=="><img src="https://img.shields.io/badge/Instagram-%40mr__vrushi__arasu__17-0b0a17?style=for-the-badge&logo=instagram&logoColor=ff4f8b" alt="Instagram" /></a>
</p>

### Featured Projects

| Project | Description | Stack | Link |
| :--- | :--- | :--- | :--- |
| **community-hall-booking-system** | Web platform for managing community hall availability, booking requests, and maintenance schedules. | TypeScript · Supabase | [Repo](https://github.com/hey-vrushi-17/community-hall-booking-system) |
| **codealpha_StudentGradeTracker** | Application for tracking student academic performance, averages, percentages, and grades. | Java | [Repo](https://github.com/hey-vrushi-17/codealpha_StudentGradeTracker) |
| **CodeAlpha_Stock-Trading** | Console application simulating stock trading, market data, buy/sell operations, and portfolio tracking. | Java | [Repo](https://github.com/hey-vrushi-17/CodeAlpha_Stock-Trading) |
"""


def build_preview_html() -> str:
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Vrushabh B (@hey-vrushi-17) — Profile Preview</title>
  <style>
    body { margin: 0; padding: 32px 16px; background: #07060f; color: #f8fafc; font-family: system-ui, sans-serif; }
    .wrap { max-width: 920px; margin: 0 auto; display: flex; flex-direction: column; gap: 18px; }
    img { width: 100%; height: auto; display: block; border-radius: 20px; }
    .links { display: flex; gap: 12px; justify-content: center; flex-wrap: wrap; padding: 8px 0; }
    a { color: #2bd9ff; text-decoration: none; font-weight: 600; padding: 8px 14px; border: 1px solid rgba(43,217,255,0.35); border-radius: 999px; }
    a:hover { border-color: #ff4f8b; color: #ff4f8b; }
  </style>
</head>
<body>
  <div class="wrap">
    <img src="./assets/hero.svg?v=3" alt="Hero" />
    <img src="./assets/about-life.svg?v=3" alt="About" />
    <img src="./assets/stack.svg?v=4" alt="Stack" />
    <img src="./assets/id-dashboard.svg?v=5" alt="ID Dashboard" />
    <img src="./assets/connect.svg?v=3" alt="Connect" />
    <div class="links">
      <a href="https://github.com/hey-vrushi-17" target="_blank" rel="noreferrer">GitHub</a>
      <a href="https://www.linkedin.com/in/vrushabh-b-8b4489395" target="_blank" rel="noreferrer">LinkedIn</a>
      <a href="https://www.instagram.com/mr_vrushi_arasu_17?evlk=MWY5c3RjeGdzMHVseQ==" target="_blank" rel="noreferrer">Instagram</a>
    </div>
  </div>
</body>
</html>
"""


def main() -> None:
    res = load_resources()
    outputs = {
        ASSETS_DIR / "hero.svg": build_hero(res),
        ASSETS_DIR / "about-life.svg": build_about_life(res),
        ASSETS_DIR / "stack.svg": build_stack(res),
        ASSETS_DIR / "id-dashboard.svg": build_id_dashboard(res),
        ASSETS_DIR / "connect.svg": build_connect(res),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path.relative_to(ROOT)}: {path.stat().st_size / 1024:.1f} KB")

    (ROOT / "README.md").write_text(build_readme(), encoding="utf-8")
    (ROOT / "preview.html").write_text(build_preview_html(), encoding="utf-8")
    (ROOT / "FONTS_LICENSE.txt").write_text(
        "Embedded Fonts (SIL Open Font License 1.1):\n"
        "- Space Grotesk (700) — https://github.com/floriankarsten/space-grotesk\n"
        "- JetBrains Mono (400, 600) — https://github.com/JetBrains/JetBrainsMono\n\n"
        "Icons:\n"
        "- Tech & social brand marks from Simple Icons (CC0 1.0): https://simpleicons.org\n"
        "- LinkedIn 'in' mark from LinkedIn Brand Guidelines.\n",
        encoding="utf-8",
    )

    zip_path = ROOT / "hey-vrushi-17-profile-package.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in [
            "README.md",
            "FONTS_LICENSE.txt",
            "assets/hero.svg",
            "assets/about-life.svg",
            "assets/stack.svg",
            "assets/id-dashboard.svg",
            "assets/connect.svg",
        ]:
            zf.write(ROOT / rel, rel)
    print(f"Wrote {zip_path.name}: {zip_path.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()

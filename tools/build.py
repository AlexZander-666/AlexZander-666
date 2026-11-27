"""Generate the light/dark SVG assets for the GitHub profile README."""
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "light": dict(bg="#FAF9F5", card="#F0EEE6", border="#E3E0D5", ink="#141413", muted="#6B6A64",
                  accent="#D97757", accent_soft="#F3DFD3", faint="#E8E6DC"),
    "dark": dict(bg="#1F1E1D", card="#2A2927", border="#3B3A37", ink="#F5F4EF", muted="#A9A69C",
                 accent="#E08A6B", accent_soft="#4A3229", faint="#34332F"),
}
SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Noto Serif SC', 'Songti SC', SimSun, serif"
SANS = "-apple-system, 'Segoe UI', 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', sans-serif"


def spark(cx, cy, r, color, rays=10, width=None):
    """A generic rounded starburst built from strokes."""
    w = width or r * 0.24
    parts = []
    for i in range(rays):
        a = 2 * math.pi * i / rays - math.pi / 2
        inner = r * 0.18
        outer = r * (1.0 if i % 2 == 0 else 0.78)
        x1, y1 = cx + inner * math.cos(a), cy + inner * math.sin(a)
        x2, y2 = cx + outer * math.cos(a), cy + outer * math.sin(a)
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    return (f'<g stroke="{color}" stroke-width="{w:.1f}" stroke-linecap="round">' + "".join(parts) + "</g>")


def svg(w, h, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{body}</svg>\n')


def header(t):
    W, H = 1200, 360
    b = [f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>',
         f'<rect width="{W}" height="{H}" rx="28" fill="{t["bg"]}"/>', '<g clip-path="url(#c)">']
    # soft concentric arcs on the right
    for r in range(90, 420, 46):
        b.append(f'<circle cx="1030" cy="180" r="{r}" fill="none" stroke="{t["faint"]}" stroke-width="1.4"/>')
    b.append('</g>')
    b.append(f'<circle cx="1030" cy="180" r="88" fill="{t["accent_soft"]}"/>')
    b.append(spark(1030, 180, 58, t["accent"], rays=12, width=11))
    b.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="28" fill="none" stroke="{t["border"]}" stroke-width="1.5"/>')
    b.append(spark(92, 92, 18, t["accent"], rays=10, width=4.6))
    b.append(f'<text x="122" y="99" font-family="{SANS}" font-size="17" letter-spacing="3" fill="{t["muted"]}">ZANDER · 左博文</text>')
    b.append(f'<text x="72" y="190" font-family="{SERIF}" font-size="76" fill="{t["ink"]}">Bowen Zuo</text>')
    b.append(f'<text x="74" y="240" font-family="{SERIF}" font-size="25" font-style="italic" fill="{t["muted"]}">'
             'Algebraic combinatorics, verified in Lean 4 — and agents that help.</text>')
    chips = ["Real-rootedness", "Interlacing", "Lean 4", "AI agents", "Codex skills"]
    x = 74
    for c in chips:
        cw = 26 + len(c) * 8.4
        b.append(f'<rect x="{x}" y="278" width="{cw:.0f}" height="34" rx="17" fill="{t["card"]}" stroke="{t["border"]}"/>')
        b.append(f'<text x="{x + cw / 2:.0f}" y="300" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{t["ink"]}">{c}</text>')
        x += cw + 10
    b.append(f'<text x="{W - 72}" y="{H - 34}" text-anchor="end" font-family="{SANS}" font-size="14" fill="{t["muted"]}">'
             'East China University of Science and Technology · Shanghai</text>')
    return svg(W, H, "".join(b), t)


def icon(kind, cx, cy, t):
    c = t["accent"]
    g = [f'<circle cx="{cx}" cy="{cy}" r="30" fill="{t["accent_soft"]}"/>']
    glyph = {"math": "∑", "ml": "∇", "apps": "λ", "tools": "π"}.get(kind)
    if glyph:
        g.append(f'<text x="{cx}" y="{cy + 11}" text-anchor="middle" font-family="{SERIF}" font-size="32" fill="{c}">{glyph}</text>')
    elif kind == "skills":
        g.append(spark(cx, cy, 15, c, rays=10, width=4))
    elif kind == "forks":
        g.append(f'<g fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round">'
                 f'<circle cx="{cx - 8}" cy="{cy - 11}" r="4"/><circle cx="{cx + 8}" cy="{cy - 11}" r="4"/>'
                 f'<circle cx="{cx}" cy="{cy + 13}" r="4"/>'
                 f'<path d="M{cx - 8} {cy - 7} v4 q0 6 8 8 v5 M{cx + 8} {cy - 7} v4 q0 6 -8 8"/></g>')
    return "".join(g)


CARDS = [
    ("math", "Mathematics", "组合数学 · Lean 4 形式化", "16", "Real zeros, interlacing, Ehrhart theory, Hurwitz numbers"),
    ("skills", "Agent Skills", "Codex 技能与工作流", "26", "Academic writing, developer workflow, device repair"),
    ("ml", "Machine Learning", "深度学习研究代码", "7", "Fall detection, WiFi pose, GNN for power flow"),
    ("apps", "AI Applications", "大模型应用与智能体", "10", "Research agents, RAG tutoring, compliance audit"),
    ("tools", "Tools &amp; Coursework", "小工具与课程作业", "7", "Windows utilities, web apps, lab reports"),
    ("forks", "Forks", "关注与改造的上游项目", "9", "PyTorch, TensorRT-LLM, OpenClaw and more"),
]


def card(kind, title, zh, count, line, t):
    W, H = 580, 176
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
         icon(kind, 64, 62, t),
         f'<text x="112" y="58" font-family="{SERIF}" font-size="28" fill="{t["ink"]}">{title}</text>',
         f'<text x="113" y="86" font-family="{SANS}" font-size="15" fill="{t["muted"]}">{zh}</text>',
         f'<text x="{W - 40}" y="80" text-anchor="end" font-family="{SERIF}" font-size="46" fill="{t["accent"]}">{count}</text>',
         f'<line x1="34" y1="118" x2="{W - 34}" y2="118" stroke="{t["border"]}" stroke-width="1.2"/>',
         f'<text x="36" y="150" font-family="{SANS}" font-size="16" fill="{t["muted"]}">{line}</text>',
         f'<text x="{W - 38}" y="150" text-anchor="end" font-family="{SANS}" font-size="18" fill="{t["accent"]}">→</text>']
    return svg(W, H, "".join(b), t)


def divider(label, t):
    W, H = 1200, 64
    b = [spark(30, 32, 12, t["accent"], rays=10, width=3.4),
         f'<text x="56" y="40" font-family="{SERIF}" font-size="26" fill="{t["ink"]}">{label}</text>',
         f'<line x1="{70 + len(label) * 13}" y1="32" x2="{W - 4}" y2="32" stroke="{t["border"]}" stroke-width="1.4"/>']
    return svg(W, H, "".join(b), t)


DIVIDERS = {"research": "Research", "build": "Building with agents"}


def footer(t):
    W, H = 1200, 90
    b = [f'<line x1="4" y1="20" x2="{W - 4}" y2="20" stroke="{t["border"]}" stroke-width="1.4"/>',
         spark(W / 2, 56, 13, t["accent"], rays=10, width=3.6),
         f'<text x="{W / 2 - 30}" y="62" text-anchor="end" font-family="{SERIF}" font-size="17" font-style="italic" fill="{t["muted"]}">Prove it carefully.</text>',
         f'<text x="{W / 2 + 30}" y="62" font-family="{SERIF}" font-size="17" font-style="italic" fill="{t["muted"]}">Ship it thoughtfully.</text>']
    return svg(W, H, "".join(b), t)


for name, t in THEMES.items():
    def put(fn, s):
        open(os.path.join(OUT, f"{fn}-{name}.svg"), "w", encoding="utf8", newline="\n").write(s)
    put("header", header(t))
    put("footer", footer(t))
    for kind, *rest in CARDS:
        put(f"card-{kind}", card(kind, *rest, t))
    for k, label in DIVIDERS.items():
        put(f"divider-{k}", divider(label, t))
print("ok")

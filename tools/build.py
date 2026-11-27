"""Generate pixel-art SVG assets (light and dark) for the GitHub profile README.

Everything is drawn from square pixels: a 5x7 bitmap font, 8x8 icons and an
original 18x16 mascot. Run:  python tools/build.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")

THEMES = {
    "light": dict(bg="#F5F0E6", dot="#E6DECF", card="#FBF8F1", line="#141413", shadow="#DCD3C2",
                  ink="#141413", muted="#7A7466", accent="#D97757", shade="#A9583B", blush="#F2A48A",
                  eye="#141413", hi="#FFFFFF", rule="#CFC6B4"),
    "dark": dict(bg="#1C1B18", dot="#2B2924", card="#25231F", line="#EDE6D8", shadow="#0E0D0B",
                 ink="#F3EEE3", muted="#A39C8C", accent="#E58A68", shade="#B5603F", blush="#F2A48A",
                 eye="#141413", hi="#FFFFFF", rule="#4A463E"),
}

# ---------------------------------------------------------------- 5x7 font
_F = """
A .###. #...# #...# ##### #...# #...# #...#
B ####. #...# #...# ####. #...# #...# ####.
C .###. #...# #.... #.... #.... #...# .###.
D ####. #...# #...# #...# #...# #...# ####.
E ##### #.... #.... ####. #.... #.... #####
F ##### #.... #.... ####. #.... #.... #....
G .###. #...# #.... #.### #...# #...# .####
H #...# #...# #...# ##### #...# #...# #...#
I .###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.
J ..### ...#. ...#. ...#. ...#. #..#. .##..
K #...# #..#. #.#.. ##... #.#.. #..#. #...#
L #.... #.... #.... #.... #.... #.... #####
M #...# ##.## #.#.# #.#.# #...# #...# #...#
N #...# #...# ##..# #.#.# #..## #...# #...#
O .###. #...# #...# #...# #...# #...# .###.
P ####. #...# #...# ####. #.... #.... #....
Q .###. #...# #...# #...# #.#.# #..#. .##.#
R ####. #...# #...# ####. #.#.. #..#. #...#
S .#### #.... #.... .###. ....# ....# ####.
T ##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..
U #...# #...# #...# #...# #...# #...# .###.
V #...# #...# #...# #...# #...# .#.#. ..#..
W #...# #...# #...# #.#.# #.#.# #.#.# .#.#.
X #...# #...# .#.#. ..#.. .#.#. #...# #...#
Y #...# #...# .#.#. ..#.. ..#.. ..#.. ..#..
Z ##### ....# ...#. ..#.. .#... #.... #####
0 .###. #...# #..## #.#.# ##..# #...# .###.
1 ..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.
2 .###. #...# ....# ...#. ..#.. .#... #####
3 ####. ....# ....# .###. ....# ....# ####.
4 ...#. ..##. .#.#. #..#. ##### ...#. ...#.
5 ##### #.... ####. ....# ....# #...# .###.
6 .###. #.... #.... ####. #...# #...# .###.
7 ##### ....# ...#. ..#.. .#... .#... .#...
8 .###. #...# #...# .###. #...# #...# .###.
9 .###. #...# #...# .#### ....# ....# .###.
~ ..... ..... ..... ..#.. ..... ..... .....
- ..... ..... ..... .###. ..... ..... .....
> #.... .#... ..#.. ...#. ..#.. .#... #....
& .##.. #..#. #.#.. .#... #.#.# #..#. .##.#
. ..... ..... ..... ..... ..... .##.. .##..
, ..... ..... ..... ..... .##.. ..#.. .#...
/ ....# ....# ...#. ..#.. .#... #.... #....
: ..... .##.. .##.. ..... .##.. .##.. .....
_ ..... ..... ..... ..... ..... ..... #####
+ ..... ..#.. ..#.. ##### ..#.. ..#.. .....
! ..#.. ..#.. ..#.. ..#.. ..#.. ..... ..#..
' ..#.. ..#.. ..... ..... ..... ..... .....
* ..... #.#.# .###. ##### .###. #.#.# .....
@ .###. #...# #.### #.#.# #.### #.... .####
"""
FONT = {" ": ["....."] * 7}
for row in _F.strip().splitlines():
    ch, *rows = row.split()
    FONT[ch] = rows
FONT["·"] = FONT["~"]


def text_w(s, u):
    return (len(s) * 6 - 1) * u


def text(s, x, y, u, color):
    """Pixel text; horizontal runs are merged into one rect each."""
    rects = []
    for i, ch in enumerate(s.upper()):
        g = FONT[ch]
        ox = x + i * 6 * u
        for r, line in enumerate(g):
            c = 0
            while c < 5:
                if line[c] == "#":
                    s0 = c
                    while c < 5 and line[c] == "#":
                        c += 1
                    rects.append(f'<rect x="{ox + s0 * u}" y="{y + r * u}" width="{(c - s0) * u}" height="{u}"/>')
                else:
                    c += 1
    return f'<g fill="{color}">' + "".join(rects) + "</g>"


def bitmap(rows, x, y, u, colors):
    out = []
    for r, line in enumerate(rows):
        for c, k in enumerate(line):
            if k in colors:
                out.append(f'<rect x="{x + c * u}" y="{y + r * u}" width="{u}" height="{u}" fill="{colors[k]}"/>')
    return "".join(out)


# ---------------------------------------------------------------- mascot (original)
MASCOT = [
    "........a.........",
    ".......aaa........",
    "........a.........",
    "........s.........",
    "...llllllllllll...",
    "..looooooooooool..",
    "..looooooooooool..",
    "..loohkooooohkol..",
    "..lookkoooookkol..",
    ".olooooooooooooolo",
    ".olpooookkooooplo.",
    "..looooooooooool..",
    "..looooooooooool..",
    "...llllllllllll...",
    "....ll......ll....",
    "....ll......ll....",
]
LID = [(5, 7), (6, 7), (5, 8), (6, 8), (12, 7), (13, 7), (12, 8), (13, 8)]


def mascot(x, y, u, t, bounce=True):
    cols = {"a": t["accent"], "s": t["shade"], "l": t["shade"], "o": t["accent"], "k": t["eye"],
            "h": t["hi"], "p": t["blush"]}
    body = bitmap(MASCOT, 0, 0, u, cols)
    lids = (f'<g fill="{t["accent"]}" opacity="0">' +
            "".join(f'<rect x="{c * u}" y="{r * u}" width="{u}" height="{u}"/>' for c, r in LID) +
            '<animate attributeName="opacity" values="0;1;0;1;0" keyTimes="0;0.88;0.9;0.94;0.96" '
            'dur="5s" calcMode="discrete" repeatCount="indefinite"/></g>')
    spark = (f'<g fill="{t["blush"]}" opacity="0"><rect x="{8 * u}" y="0" width="{u}" height="{3 * u}"/>'
             f'<rect x="{7 * u}" y="{u}" width="{3 * u}" height="{u}"/>'
             '<animate attributeName="opacity" values="0;1" dur="1.6s" calcMode="discrete" repeatCount="indefinite"/></g>')
    anim = ""
    if bounce:
        anim = (f'<animateTransform attributeName="transform" type="translate" '
                f'values="0 0;0 {-u};0 0;0 0" dur="1.2s" calcMode="discrete" repeatCount="indefinite"/>')
    return f'<g transform="translate({x} {y})"><g>{body}{lids}{spark}{anim}</g></g>'


# ---------------------------------------------------------------- icons 8x8
ICONS = {
    "math": ["#######.", ".#....#.", "..#.....", "...#....", "..#.....", ".#....#.", "#######.", "........"],
    "skills": ["...#....", ".#.#.#..", "..###...", "#######.", "..###...", ".#.#.#..", "...#....", "........"],
    "ml": [".#.#.#..", "#######.", "#.....#.", "#.###.#.", "#.....#.", "#######.", ".#.#.#..", "........"],
    "apps": ["#######.", "#.....#.", "#.#.#.#.", "#.....#.", "#######.", ".#......", "#.......", "........"],
    "tools": ["....##..", "...#..#.", "...#.#..", "..#.#...", ".#.#....", "#.#.....", "##......", "........"],
    "forks": ["#.....#.", "#.....#.", "#....#..", "#...#...", "#..#....", "#.#.....", "##......", "#......."],
}


def frame(x, y, w, h, u, t, fill):
    """Pixel window: stepped corners, 1u outline and a hard drop shadow."""
    L = t["line"]
    return "".join([
        f'<rect x="{x + 2 * u}" y="{y + 2 * u}" width="{w}" height="{h}" fill="{t["shadow"]}"/>',
        f'<rect x="{x + u}" y="{y}" width="{w - 2 * u}" height="{h}" fill="{fill}"/>',
        f'<rect x="{x}" y="{y + u}" width="{w}" height="{h - 2 * u}" fill="{fill}"/>',
        f'<rect x="{x + u}" y="{y}" width="{w - 2 * u}" height="{u}" fill="{L}"/>',
        f'<rect x="{x + u}" y="{y + h - u}" width="{w - 2 * u}" height="{u}" fill="{L}"/>',
        f'<rect x="{x}" y="{y + u}" width="{u}" height="{h - 2 * u}" fill="{L}"/>',
        f'<rect x="{x + w - u}" y="{y + u}" width="{u}" height="{h - 2 * u}" fill="{L}"/>'])


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'shape-rendering="crispEdges">{body}</svg>\n')


def dots(x0, y0, w, h, step, t, seed=7):
    out, k = [], seed
    for yy in range(y0, y0 + h, step):
        for xx in range(x0, x0 + w, step):
            k = (k * 1103515245 + 12345) & 0x7FFFFFFF
            if k % 7 == 0:
                out.append(f'<rect x="{xx}" y="{yy}" width="4" height="4"/>')
    return f'<g fill="{t["dot"]}">' + "".join(out) + "</g>"


# ---------------------------------------------------------------- pieces
def header(t):
    W, H, u = 1200, 400, 4
    b = [frame(0, 0, W - 2 * u, H - 2 * u, u, t, t["bg"]), dots(24, 72, W - 60, H - 100, 40, t)]
    b.append(f'<rect x="{u}" y="{u}" width="{W - 4 * u}" height="{10 * u}" fill="{t["accent"]}"/>')
    b.append(f'<rect x="{u}" y="{11 * u}" width="{W - 4 * u}" height="{u}" fill="{t["line"]}"/>')
    b.append(text("ALEXZANDER@ECUST: ~/PROFILE", 24, 13, 3, t["bg"]))
    for i in range(3):
        b.append(f'<rect x="{W - 92 + i * 20}" y="16" width="12" height="12" fill="{t["bg"]}"/>')
    b.append(text("ALEXZANDER", 64, 100, 10, t["ink"]))
    b.append(text("ALGEBRAIC COMBINATORICS · LEAN 4", 66, 196, 4, t["muted"]))
    b.append(text("AI AGENTS · CODEX SKILLS", 66, 240, 4, t["muted"]))
    hello = "> HELLO, I'M ALEXZANDER"
    b.append(text(hello, 66, 316, 4, t["accent"]))
    cx = 66 + text_w(hello, 4) + 12
    b.append(f'<rect x="{cx}" y="316" width="20" height="28" fill="{t["accent"]}">'
             '<animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    b.append(mascot(880, 168, 12, t))
    bx, by = 920, 76
    b.append(frame(bx, by, 200, 52, 4, t, t["card"]))
    b.append(f'<rect x="{bx + 36}" y="{by + 48}" width="12" height="12" fill="{t["line"]}"/>')
    b.append(f'<rect x="{bx + 32}" y="{by + 60}" width="8" height="8" fill="{t["line"]}"/>')
    b.append(text("HI THERE!", bx + 22, by + 16, 3, t["ink"]))
    return svg(W, H, "".join(b))


CARDS = [
    ("math", "MATHEMATICS", "16", "REAL ZEROS · LEAN 4"),
    ("skills", "AGENT SKILLS", "26", "WRITE · DEV · REPAIR"),
    ("ml", "MACHINE LEARNING", "7", "FALL · POSE · GNN"),
    ("apps", "AI APPS", "10", "AGENTS · RAG · AUDIT"),
    ("tools", "TOOLS & COURSES", "7", "UTILS · WEB · LABS"),
    ("forks", "FORKS", "9", "PYTORCH · OPENCLAW"),
]


def card(kind, title, count, line, t):
    W, H, u = 580, 180, 4
    b = [frame(0, 0, W - 2 * u, H - 2 * u, u, t, t["card"])]
    b.append(f'<rect x="28" y="28" width="56" height="56" fill="{t["accent"]}"/>')
    b.append(bitmap(ICONS[kind], 36, 36, 5, {"#": t["card"]}))
    b.append(text(title, 104, 32, 4, t["ink"]))
    b.append(text(f"{count} REPOS", 104, 68, 3, t["muted"]))
    b.append(text(count, W - 40 - text_w(count, 8), 28, 8, t["accent"]))
    for xx in range(28, W - 40, 12):
        b.append(f'<rect x="{xx}" y="108" width="6" height="4" fill="{t["rule"]}"/>')
    b.append(text("> " + line, 28, 130, 3, t["muted"]))
    b.append(text("GO >", W - 40 - text_w("GO >", 3), 130, 3, t["accent"]))
    return svg(W, H, "".join(b))


def divider(label, t):
    W, H = 1200, 64
    b = [f'<rect x="0" y="14" width="36" height="36" fill="{t["accent"]}"/>',
         bitmap(ICONS["skills"], 6, 20, 3, {"#": t["bg"]}),
         text(label, 52, 18, 4, t["ink"])]
    for xx in range(52 + text_w(label, 4) + 24, W, 16):
        b.append(f'<rect x="{xx}" y="30" width="8" height="4" fill="{t["rule"]}"/>')
    return svg(W, H, "".join(b))


def footer(t):
    W, H = 1200, 150
    b = [f'<rect x="0" y="138" width="{W}" height="4" fill="{t["rule"]}"/>']
    steps = ";".join(f"{x} 42" for x in range(-120, W + 1, 24))
    b.append(f'<g>{mascot(0, 0, 6, t)}<animateTransform attributeName="transform" type="translate" '
             f'values="{steps}" dur="14s" calcMode="discrete" repeatCount="indefinite"/></g>')
    msg = "PROVE IT CAREFULLY · SHIP IT THOUGHTFULLY"
    b.append(text(msg, (W - text_w(msg, 3)) // 2, 6, 3, t["muted"]))
    return svg(W, H, "".join(b))


DIVIDERS = {"research": "RESEARCH", "build": "BUILDING WITH AGENTS"}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith(".svg"):
            os.remove(os.path.join(OUT, f))
    for name, t in THEMES.items():
        def put(fn, s):
            open(os.path.join(OUT, f"px-{fn}-{name}.svg"), "w", encoding="utf8", newline="\n").write(s)
        put("hero", header(t))
        put("footer", footer(t))
        for kind, *rest in CARDS:
            put(f"card-{kind}", card(kind, *rest, t))
        for k, label in DIVIDERS.items():
            put(f"divider-{k}", divider(label, t))
    print("ok")

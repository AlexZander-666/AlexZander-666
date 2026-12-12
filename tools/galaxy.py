"""Project the same 3D repository positions into GitHub's script-free SVG."""
from math import exp, log2, sqrt
from random import Random

WIDTH, HEIGHT = 1440, 810


def project(row):
    scale = 1 / (1 - .14 * row["z"])
    return (WIDTH * (.5 + .5 * row["x"] * scale),
            HEIGHT * (.5 + (row["y"] - .5) * scale))


def layout(rows):
    """Older IDs take precedence so new projects don't move existing stars."""
    positions = {}
    used = [(720, 215)]
    for row in sorted(rows, key=lambda item: item["id"]):
        rng = Random(row["id"])
        best = -1
        for _ in range(60):
            x = rng.uniform(-.89, .89)
            z = rng.uniform(-1, 1) * sqrt(.89**2 - x*x)
            y = rng.uniform(.235 + .08*x*x, .685)
            candidate = dict(row, x=round(x, 6), y=round(y, 6), z=round(z, 6))
            px, py = project(candidate)
            distance = min((px-a)**2 + (py-b)**2 for a, b in used)
            if distance > best:
                best, position, point = distance, candidate, (px, py)
            if best >= 64**2:
                break
        positions[row["id"]] = position
        used.append(point)
    return [positions[row["id"]] for row in rows]


def dust():
    # Batch subpixel stars into short SVG paths, grouped by colour and brightness.
    rng = Random(666)
    colors = ["#77b2ff", "#b3dbff", "#eff7ff", "#ffdab9"]
    paths = {}
    for _ in range(14200):
        x = rng.uniform(-1, 1)
        depth = rng.expovariate(5.8)
        y = .302 + .245*x**2 + .07*x**4 + depth + rng.gauss(0, .019 + depth*.12)
        if rng.random() < .05:
            y = rng.uniform(.15, .87)
        if not .14 < y < .9:
            continue
        light = exp(-2.2*x*x - 6*depth)
        gain = (1-.84*x**4) * min(1, (.91-y)/.33)
        color = 3 if rng.random() < .14 else round(min(2, 2*light + rng.random()))
        size = min(3, int(rng.expovariate(1.13)))
        opacity = min(5, round(5 * gain * rng.uniform(.18, 1.15)))
        if opacity:
            path = f"M{round((1+x)*720)} {round(y*810)}h.1"
            paths.setdefault((color, size, opacity), []).append(path)
    for (color, size, opacity), points in paths.items():
        yield (f'<path stroke="{colors[color]}" stroke-width="{(1,1.55,2.2,3.5)[size]}" '
               f'opacity="{opacity/5}" d="{"".join(points)}"/>')


def svg(rows):
    """No bitmaps, scripts, external fonts, filters or linked resources."""
    defs = []
    for name, color in (("blue", "#76b6ff"), ("gold", "#ffc28d"), ("ice", "#e4efff")):
        defs.append(f"""<radialGradient id="{name}">
<stop stop-color="white" offset="0"/><stop stop-color="{color}" stop-opacity=".85" offset=".1"/>
<stop stop-color="{color}" stop-opacity=".2" offset=".32"/><stop stop-color="{color}" stop-opacity="0" offset="1"/>
</radialGradient>""")
    stars = []
    for rank, row in enumerate(rows):
        x, y = project(row)
        size = 2.4 + (row["id"] % 19)/11 + min(3.8, .7*log2(row["stars"] + 1))
        color = ("blue", "ice", "blue", "gold")[row["id"] % 4]
        delay = -(row["id"] % 58)/10
        pulse = '<circle class="pulse" r="9" stroke="white" fill="none"/>' if rank < 3 else ""
        stars.append(f'<g transform="translate({x:.1f} {y:.1f})"><g class="star" style="animation-delay:{delay}s">'
                     f'<circle fill="url(#{color})" r="{size*7:.1f}"/><circle fill="white" r="{size:.1f}"/>'
                     f'{pulse}</g></g>')
    points = "\n".join(dust())
    lights = "\n".join(stars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="810" viewBox="0 0 1440 810" role="img">
<title>AlexZander · Mathematics &amp; AI · {len(rows)} 个公开项目</title>
<defs>
{''.join(defs)}
<linearGradient id="night" x2="0" y2="1">
<stop stop-color="#010409"/><stop offset=".57" stop-color="#081527"/><stop offset="1" stop-color="black"/>
</linearGradient>
<path id="ray" d="M-120 0L-12 -2 0 -6 12 -2 120 0 12 2 0 6 -12 2Z"/>
</defs>
<style>
text{{font-family:Arial,Helvetica,sans-serif;font-weight:700;fill:#fff;text-anchor:middle}}
@media (prefers-reduced-motion:no-preference){{
 .star{{animation:flicker 3.2s ease-in-out infinite alternate}}
 .pulse{{animation:wave 3.2s ease-out infinite}}
 .drift{{transform-origin:720px 215px;animation:drift 15s ease-in-out infinite alternate}}
 @keyframes drift{{to{{transform:scale(1.045,1.085)}}}}
 @keyframes flicker{{from{{opacity:.55}}to{{opacity:1;transform:scale(1.15)}}}}
 @keyframes wave{{from{{transform:scale(.6);opacity:.9}}to{{transform:scale(2.7);opacity:0}}}}
}}
</style>
<rect width="1440" height="810" fill="url(#night)"/>
<ellipse cx="720" cy="289" rx="560" ry="159" fill="url(#blue)" opacity=".33"/>
<ellipse cx="720" cy="285" rx="355" ry="84" fill="url(#ice)" opacity=".39"/>
<g class="drift" stroke-linecap="round" fill="none">
{points}
</g>
{lights}
<g transform="translate(720 215)">
<circle r="136" fill="url(#blue)"/><circle r="73" fill="url(#ice)"/>
<g fill="white" class="star">
<use href="#ray"/><use href="#ray" transform="rotate(90)"/>
<use href="#ray" opacity=".5" transform="rotate(45) scale(.43)"/>
<use href="#ray" opacity=".5" transform="rotate(-45) scale(.43)"/>
<circle r="8"/>
</g></g>
<text x="720" y="96" font-size="57" letter-spacing="-2.6">Mathematics &amp; AI</text>
<text x="720" y="748" font-size="166" letter-spacing="-10">AlexZander</text>
</svg>
"""

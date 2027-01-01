#!/usr/bin/env python3
"""Draws banner.svg and chips.svg for the README. Usage: docs/pictures.py

Change ROWS after a change in what the video chip decodes, and the text for `chips.svg` in the README with it. The look is that of
Angiogram's pictures, and most of this comes from its docs/pictures.py, by the same author."""
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
BLACK, RED, LIGHT, GREY = "#0a0a0a", "#dc1f3a", "#ededed", "#a2a2a2"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"
# Each letter fills a place 100 high: how wide it is, its filled shape, and the lines in it, 18 wide.
LETTERS = {
    "A": (48, "M0 100L14 0H34L48 100H30L28 82H20L18 100ZM21.500 66H26.500L24 32Z", ""),
    "B": (47, "", "M9 9H23Q36 9 36 21V37Q36 49 23 49H9M23 49Q38 49 38 62V78Q38 91 23 91H9M9 0V100"),
    "D": (47, "", "M9 9H22Q38 9 38 24V76Q38 91 22 91H9M9 0V100"),
    "L": (40, "M0 0H18V82H40V100H0Z", ""),
    "M": (64, "M0 0H23L32 56L41 0H64V100H47V36L37 100H27L17 36V100H0Z", ""),
    "O": (46, "", "M23 9Q37 9 37 22V78Q37 91 23 91Q9 91 9 78V22Q9 9 23 9Z"),
    "P": (46, "", "M9 9H23Q37 9 37 22V42Q37 56 23 56H9M9 0V100"),
}
# How dark a dot has to be to stay away, going round every 4 dots.
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

def text(x, y, s, size=20, fill=LIGHT, weight=400, anchor="start", space=0.6):
    """Its width is set, so that all else fits with any font."""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" textLength="{len(s) * size * space:.1f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{s}</text>'

def stamp(x, y, s, size=20):
    w = len(s) * size * 0.6
    return f'<rect x="{x}" y="{y - size * 1.02:.1f}" width="{w + 14:.1f}" height="{size * 1.4:.1f}" rx="2" fill="{RED}" filter="url(#rough)"/>' + text(x + 7, y, s, size, BLACK, 700)

def word(x, y, s, high):
    out, k = [], high / 100
    for c in s:
        w, solid, lines = LETTERS[c]
        out.append(f'<g transform="translate({x:.1f} {y}) scale({k})">' + (f'<path d="{solid}" fill-rule="evenodd"/>' if solid else "") + (f'<path d="{lines}" fill="none" stroke="{RED}" stroke-width="18"/>' if lines else "") + "</g>")
        x += (w + 5) * k
    return f'<g fill="{RED}" filter="url(#rough)">' + "".join(out) + "</g>", x

def height(i, n):
    """How high bar `i` of `n` is, of 1: a few hills, as music has them."""
    at = i / (n - 1)
    hills = [(0.10, 0.07, 0.62), (0.27, 0.08, 0.95), (0.46, 0.06, 0.70), (0.63, 0.09, 0.84), (0.86, 0.08, 0.50)]
    return min(1, max(h * math.exp(-((at - m) / w) ** 2) for m, w, h in hills) * (0.86 + 0.14 * math.sin(i * 2.7)) + 0.10)

def spectrum(left, wide, high, cell=2.5, bars=32):
    """The bars of the player's window, of dots that are there or not: thinner towards the left and the foot, with a drop under some."""
    nx, foot, out, at = int(wide / cell), int(high * 0.80 / cell), [], (0, 0)
    step = nx // bars
    drops = {5: 9, 9: 17, 15: 7, 20: 21, 23: 11, 28: 14}
    for j in range(int(high / cell)):
        for i in range(nx):
            b, inside = i // step, i % step
            if b >= bars or inside >= step - 2: continue
            top = foot - int(height(b, bars) * high * 0.66 / cell)
            if top <= j < foot: solid = 1.08 - 0.75 * ((j - top) / (foot - top)) ** 1.3
            elif b in drops and foot + 2 <= j < foot + 2 + drops[b] and abs(inside - (step - 3) / 2) <= (1.6 if j > foot + drops[b] - 3 else 0.6): solid = 1
            else: continue
            if solid * min(1, 0.12 + i / nx * 2.6) > (BAYER[j % 4][i % 4] + 0.5) / 16: out.append((i, j))
    d, k = [], 0
    while k < len(out):
        i, j = out[k]; n = 1
        while k + n < len(out) and out[k + n] == (i + n, j): n += 1
        d.append(f"m{i - at[0]} {j - at[1]}h{n}"); at = (i + n, j); k += n
    return f'<path transform="translate({left} {cell / 2}) scale({cell})" d="M0 0{"".join(d)}" stroke="{RED}" fill="none"/>'

HEAD = f'''<defs><filter id="rough" x="-3%" y="-10%" width="106%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.055 0.09" numOctaves="2" seed="8"/><feDisplacementMap in="SourceGraphic" scale="3.2" xChannelSelector="R" yChannelSelector="G"/></filter>
<pattern id="dither" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="{RED}"/><rect x="1" y="1" width="2" height="2" fill="{BLACK}"/><rect x="5" y="5" width="2" height="2" fill="{BLACK}"/></pattern>
<pattern id="lines" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M-1 7L7 -1M-1 1L1 -1M5 7L7 5" stroke="#5c5c5c" stroke-width="1"/></pattern></defs>'''

def picture(name, w, h, label, body):
    with open(os.path.join(HERE, name), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" font-family="{MONO}">\n{HEAD}\n<rect width="{w}" height="{h}" rx="10" fill="{BLACK}"/>\n{body}\n</svg>\n')

def banner():
    out = [spectrum(690, 550, 400)]
    logo, _ = word(64, 74, "BLOODAMP", 104); out.append(logo)
    size = 21
    def line(parts, y):
        at = 64
        for kind, s in parts:
            if kind: out.append(stamp(at, y, s, size)); at += len(s) * size * 0.6 + 14
            else: out.append(text(at, y, s, size, LIGHT, 600)); at += len(s) * size * 0.6
    line([(0, "plays "), (1, "MUSIC"), (0, " and "), (1, "FILMS"), (0, ".")], 246)
    line([(0, "every "), (1, "DECODER"), (0, " is written in "), (1, "BLOOD"), (0, ".")], 284)
    out.append(text(64, 334, "linux, windows and mac. nothing to install.", 18, GREY))
    picture("banner.svg", 1280, 400, "Bloodamp plays music and films. Every decoder is written in Blood.", "\n".join(out))

# "chip" or "blood" for: a Mac, Linux with NVIDIA, Linux with AMD or Intel, and Windows.
ROWS = [
    ("H.264", "chip", "chip", "chip", "chip"),
    ("H.265", "chip", "chip", "chip", "chip"),
    ("AV1", "chip, M3 on", "chip", "chip", "chip"),
    ("VP9", "blood", "chip", "chip", "chip"),
    ("VP8, MPEG-4, VC-1", "blood", "blood", "blood", "blood"),
]
def chips():
    out, y, left, step, w = [], 58, 420, 208, 184
    for i, s in enumerate(["mac", "linux, nvidia", "linux, amd/intel", "windows"]): out.append(text(left + i * step, y, s, 18, GREY))
    y += 30
    for name, *cells in ROWS:
        out.append(text(48, y + 21, name, 18, LIGHT, 700))
        for i, c in enumerate(cells):
            x, chip, n = left + i * step, c.startswith("chip"), len(c) * 16 * 0.6 + 14
            out.append(f'<rect x="{x}" y="{y + 4}" width="{w}" height="22" fill="url(#{"dither" if chip else "lines"})"/><rect x="{x}" y="{y + 4}" width="{n:.1f}" height="22" fill="{RED if chip else BLACK}"/>' + text(x + 7, y + 20.5, c, 16, BLACK if chip else LIGHT, 700 if chip else 400))
        y += 37
    y += 34
    out.append(f'<rect x="48" y="{y - 14}" width="26" height="16" fill="url(#dither)"/>' + text(86, y, "chip: the video chip", 16, GREY) + f'<rect x="420" y="{y - 14}" width="26" height="16" fill="url(#lines)"/>' + text(458, y, "blood: the decoders in Blood, on the processor", 16, GREY))
    picture("chips.svg", 1280, y + 34, "What the video chip decodes", "\n".join(out))

banner(); chips()

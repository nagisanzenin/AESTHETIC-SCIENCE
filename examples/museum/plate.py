import csv
import html
import sys
from decimal import Decimal as D
from pathlib import Path
from statistics import mean

rooms = [
    (
        r["room"].title(),
        D(r["baseline_seconds"]),
        D(r["after_seconds"]) if r["after_seconds"] else None,
    )
    for r in csv.DictReader(Path("rooms.csv").read_text().splitlines())
]
rooms.sort(key=lambda r: -r[1])
pairs = [r for r in rooms if r[2] is not None]
assert len({r[0] for r in rooms}) == len(rooms) == 6
assert (
    len(pairs) == 5
    and sum(b > a for _, b, a in pairs) == 4
    and pairs[-1] == ("Foyer", D("0.6"), D("0.8"))
    and rooms[-1] == ("Lab", D(".5"), None)
)
assert all(D(0) <= v <= 3 for _, b, a in rooms for v in (b, a) if v is not None)
b0 = mean([r[1] for r in pairs])
a0 = mean([r[2] for r in pairs])
change = (1 - a0 / b0) * 100
assert (b0, a0) == (D("1.32"), D("0.96"))
p = f"{change:.0f}%"
alt = f"Synthetic pilot. Mean reverberation time fell {p} across five paired rooms, from {b0} to {a0} seconds. Only the foyer had a longer reverberation time. The lab has no second reading."
desc = "Reverberation time in seconds, baseline to follow-up. " + " ".join(
    f"{n}, {b} to {a}." if a is not None else f"{n}, {b} at baseline only."
    for n, b, a in rooms
)
caption = f"In this synthetic pilot, mean reverberation time fell {p}, from {b0} to {a0} seconds, across the five rooms with both readings. Each strip joins a room’s baseline (open circle) to its follow-up (solid dot). Four rooms had shorter times. In the foyer, sound lingered 0.2 seconds longer. The lab lacks a second reading and is excluded from both means. With one reading per condition, repeatability is unknown."
Path("caption.txt").write_text(
    f"Caption\n{caption}\nSource   /   rooms.csv (synthetic museum pilot).\n\nAlt text\n{alt}\n\nDetailed description\n{desc}\n"
)
mode = "simple" if "--simple" in sys.argv else "plate"
paper = "#faf5e9"
ink = "#202b27"
accent = "#a4381b"
rule = "#c5ba9f"
mute = "#535d54"
serif = "Baskerville, Times New Roman, serif"
sans = "Helvetica Neue, Arial, sans-serif"
mono = "Menlo, monospace"
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 1050 1485" role="img" aria-labelledby="title desc"><title id="title">{alt}</title><desc id="desc">{desc} Repeatability is unknown.</desc><rect width="1050" height="1485" fill="{paper}"/>'
]
add = parts.append


def text(x, y, s, size=22, color=ink, font=serif, anchor="start", style="", space=0):
    add(
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" letter-spacing="{space}" fill="{color}" text-anchor="{anchor}" font-style="{"italic" if "i" in style else "normal"}" font-weight="{"bold" if "b" in style else "normal"}">{html.escape(s)}</text>'
    )


def line(x, y, X, Y, w=1, c=ink):
    add(f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')


def dot(x, y, solid, r=9):
    add(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{accent if solid else paper}" stroke="{accent if solid else ink}" stroke-width="3"/>'
    )


def strip(f, t, y):
    if t is not None:
        left, right = sorted([f, t])
        for x in [left + 10 + k * 4 for k in range(round((right - left - 16) / 4))]:
            line(x, y - 8, x, y + 8, 1.8, ink)
        dot(t, y, True)
    dot(f, y, False)


L = 100
R = 950
add('<g id="header">')
text(L, 108, "MUSEUM  /  ACOUSTICS", 18, ink, sans, space=3)
text(R, 108, "SYNTHETIC PILOT", 18, ink, sans, "end", space=3)
line(L, 130, R, 130, 2)
line(L, 136, R, 136, 1)
if mode == "simple":
    text(L, 255, "How long does sound last?", 68)
    text(L, 336, f"Mean reverberation time fell {p}", 50, accent, style="i")
    text(L, 400, f"The five rooms with paired readings averaged {b0} seconds", 32)
    text(L, 441, f"at baseline and {a0} seconds at follow-up.", 32)
else:
    text(88, 342, p, 225, accent, space=-9)
    text(553, 282, "shorter", 103, ink, style="i")
    text(556, 341, "mean reverberation time", 34, ink)
    text(L, 424, "Across the five rooms with both readings, the mean fell", 32)
    text(L, 464, f"from {b0} seconds at baseline to {a0} seconds at follow-up.", 32)
add('</g><g id="chart">')
line(L, 530, R, 530, 2)
text(L, 574, "ROOM", 17, ink, sans, space=2)
text(278, 574, "REVERBERATION TIME  /  SECONDS", 17, ink, sans, space=1.5)
dot(740, 568, False, 7)
text(758, 574, "Baseline", 18, ink, sans)
dot(855, 568, True, 7)
text(872, 574, "Follow-up", 18, ink, sans)


def X(v):
    return 278 + 136 * float(v)


for i in range(7):
    x = X(i / 2)
    line(x, 643, x, 1133, 1.15, rule)
    text(x, 628, f"{i / 2:.1f}", 18, mute, mono, "middle")
for i, (n, b, a) in enumerate(rooms):
    y = 682 + 82 * i
    add(f'<g id="{n}">')
    text(L, y + 10, n, 33)
    strip(X(b), X(a) if a is not None else None, y)
    text(788, y + 8, str(b), 24, ink, mono, "middle")
    if a is not None:
        text(897, y + 8, str(a), 24, accent, mono, "middle")
    else:
        text(897, y + 8, "Missing", 23, ink, style="i", anchor="middle")
    add("</g>")
line(L, 1156, R, 1156, 2)
add('</g><g id="caption">')
text(
    L,
    1215,
    "Four rooms had shorter times. In the foyer, sound lingered 0.2 seconds longer.",
    25,
)
text(
    L,
    1252,
    "Each strip links two readings in one room. The lab lacks a second reading,",
    25,
)
text(
    L, 1289, "so both means exclude it. With no repeat readings, we cannot tell how", 25
)
text(L, 1326, "closely a second set of measurements would match the first.", 25)
text(L, 1394, "SOURCE   /   rooms.csv", 17, mute, mono)
add("</g></svg>")
Path(mode + ".svg").write_text("\n".join(parts))

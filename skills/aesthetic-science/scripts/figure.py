"""Draw editable point intervals or paired observations from a small JSON file.
Uses only the Python standard library. Does not estimate intervals or infer units.
"""

import argparse
import json
import math
import re
import sys
import unicodedata
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

THEMES = Path(__file__).resolve().parents[1] / "assets" / "themes.json"
SANS = "Helvetica Neue,Arial,sans-serif"
SERIF = "Georgia,Times New Roman,serif"
MONO = "Menlo,Consolas,monospace"


def contrast(a, b):
    def luminance(hexcode):
        if not isinstance(hexcode, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", hexcode):
            raise ValueError("Expected opaque sRGB #RRGGBB")
        rgb = [int(hexcode[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
        return sum(w * v for w, v in zip((0.2126, 0.7152, 0.0722), linear))

    lo, hi = sorted((luminance(a), luminance(b)))
    return (hi + 0.05) / (lo + 0.05)


def check_theme(t):
    if t["type"] not in ("sans", "serif") or t["mark"] not in ("circle", "diamond", "square"):
        raise ValueError("Unsupported theme type or mark")
    ratios = {k: contrast(t[k], t["paper"]) for k in ("ink", "muted", "primary", "secondary", "guide")}
    for k, value in ratios.items():
        minimum = 4.5 if k in ("ink", "muted") else 3
        if k != "guide" and value < minimum:
            raise ValueError(f"{k} on paper has contrast {value:.2f}, below {minimum}")
    return ratios


def number(v):
    if type(v) not in (int, float) or not math.isfinite(v):
        raise ValueError(f"Expected a finite number, got {v!r}")
    return v


def label(value):
    if not isinstance(value, str) or not value.strip() or any(ord(c) < 32 for c in value):
        raise ValueError("Use nonempty single-line labels")
    return value.strip()


def validate(d):
    kind = d["kind"]
    if kind not in ("interval", "paired"):
        raise ValueError("Choose interval or paired")
    for k in ("title", "context", "unit", "source", "note"):
        label(d[k])
    if kind == "interval":
        label(d["interval"])
    else:
        if label(d["first"]) == label(d["second"]):
            raise ValueError("Name two distinct conditions")
    digits = d["digits"]
    if type(digits) is not int or not 0 <= digits <= 6:
        raise ValueError("digits must be an integer from 0 to 6")
    ticks = d["ticks"]
    if not isinstance(ticks, list) or not 2 <= len(ticks) <= 7:
        raise ValueError("Supply 2 to 7 distinct tick values")
    if [number(v) for v in ticks] != sorted(set(ticks)) or len({f"{v:.{digits}f}" for v in ticks}) != len(
        ticks
    ):
        raise ValueError("Tick values must increase and remain distinct at display precision")
    if not math.isfinite(ticks[-1] - ticks[0]):
        raise ValueError("Rescale the domain before plotting")
    if "reference" in d:
        if number(d["reference"]) not in ticks:
            raise ValueError("Include the reference as an explicit tick")
        label(d["reference_label"])
    if not isinstance(d["rows"], list) or not d["rows"]:
        raise ValueError("No rows to plot")
    seen = set()
    for row in d["rows"]:
        if not isinstance(row, list) or len(row) != (4 if kind == "interval" else 3):
            raise ValueError("Check the number of fields for each row")
        name = label(row[0])
        if name in seen:
            raise ValueError("Duplicate row label " + name)
        seen.add(name)
        if any(not ticks[0] <= number(v) <= ticks[-1] for v in row[1:]):
            raise ValueError("Domain clips " + name)
        if kind == "interval" and row[2] > row[3]:
            raise ValueError("Reversed interval for " + name)
        if len(set(row[1:])) != len({f"{v:.{digits}f}" for v in row[1:]}):
            raise ValueError("Rounding hides a difference in " + name)


def measure(s, size, mono=False):
    # Conservative layout estimate. Inspect the final font in the target viewer.
    return size * sum(
        1.04
        if unicodedata.east_asian_width(c) in "WF"
        else 0.63
        if mono
        else 0.31
        if c in " .,:ilIt'|"
        else 0.92
        if c in "W@Mm%"
        else 0.72
        if c.isupper()
        else 0.59
        for c in s
    )


def render(d, t, compact=False):
    validate(d)
    check_theme(t)
    pair = d["kind"] == "paired"
    serif = t["type"] == "serif"
    w, pad = (420, 20) if compact else (1120, 44)
    end = w - pad
    left, right = (pad + 28, end - 28) if compact else (331, 814)
    ticks = d["ticks"]

    def xpos(v):
        return left + (right - left) * (v - ticks[0]) / (ticks[-1] - ticks[0])

    def fmt(v):
        s = f"{v:.{d['digits']}f}"
        return s.replace("-", "−") if float(s) else s.lstrip("-")

    elements = []
    add = elements.append

    def text(x, y, s, size, role="ink", font=SANS, weight=400, anchor="start", room=None):
        if room is not None and measure(s, size, font == MONO) > room:
            raise ValueError(f"Label too wide for its column: {s}. Shorten it or adapt the layout.")
        add(
            f'<text x="{x:.2f}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{t[role]}">{escape(s)}</text>'
        )

    def flow(y, s, size, role="ink", font=SANS, weight=400):
        line = ""
        for word in s.split():
            if measure(word, size) > w - 2 * pad:
                raise ValueError("Unbreakable text exceeds width: " + word)
            candidate = (line + " " + word).strip()
            if measure(candidate, size) > w - 2 * pad:
                text(pad, y, line, size, role, font, weight)
                y += math.ceil(size * 1.32)
                line = word
            else:
                line = candidate
        text(pad, y, line, size, role, font, weight)
        return y

    def rule(x, y, x2, y2, role="guide", width=1, dashed=False):
        dash = ' stroke-dasharray="5 5"' if dashed else ""
        add(
            f'<line x1="{x:.2f}" y1="{y}" x2="{x2:.2f}" y2="{y2}" stroke="{t[role]}" stroke-width="{width}"{dash}/>'
        )

    def point(x, y, first=False):
        if first:
            add(
                f'<circle cx="{x:.2f}" cy="{y}" r="6" fill="{t["paper"]}" stroke="{t["secondary"]}" stroke-width="2.6"/>'
            )
        elif t["mark"] == "circle":
            add(f'<circle cx="{x:.2f}" cy="{y}" r="6" fill="{t["primary"]}"/>')
        else:
            rotate = f' transform="rotate(45 {x:.2f} {y})"' if t["mark"] == "diamond" else ""
            add(f'<rect x="{x - 5:.2f}" y="{y - 5}" width="10" height="10" fill="{t["primary"]}"{rotate}/>')

    add('<g id="heading">')
    rule(pad, 18, end if serif else pad + 49, 18, "primary", 1.8 if serif else 5)
    y = flow(45, d["context"], 14 if compact else 16, "muted", MONO)
    y = flow(
        y + (38 if compact else 54),
        d["title"],
        27 if compact else 39,
        "ink",
        SERIF if serif else SANS,
        400 if serif else 700,
    )
    key = f"Open: {d['first']}   /   Solid: {d['second']}" if pair else d["interval"]
    ref = f"   ·   Dashed: {d['reference_label']} ({fmt(d['reference'])})" if "reference" in d else ""
    y = flow(y + 30, d["unit"] + "   ·   " + key + ref, 15 if compact else 18, "muted")
    add("</g>")
    top = y + 57
    row_height = 91 if compact else 62
    bottom = top + row_height * len(d["rows"])
    add('<g id="scale">')
    last = pad - 2
    for tick in ticks:
        x = xpos(tick)
        size = 13 if compact else 15
        half = measure(fmt(tick), size, True) / 2
        if x - half < last or x + half > end + 2:
            raise ValueError("Tick labels need more space. Use fewer ticks or shorter units.")
        last = x + half + 6
        refline = d.get("reference") == tick
        text(
            x,
            top - 15,
            fmt(tick),
            size,
            "ink" if refline else "muted",
            MONO,
            600 if refline else 400,
            "middle",
        )
        if not compact:
            rule(x, top, x, bottom, "muted" if refline else "guide", 1.6 if refline else 1, refline)
    add("</g>")
    descriptions = []
    for i, row in enumerate(d["rows"]):
        name = row[0]
        yy = top + row_height * i
        desc = (
            fmt(row[1]) + " → " + fmt(row[2]) if pair else f"{fmt(row[1])}  [{fmt(row[2])}, {fmt(row[3])}]"
        )
        descriptions.append(name + " " + desc)
        add(f'<g id="row-{i + 1}"><title>{escape(descriptions[-1])}</title>')
        rule(pad, yy, end, yy)
        if compact:
            text(pad, yy + 21, name, 16, weight=600, room=w - 2 * pad)
            text(pad, yy + 43, desc, 14, "muted", MONO, room=w - 2 * pad)
            for tick in ticks:
                refline = d.get("reference") == tick
                rule(
                    xpos(tick),
                    yy + 52,
                    xpos(tick),
                    yy + 82,
                    "muted" if refline else "guide",
                    1.5 if refline else 1,
                    refline,
                )
            cy = yy + 67
        else:
            text(pad, yy + 37, name, 18, weight=600, room=left - pad - 23)
            text(end, yy + 37, desc, 17, "ink", MONO, anchor="end", room=end - right - 15)
            cy = yy + 31
        if pair:
            a, b = map(xpos, row[1:])
            offset = 8 if abs(a - b) < 16 else 0
            rule(a, cy - offset, b, cy + offset, "muted", 2)
            point(a, cy - offset, True)
            point(b, cy + offset)
        else:
            v, low, high = map(xpos, row[1:])
            rule(low, cy, high, cy, "primary", 2.6)
            for x in (low, high):
                rule(x, cy - 6, x, cy + 6, "primary", 2)
            point(v, cy)
        add("</g>")
    rule(pad, bottom, end, bottom, "muted")
    y = flow(bottom + 31, d["note"], 15 if compact else 17)
    y = flow(y + 26, "Source · " + d["source"], 14 if compact else 15, "muted")
    height = y + 26
    long = " | ".join([d["context"], d["unit"], key + ref, *descriptions, d["note"], d["source"]])
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" viewBox="0 0 {w} {height}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(d["title"])}</title><desc id="desc">{escape(long)}</desc>\n'
        f'<rect width="{w}" height="{height}" fill="{t["paper"]}"/>\n' + "\n".join(elements) + "\n</svg>\n"
    )
    ET.fromstring(svg)
    return svg


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    parser.add_argument("--themes", type=Path, default=THEMES)
    parser.add_argument("--theme", default="carbon")
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--check-themes", action="store_true")
    args = parser.parse_args()
    themes = json.loads(args.themes.read_text(encoding="utf-8"))
    if args.check_themes:
        for name, t in themes.items():
            out = check_theme(t)
            print(name, " ".join(f"{key}={value:.2f}" for key, value in out.items() if key != "guide"))
        return
    if not args.input or not args.output or args.output.suffix.lower() != ".svg":
        parser.error("Provide input.json and -o output.svg")
    if args.output.resolve() in (args.input.resolve(), args.themes.resolve()):
        parser.error("Choose a separate output")
    result = render(json.loads(args.input.read_text(encoding="utf-8")), themes[args.theme], args.compact)
    args.output.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, OverflowError, ET.ParseError) as e:
        sys.exit(f"Figure error: {e}")

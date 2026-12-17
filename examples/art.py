"""Original mathematical drawings for the project masthead and signal study."""

from html import escape
from math import cos, pi, sin
from pathlib import Path

ROOT = Path(__file__).resolve().parent
serif = "Georgia,Times New Roman,serif"
sans = "Helvetica Neue,Arial,sans-serif"
mono = "Menlo,Consolas,monospace"


class Plate:
    def __init__(self, w, h, title, desc, paper):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
            f'<rect width="{w}" height="{h}" fill="{paper}"/>',
        ]

    def text(
        self,
        x,
        y,
        s,
        size,
        fill,
        font=sans,
        weight=400,
        align="start",
        ls=0,
        italic=False,
    ):
        self.parts.append(
            f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" font-style="{"italic" if italic else "normal"}" letter-spacing="{ls}" fill="{fill}" text-anchor="{align}">{escape(s)}</text>'
        )

    def path(self, d, color, sw=1, opacity=1, dash=""):
        self.parts.append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" opacity="{opacity}" stroke-dasharray="{dash or "none"}"/>'
        )

    def save(self, filename):
        (ROOT / filename).write_text(
            "\n".join(self.parts + ["</svg>", ""]), encoding="utf8"
        )


def masthead():
    a = Plate(
        1440,
        550,
        "AESTHETIC-SCIENCE",
        "Impress the eye. Inform the mind. A mathematical line study, decorative.",
        "#0D0D14",
    )
    ink = "#F6F3ED"
    a.parts.append(
        '<defs><linearGradient id="s" x1="5%" y1="5%" x2="85%" y2="95%"><stop stop-color="#A0ADFF"/><stop offset=".29" stop-color="#AB8AF7"/><stop offset=".54" stop-color="#FF9EAC"/><stop offset=".8" stop-color="#FFD598"/><stop offset="1" stop-color="#FFFFDD"/></linearGradient></defs>'
    )
    a.parts.append('<g transform="translate(152 54) scale(.84)">')
    for i in range(116):
        t = 2 * pi * i / 116
        r = 177 + 61 * cos(3 * t + 0.55)
        x = 1081 + r * cos(t - 0.25) * 1.04
        y = 270 + r * sin(t - 0.25) * 0.82
        angle = 1.5 * t + 0.72
        rx = 136 + 34 * sin(3 * t + 0.8)
        ry = 48 + 37 * cos(3 * t - 0.5)
        a.parts.append(
            f'<ellipse cx="0" cy="0" rx="{rx:.2f}" ry="{ry:.2f}" transform="translate({x:.2f} {y:.2f}) rotate({angle * 180 / pi:.2f})" stroke="url(#s)" fill="none" stroke-width="1.38" opacity=".85"/>'
        )
    a.parts.append("</g>")
    a.text(70, 75, "A G E N T   S K I L L", 17, "#CBC6DA", mono)
    a.path("M69 110H675", "#45424F")
    a.text(62, 244, "AESTHETIC", 108, ink, sans, 700, ls=-5)
    a.text(65, 369, "Science", 161, ink, serif, ls=-7, italic=True)
    a.text(
        70, 479, "Impress the eye. Inform the mind.", 32, "#EED6F3", sans, 400, ls=-0.6
    )
    a.save("cover.svg")


def signal():
    a = Plate(
        1120,
        720,
        "Two tones, two beats per second",
        "Analytic example. The normalized sum of 20 Hz and 22 Hz has zero amplitude at 0.25 and 0.75 seconds and peak envelope magnitude at 0, 0.5 and 1 seconds.",
        "#13102A",
    )
    light = "#F7F4FF"
    violet = "#D8BDFF"
    gold = "#FFC278"
    sub = "#C7BDDC"
    a.text(54, 53, "01    /    WAVE INTERFERENCE", 16, sub, mono, ls=1)
    a.text(1066, 53, "ANALYTIC EXAMPLE", 16, sub, mono, align="end")
    a.path("M54 77H1066", "#4F4768")
    a.text(51, 148, "Two tones, two beats per second", 52, light, serif, ls=-1)
    a.text(
        54,
        191,
        "The sum of 20 Hz and 22 Hz sinusoids alternates between reinforcement and cancellation.",
        21,
        sub,
    )
    x0, x1, cy, height = 116, 1038, 405, 130
    for t in (0, 0.25, 0.5, 0.75, 1):
        x = x0 + (x1 - x0) * t
        a.path(f"M{x} 262V549", "#645D80", 1)
        a.text(x, 579, f"{t:.2f}", 17, sub, mono, align="middle")
    for v, txt in [(1, "+1"), (0, "0"), (-1, "−1")]:
        y = cy - v * height
        a.text(94, y + 6, txt, 17, sub, mono, align="end")
        a.path(f"M{x0} {y}H{x1}", "#89849C" if v == 0 else "#433F5F")

    def curve(fn, color, dash=""):
        points = [
            (x0 + (x1 - x0) * i / 1600, cy - height * fn(i / 1600)) for i in range(1601)
        ]
        a.path(
            "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in points),
            color,
            2 if dash else 2.6,
            1,
            dash,
        )

    curve(lambda t: (sin(40 * pi * t) + sin(44 * pi * t)) * 0.5, violet)
    for sign in (-1, 1):
        curve(lambda t, sign=sign: sign * abs(cos(2 * pi * t)), gold, "6 4")
    a.text(116, 241, "Normalized amplitude", 17, sub)
    a.path("M572 235h39", violet, 3)
    a.text(620, 241, "Sum / 2", 17, light)
    a.path("M753 235h39", gold, 2, "1", "6 4")
    a.text(802, 241, "Envelope bounds", 17, light)
    a.text(577, 611, "Time (s)", 18, light, align="middle")
    a.path("M54 642H1066", "#4F4768")
    a.text(
        54,
        682,
        "The envelope reaches zero at 0.25 s and 0.75 s. Peak spacing is 0.50 s.",
        20,
        gold,
    )
    a.save("signal/beats.svg")


if __name__ == "__main__":
    masthead()
    signal()

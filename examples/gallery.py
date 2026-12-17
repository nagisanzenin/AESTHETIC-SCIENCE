"""Build an offline exhibit. Only this repository's checked-in examples are used."""

import base64
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / "examples"
sys.path.insert(0, str(ROOT / "skills/aesthetic-science/scripts"))
import figure


def uri(s):
    return "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()


def build():
    themes = json.loads(figure.THEMES.read_text())
    images = {}
    for key, src in [("cost", "benchmark/cost.json"), ("weather", "paired.json")]:
        d = json.loads((EX / src).read_text())
        images[key] = {
            name: [uri(figure.render(d, t, narrow)) for narrow in [False, True]]
            for name, t in themes.items()
        }
    page = (EX / "gallery.html.in").read_text(encoding="utf8")
    for file in ("cover", "museum/plate", "museum/simple", "signal/beats"):
        page = page.replace("@@" + file + "@@", uri((EX / (file + ".svg")).read_text()))
    options = "".join(
        f'<option value="{escape(n)}">{escape(n.title())}</option>' for n in themes
    )
    page = page.replace("@@OPTIONS@@", options).replace("@@VIEWS@@", json.dumps(images))
    doc = ROOT / "dist" / "gallery.html"
    doc.parent.mkdir(exist_ok=True)
    doc.write_text(page, encoding="utf8")
    return doc


if __name__ == "__main__":
    print(build())

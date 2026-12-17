import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/aesthetic-science"
EX = ROOT / "examples"
sys.path.insert(0, str(SKILL / "scripts"))
import figure

THEMES = json.loads(figure.THEMES.read_text())
COST = json.loads((EX / "benchmark/cost.json").read_text())
PAIRS = json.loads((EX / "paired.json").read_text())


class TestFigure(unittest.TestCase):
    def test_all_palettes_and_sizes(self):
        for spec in [COST, PAIRS]:
            for name, theme in THEMES.items():
                for compact in [False, True]:
                    with self.subTest(theme=name, compact=compact, kind=spec["kind"]):
                        root = ET.fromstring(figure.render(spec, theme, compact))
                        self.assertEqual(
                            len(root.findall("./{*}g")) - 2, len(spec["rows"])
                        )
                        self.assertEqual(
                            root.get("width"), "420" if compact else "1120"
                        )
                        self.assertIn(spec["note"], root.find("{*}desc").text)
                        self.assertFalse(root.findall(".//{*}image"))

    def test_coordinates_match_data(self):
        for compact in [False, True]:
            svg = ET.fromstring(figure.render(COST, THEMES["carbon"], compact))
            scale = svg.find('./{*}g[@id="scale"]')
            ticks = scale.findall("./{*}text")
            x0, x1 = [float(t.get("x")) for t in (ticks[0], ticks[-1])]

            def decode(x, x0=x0, x1=x1):
                return 0.4 + (float(x) - x0) / (x1 - x0) * 0.8

            for i, row in enumerate(COST["rows"]):
                group = svg.find(f'./{{*}}g[@id="row-{i + 1}"]')
                observed = decode(group.find("{*}circle").get("cx"))
                self.assertAlmostEqual(observed, row[1], places=4)
                span = next(
                    el
                    for el in group.findall("{*}line")
                    if el.get("stroke-width") == "2.6"
                )
                self.assertAlmostEqual(decode(span.get("x1")), row[2], places=4)
                self.assertAlmostEqual(decode(span.get("x2")), row[3], places=4)

    def test_contrast(self):
        self.assertAlmostEqual(figure.contrast("#000000", "#ffffff"), 21)
        for role in ["ink", "primary", "secondary", "muted"]:
            t = THEMES["folio"].copy()
            t[role] = t["paper"]
            with self.assertRaises(ValueError):
                figure.check_theme(t)

    def test_reject_invalid(self):
        for row in [
            ["a", 0.8, 0.7, 0.6],
            ["a", 1.1, 1, 1.3],
            ["a", None, 0.4, 0.7],
            ["a", True, 0.5, 0.7],
            ["a", 0.8001, 0.8, 0.81],
            ["a", float("nan"), 0.6, 0.9],
        ]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                figure.render(dict(COST, rows=[row]), THEMES["carbon"])
        for spec in [
            dict(PAIRS, rows=[["a", 13, None]]),
            dict(PAIRS, rows=[["a", 11, 12], ["a", 13, 14]]),
            dict(COST, ticks=[0.5, 0.3, 1]),
            dict(COST, reference=0.7),
        ]:
            with self.assertRaises(ValueError):
                figure.render(spec, THEMES["folio"])

    def test_ties_escape_and_input_preservation(self):
        spec = dict(PAIRS, rows=[["A & B < C", 12, 12]])
        original = copy.deepcopy(spec)
        doc = ET.fromstring(figure.render(spec, THEMES["carbon"]))
        a, b = doc.findall(".//{*}circle")
        self.assertEqual(a.get("cx"), b.get("cx"))
        self.assertNotEqual(a.get("cy"), b.get("cy"))
        self.assertIn("A & B < C", doc.find("{*}desc").text)
        self.assertEqual(spec, original)

    def test_examples(self):
        for spec, theme, path in [
            (COST, "carbon", "benchmark/carbon.svg"),
            (PAIRS, "folio", "folio.svg"),
        ]:
            self.assertEqual(
                figure.render(spec, THEMES[theme]), (EX / path).read_text()
            )

    def test_museum(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "rooms.csv").write_bytes((EX / "museum/rooms.csv").read_bytes())
            for args, file in [([], "plate.svg"), (["--simple"], "simple.svg")]:
                subprocess.run(
                    [sys.executable, str(EX / "museum/plate.py"), *args],
                    cwd=d,
                    check=True,
                )
                self.assertEqual(
                    (d / file).read_text(), (EX / "museum" / file).read_text()
                )
                doc = ET.parse(d / file)
                self.assertIn("27%", doc.find("{*}title").text)
                self.assertEqual(len(doc.findall('.//{*}g[@id="Lab"]/{*}circle')), 1)
                foyer = doc.findall('.//{*}g[@id="Foyer"]/{*}circle')
                self.assertGreater(float(foyer[0].get("cx")), float(foyer[1].get("cx")))

    def test_document_links(self):
        for md in ROOT.rglob("*.md"):
            for link in re.findall(r'(?:\]\(|src=")([^)"\s]+)', md.read_text()):
                if not link.startswith(("https:", "#")):
                    self.assertTrue(
                        (md.parent / link.split("#")[0]).exists(), (md, link)
                    )

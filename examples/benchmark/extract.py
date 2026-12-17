"""Recompute cost ratios from a local nonhuman checkout at the pinned revision."""

import csv
import json
import random
import subprocess
import sys
from pathlib import Path

REV = "43fb948fbbb9a449f6598d328d3185e50421a7e7"
MODELS = [
    ("Claude Opus 5.5", "real", "heldout", 1.25, 0.05, 5),
    ("Gemini 4 Neon XHigh", "real_gemini_neon", "neon", 1, 0.05, 5),
    ("Gemini 4 Hydrogen XHigh", "real_gemini_hydrogen", "hydrogen", 1, 0.05, 5),
    ("DeepSeek V4.1 Flash-1214", "real_deepseek_1214", "ds_1214", 1, 0.02, 4),
    ("GPT-6.3 Astra High", "real_gpt_astra", "astra", 1.25, 0.05, 5),
]
TASKS = [f"h{i:02}" for i in range(1, 17)]


def extract(repo):
    def lines(folder, file):
        return subprocess.check_output(
            ["git", "-C", str(repo), "show", f"{REV}:results/{folder}/{file}"],
            text=True,
        ).splitlines()

    rows = []
    for name, folder, grades, cw, cr, out in MODELS:
        valid = {
            g["task"]
            for g in map(json.loads, lines(folder, f"grades_{grades}.jsonl"))
            if "excluded" not in g and g["arm"] == "gold" and g["resolved"]
        }
        if not valid.issuperset(TASKS):
            raise ValueError("Missing gold control")
        costs = {}
        for row in csv.DictReader(lines(folder, "billed_runs.csv")):
            if row["task"] in TASKS:
                key = (row["task"], row["arm"])
                if key in costs:
                    raise ValueError("Duplicate run")
                costs[key] = (
                    float(row["in"])
                    + cw * float(row["cw"])
                    + cr * float(row["cr"])
                    + out * float(row["out"])
                )

        def ratio(sample, costs=costs):
            return sum(costs[t, "nonhuman"] for t in sample) / sum(
                costs[t, "baseline"] for t in sample
            )

        rand = random.Random(0)
        # Reproduce verify.py's RNG order (baseline, Ponytail, nonhuman).
        for _ in range(20000):
            rand.choices(TASKS, k=len(TASKS))
        bootstrap = sorted(
            ratio(rand.choices(TASKS, k=len(TASKS))) for _ in range(10000)
        )
        rows.append([name, ratio(TASKS), bootstrap[250], bootstrap[9749]])
    return {
        "kind": "interval",
        "title": "Lower total cost on all five models",
        "context": "SWE-BENCH PRO    /    16 matched Python tasks per model",
        "unit": "Total cost ratio",
        "interval": "95% paired bootstrap CI",
        "reference": 1,
        "reference_label": "no skill",
        "note": "One run per task and condition. Intervals resample tasks, so they exclude rerun variability.",
        "source": "nagisanzenin/nonhuman · 43fb948 · 10,000 draws · seed 0",
        "digits": 3,
        "ticks": [0.4, 0.6, 0.8, 1, 1.2],
        "rows": rows,
    }


if __name__ == "__main__":
    print(json.dumps(extract(Path(sys.argv[1])), indent=2, ensure_ascii=False))
